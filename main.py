import socket, threading, os, sys, time, webbrowser
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import tkinter.scrolledtext as scrolledtext

HOST = "0.0.0.0"
DEFAULT_PORT = 3333

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

class Server:
    def __init__(self, folder, port, app):
        self.folder = Path(folder)
        self.port = port
        self.app = app
        self.httpd = None

    def start(self):
        if self.httpd: return
        os.chdir(self.folder)
        try:
            self.httpd = ThreadingHTTPServer((HOST, self.port), SimpleHTTPRequestHandler)
        except Exception as e:
            self.app.log("ERROR", f"Failed to bind: {e}")
            self.app.status.set("Stopped")
            return

        url = f"http://{get_local_ip()}:{self.port}/"
        self.app.lan_url.set(url)
        self.app.status.set(f"Running on {HOST}:{self.port}")
        self.app.log("INFO", f"Serving {self.folder} on {url}")

        # Auto copy LAN URL
        self.app.root.clipboard_clear()
        self.app.root.clipboard_append(url)

        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def stop(self):
        if self.httpd:
            self.httpd.shutdown()
            self.httpd = None
            self.app.status.set("Stopped")
            self.app.log("INFO", "Server stopped")

class App(ttk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.root = root
        root.title("mHTTP - Micro HTTP Server")
        root.geometry("760x480")
        self.pack(fill="both", expand=True)

        self.folder = os.getcwd()
        self.port = tk.IntVar(value=DEFAULT_PORT)
        self.status = tk.StringVar(value="Stopped")
        self.lan_url = tk.StringVar(value="")

        self.create_toolbar()
        self.create_main()
        self.create_statusbar()
        self.server = None

    def log(self, level, *parts):
        msg = " ".join(map(str, parts))
        ts = time.strftime("%H:%M:%S")
        line = f"[{ts}] {level}: {msg}\n"
        self.log_widget.configure(state="normal")
        self.log_widget.insert(tk.END, line, "error" if level == "ERROR" else "info")
        self.log_widget.see(tk.END)
        self.log_widget.configure(state="disabled")
        print(line, end="")

    def create_toolbar(self):
        tb = ttk.Frame(self); tb.pack(fill="x", padx=6, pady=6)
        ttk.Label(tb, text="Folder:").pack(side="left")
        self.folder_label = ttk.Label(tb, text=self.folder, width=40, anchor="w")
        self.folder_label.pack(side="left")
        ttk.Button(tb, text="Choose...", command=self.choose_folder).pack(side="left")
        ttk.Label(tb, text="Port:").pack(side="left", padx=(12,0))
        ttk.Entry(tb, textvariable=self.port, width=6).pack(side="left")
        self.start_btn = ttk.Button(tb, text="Start", command=self.toggle_server)
        self.start_btn.pack(side="left", padx=6)

        self.menu_btn = ttk.Menubutton(tb, text="Browser")
        menu = tk.Menu(self.menu_btn, tearoff=0)
        menu.add_command(label="Open Local", command=self.open_local)
        menu.add_command(label="Open LAN", command=self.open_lan)
        self.menu_btn["menu"] = menu
        self.menu_btn.pack(side="left", padx=6)

        self.log_btn = ttk.Menubutton(tb, text="Logs")
        logmenu = tk.Menu(self.log_btn, tearoff=0)
        logmenu.add_command(label="Clear Log", command=self.clear_log)
        logmenu.add_command(label="Save Log", command=self.save_log)
        logmenu.add_command(label="Copy Log", command=self.copy_log)
        self.log_btn["menu"] = logmenu
        self.log_btn.pack(side="right")

    def create_main(self):
        main = ttk.Frame(self); main.pack(fill="both", expand=True, padx=6, pady=(0,6))
        self.log_widget = scrolledtext.ScrolledText(main, state="disabled")
        self.log_widget.pack(fill="both", expand=True)
        self.log_widget.tag_config("info", foreground="black")
        self.log_widget.tag_config("error", foreground="red")

    def create_statusbar(self):
        bar = ttk.Frame(self); bar.pack(fill="x", side="bottom")
        self.led = tk.Label(bar, width=2, background="red")
        self.led.pack(side="left", padx=4)
        ttk.Label(bar, textvariable=self.status).pack(side="left")
        ttk.Label(bar, textvariable=self.lan_url).pack(side="right")

    def choose_folder(self):
        d = filedialog.askdirectory(initialdir=self.folder)
        if d: self.folder = d; self.folder_label.config(text=self.folder)

    def toggle_server(self):
        if self.server:
            self.server.stop()
            self.server = None
            self.start_btn.config(text="Start")
            self.led.config(background="red")
        else:
            try:
                port = int(self.port.get())
            except:
                return messagebox.showerror("Error", "Invalid port")
            self.server = Server(self.folder, port, self)
            self.server.start()
            self.start_btn.config(text="Stop")
            self.led.config(background="green")

    def open_local(self): webbrowser.open(f"http://127.0.0.1:{self.port.get()}/")
    def open_lan(self): webbrowser.open(self.lan_url.get() or "http://127.0.0.1/")

    def save_log(self):
        txt = self.log_widget.get("1.0", tk.END)
        path = filedialog.asksaveasfilename(defaultextension=".log")
        if path: open(path, "w", encoding="utf-8").write(txt)

    def clear_log(self):
        self.log_widget.configure(state="normal")
        self.log_widget.delete("1.0", tk.END)
        self.log_widget.configure(state="disabled")

    def copy_log(self):
        txt = self.log_widget.get("1.0", tk.END)
        self.root.clipboard_clear()
        self.root.clipboard_append(txt)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    if len(sys.argv) > 1:
        app.folder = sys.argv[1]; app.folder_label.config(text=app.folder)
    root.mainloop()
