<h1 align="center">mHTTP - Micro HTTP Server 🌐</h1>

<p align="center">
  <strong>A simple, lightweight, and cross-platform desktop application for quickly sharing files over a local network.</strong>
  <br><br>
  Created as part of a college project, this tool provides a user-friendly graphical interface to start a basic HTTP server from any folder on your computer, making local file sharing effortless.
</p>

<br>

## 📸 Screenshot

<p align="center">
  <img src="https://github.com/KulalMithun/Mini-Server/blob/main/1.png" width="700">
  <br>
  <img src="https://github.com/KulalMithun/Mini-Server/blob/main/2.png" width="700">
  <br>
  <img src="https://github.com/KulalMithun/Mini-Server/blob/main/3.png" alt="mHTTP Application Screenshot" width="700">
  <br>
  <em>The main interface of the mHTTP Server application.</em>
</p>

<hr>

## ✨ Features

<ul>
  <li><strong>Graphical User Interface:</strong> Built with Tkinter for a simple and intuitive user experience.</li>
  <li><strong>One-Click Server:</strong> Start and stop the HTTP server with a single button click.</li>
  <li><strong>Folder Selection:</strong> Easily choose any folder on your computer to serve files from.</li>
  <li><strong>Configurable Port:</strong> Set a custom port number for the server.</li>
  <li><strong>Network Accessibility:</strong> Automatically detects and displays the local network (LAN) URL for easy access from other devices.</li>
  <li><strong>Auto-Copy URL:</strong> The LAN URL is automatically copied to your clipboard when the server starts.</li>
  <li><strong>Real-time Logging:</strong> A log window displays server status, events, and errors in real-time.</li>
  <li><strong>Log Management:</strong> Convenient options to clear, copy, or save the entire session log to a file.</li>
  <li><strong>Zero Dependencies:</strong> Runs on any system with Python 3, as it uses only standard libraries.</li>
</ul>

<hr>

## 🚀 Getting Started

### Prerequisites

All you need is <strong>Python 3</strong> installed on your system. The script uses only built-in libraries, so no additional packages are required.

### Installation & Usage

1.  **Download the File:**
    <br>
    Save the `main.py` file to a location on your computer.

2.  **Run from the Command Line:**
    <br>
    Open your terminal or command prompt, navigate to the directory where you saved the file, and run:
    <pre><code>python main.py</code></pre>

3.  **Run with a Default Folder (Optional):**
    <br>
    You can also specify a folder to serve when you launch the application:
    <pre><code>python main.py /path/to/your/shareable/folder</code></pre>

4.  **Using the Application:**
    <ul>
      <li>Click <strong>"Choose..."</strong> to select the directory you want to share.</li>
      <li>Enter your desired <strong>port number</strong> (default is 3333).</li>
      <li>Click <strong>"Start"</strong> to launch the server. The status indicator will turn green.</li>
      <li>The LAN URL will appear on the status bar and will be copied to your clipboard.</li>
      <li>Open this URL on any device connected to the same network to access the shared files.</li>
      <li>Click <strong>"Stop"</strong> to shut down the server.</li>
    </ul>

<hr>

## 🛠️ How It Works

The application is built with Python's standard libraries, making it highly portable and dependency-free.

<h4>Core Components:</h4>
<ul>
    <li>
        <strong><code>Server Class</code>:</strong> This class is a wrapper around Python's built-in <code>http.server.ThreadingHTTPServer</code>. It runs the server in a separate thread to prevent the GUI from freezing. It handles starting and gracefully shutting down the server.
    </li>
    <li>
        <strong><code>App Class</code>:</strong> This class, inheriting from <code>ttk.Frame</code>, builds and manages the entire Tkinter GUI. It handles all user interactions, such as button clicks and folder selection, and communicates with the <code>Server</code> class to control the server's state.
    </li>
    <li>
        <strong><code>get_local_ip()</code>:</strong> A utility function that discovers the machine's local IP address by making a dummy connection to a public DNS server. This allows the app to display a shareable LAN URL.
    </li>
</ul>

<hr>

## 🎓 Project Context

This application was developed as a part of my college curriculum to demonstrate proficiency in GUI development, network programming, and multithreading in Python. The goal was to create a practical and useful tool using only the standard libraries provided by Python, showcasing how powerful they can be for building complete desktop applications.
