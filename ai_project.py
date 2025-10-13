import tkinter as tk
from tkinter import scrolledtext, messagebox
import socket
import threading

# --- Main Application Class ---
class ActiveReconnaissanceScanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Active Reconnaissance Scanner")
        self.root.geometry("800x600")
        self.root.configure(bg="#2c3e50")

        # Set a professional font
        self.font_large = ('Helvetica', 14, 'bold')
        self.font_medium = ('Helvetica', 12)
        self.font_mono = ('Courier', 10)

        # Main Title
        title_label = tk.Label(root, text="Active Reconnaissance Scanner", font=('Helvetica', 24, 'bold'), fg="#ecf0f1", bg="#2c3e50")
        title_label.pack(pady=15)

        # Instructions and Input Frame
        input_frame = tk.Frame(root, bg="#34495e", padx=10, pady=10)
        input_frame.pack(fill="x", padx=20)
        instruction_label = tk.Label(input_frame, text="Enter a target IP address or website URL to scan:", font=self.font_medium, fg="#ecf0f1", bg="#34495e")
        instruction_label.pack(side="left", padx=(0, 10))

        self.target_entry = tk.Entry(input_frame, width=30, bg="#1c2b36", fg="#ecf0f1", font=self.font_medium, insertbackground="#ecf0f1", bd=2, relief=tk.FLAT)
        self.target_entry.pack(side="left", fill="x", expand=True)

        # Port Range Input Frame
        port_frame = tk.Frame(root, bg="#34495e", padx=10, pady=5)
        port_frame.pack(fill="x", padx=20, pady=5)
        port_label = tk.Label(port_frame, text="Port Range:", font=self.font_medium, fg="#ecf0f1", bg="#34495e")
        port_label.pack(side="left", padx=(0, 10))
        
        from_label = tk.Label(port_frame, text="From", font=self.font_medium, fg="#ecf0f1", bg="#34495e")
        from_label.pack(side="left")
        self.start_port_entry = tk.Entry(port_frame, width=6, bg="#1c2b36", fg="#ecf0f1", font=self.font_medium, insertbackground="#ecf0f1", bd=2, relief=tk.FLAT)
        self.start_port_entry.pack(side="left", padx=5)
        self.start_port_entry.insert(0, "1")

        to_label = tk.Label(port_frame, text="To", font=self.font_medium, fg="#ecf0f1", bg="#34495e")
        to_label.pack(side="left")
        self.end_port_entry = tk.Entry(port_frame, width=6, bg="#1c2b36", fg="#ecf0f1", font=self.font_medium, insertbackground="#ecf0f1", bd=2, relief=tk.FLAT)
        self.end_port_entry.pack(side="left", padx=5)
        self.end_port_entry.insert(0, "1024")

        # Control Buttons Frame
        button_frame = tk.Frame(root, bg="#2c3e50")
        button_frame.pack(pady=10)

        self.scan_button = tk.Button(button_frame, text="Start Scan", command=self.start_scan_thread, font=self.font_medium, bg="#2980b9", fg="#ecf0f1", activebackground="#3498db", activeforeground="#ecf0f1", bd=0, padx=15, pady=5)
        self.scan_button.pack(side="left", padx=10)

        self.stop_button = tk.Button(button_frame, text="Stop Scan", command=self.stop_scan, font=self.font_medium, bg="#e67e22", fg="#ecf0f1", activebackground="#d35400", activeforeground="#ecf0f1", bd=0, padx=15, pady=5, state=tk.DISABLED)
        self.stop_button.pack(side="left", padx=10)

        self.clear_button = tk.Button(button_frame, text="Clear", command=self.clear_fields, font=self.font_medium, bg="#e74c3c", fg="#ecf0f1", activebackground="#c0392b", activeforeground="#ecf0f1", bd=0, padx=15, pady=5)
        self.clear_button.pack(side="left", padx=10)

        # Status Label
        self.status_label = tk.Label(root, text="Ready to scan...", font=self.font_medium, fg="#2ecc71", bg="#2c3e50")
        self.status_label.pack(pady=5)

        # Results Frame
        results_frame = tk.Frame(root, bg="#34495e", padx=10, pady=10)
        results_frame.pack(fill="both", expand=True, padx=20)

        self.results_label = tk.Label(results_frame, text="Scan Results:", font=self.font_large, fg="#ecf0f1", bg="#34495e")
        self.results_label.pack(anchor="w")

        # Output Text Area
        self.results_output = scrolledtext.ScrolledText(results_frame, wrap=tk.WORD, width=90, height=10, bg="#1c2b36", fg="#ecf0f1", font=self.font_mono, bd=2, relief=tk.FLAT)
        self.results_output.pack(pady=10, fill="both", expand=True)
        self.results_output.insert(tk.END, "Enter a target and click 'Start Scan' to begin.\n")
        self.results_output.config(state=tk.DISABLED)

        # A flag to stop the scanning thread gracefully
        self.stop_event = threading.Event()

    # --- Simulated Service Version Database ---
    # This is a simplified lookup for demonstration purposes.
    def get_service_info(self, port):
        """Returns service name, version, and description for a given port."""
        service_data = {
            21: {"name": "FTP", "version": "vsFTPd 3.0.3", "description": "Used for transferring files between a client and server."},
            22: {"name": "SSH", "version": "OpenSSH 8.2", "description": "Used for secure remote login and command execution."},
            23: {"name": "Telnet", "version": "Legacy", "description": "A legacy protocol for two-way, interactive text communication."},
            25: {"name": "SMTP", "version": "Postfix", "description": "Used for sending emails."},
            53: {"name": "DNS", "version": "BIND 9.16", "description": "Translates domain names into IP addresses."},
            80: {"name": "HTTP", "version": "Apache 2.4", "description": "Standard protocol for web traffic."},
            110: {"name": "POP3", "version": "Dovecot 2.3", "description": "Used for retrieving email from a mail server."},
            143: {"name": "IMAP", "version": "Courier-IMAP", "description": "Used for retrieving and managing emails on a mail server."},
            443: {"name": "HTTPS", "version": "nginx 1.18", "description": "Secure version of HTTP, encrypted with SSL/TLS."},
            3306: {"name": "MySQL", "version": "MySQL 8.0.21", "description": "A popular open-source relational database management system."},
            5432: {"name": "PostgreSQL", "version": "PostgreSQL 12", "description": "A powerful, open-source object-relational database system."},
            8080: {"name": "HTTP Proxy", "version": "Squid 4.13", "description": "Commonly used for proxy servers and web applications."},
            # Add more common ports and descriptions here
        }
        return service_data.get(port, {"name": "Unknown", "version": "N/A", "description": "No common service found for this port."})

    # --- Core Scanning Logic ---
    def scan_target(self, target, start_port, end_port):
        """Scans a range of ports on the given target."""
        self.results_output.config(state=tk.NORMAL)
        self.results_output.delete("1.0", tk.END)
        self.results_output.insert(tk.END, f"Starting scan on {target}...\n\n")
        self.stop_event.clear() # Clear the stop flag at the start of a new scan

        try:
            # Resolve the hostname to an IP address
            target_ip = socket.gethostbyname(target)
            self.status_label.config(text=f"Scanning target IP: {target_ip}", fg="#f1c40f")

            found_open_ports = False
            open_ports_count = 0
            for port in range(start_port, end_port + 1):
                if self.stop_event.is_set():
                    self.results_output.insert(tk.END, "\nScan stopped by user.\n")
                    break
                
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)  # Shorter timeout for faster scan

                try:
                    result = sock.connect_ex((target_ip, port))
                    if result == 0:
                        service_info = self.get_service_info(port)
                        service_name = service_info["name"]
                        service_version = service_info["version"]
                        service_desc = service_info["description"]
                        self.results_output.insert(tk.END, f"✅ Open Port: {port:<5} | Service: {service_name:<10} | Version: {service_version:<15} | Description: {service_desc}\n")
                        found_open_ports = True
                        open_ports_count += 1
                except socket.error as e:
                    # Silently ignore connection errors
                    pass
                finally:
                    sock.close()

            if not self.stop_event.is_set():
                if not found_open_ports:
                    self.results_output.insert(tk.END, "\nNo open ports found in the specified range.\n")
                
                self.results_output.insert(tk.END, f"\n--- Scan Summary ---\n")
                self.results_output.insert(tk.END, f"Total Open Ports Found: {open_ports_count}\n")
                
                self.status_label.config(text="Scan complete.", fg="#2ecc71")
            else:
                self.status_label.config(text="Scan stopped.", fg="#e74c3c")

        except socket.gaierror:
            messagebox.showerror("Invalid Target", f"Could not resolve the target: {target}. Please check the URL or IP address.")
            self.status_label.config(text="Scan failed.", fg="#e74c3c")
        except Exception as e:
            messagebox.showerror("Scan Error", f"An error occurred during the scan: {e}")
            self.status_label.config(text="Scan failed.", fg="#e74c3c")
        finally:
            self.results_output.config(state=tk.DISABLED)
            self.scan_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)

    def start_scan_thread(self):
        """Starts the scan in a separate thread to prevent GUI from freezing."""
        target = self.target_entry.get().strip()
        start_port = self.start_port_entry.get().strip()
        end_port = self.end_port_entry.get().strip()

        # Input validation
        if not target:
            messagebox.showwarning("Missing Target", "Please enter a target IP address or URL to scan.")
            return
        
        try:
            start_port = int(start_port)
            end_port = int(end_port)
            if not 1 <= start_port <= 65535 or not 1 <= end_port <= 65535 or start_port > end_port:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Port Range", "Please enter a valid port range (1-65535) where the start port is less than or equal to the end port.")
            return

        self.scan_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.status_label.config(text="Scanning in progress...", fg="#f1c40f")
        
        scan_thread = threading.Thread(target=self.scan_target, args=(target, start_port, end_port))
        scan_thread.daemon = True # Allows the thread to exit with the main program
        scan_thread.start()

    def stop_scan(self):
        """Sets the stop flag to terminate the scanning thread."""
        self.stop_event.set()
        self.status_label.config(text="Stopping scan...", fg="#f1c40f")
        self.stop_button.config(state=tk.DISABLED)
        self.scan_button.config(state=tk.NORMAL)

    def clear_fields(self):
        """Clears both the input and output text areas."""
        self.target_entry.delete(0, tk.END)
        self.results_output.config(state=tk.NORMAL)
        self.results_output.delete("1.0", tk.END)
        self.results_output.insert(tk.END, "Enter a target and click 'Start Scan' to begin.\n")
        self.results_output.config(state=tk.DISABLED)
        self.status_label.config(text="Ready to scan...", fg="#2ecc71")

# --- Main Program Execution ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ActiveReconnaissanceScanner(root)
    root.mainloop()
