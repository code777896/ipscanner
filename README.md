# 🕵️‍♂️ Active Reconnaissance Scanner

An advanced GUI-based port scanning tool built using Python and Tkinter.
This project performs Active Network Reconnaissance by scanning a target IP address or domain for open ports and identifying the possible services running on them.

![image alt](https://github.com/code777896/ipscanner/blob/4841a20eec5c94bdf664866f184ea7f05350f69f/1.png)

![image alt](https://github.com/code777896/ipscanner/blob/34cea76f926d837fe65e26bd437d1bd051ed9652/2.png)

# 🚀 Features

🔹 Modern GUI Interface – Built with Tkinter for a clean, user-friendly design.

🔹 Custom Port Range – Scan any port range (1–65535).

🔹 Real-time Scan Status – Displays scanning progress and results in a scrollable text area.

🔹 Threaded Scanning – Uses Python’s threading module to keep the interface responsive.

🔹 Service Identification – Maps common ports to known services (HTTP, SSH, FTP, etc.).

🔹 Control Buttons – Start, Stop, and Clear options for full control.

🔹 Color-coded UI – Clean dark theme with modern styled buttons.



# ⚙️ Tech Stack

- Python 3

- Tkinter (GUI)

- Socket (Network connections)

- Threading (Parallel scan execution)



# 🧩 How It Works

- Enter a target IP or domain name.

- Select the port range (default: 1–1024).

- Click Start Scan to begin scanning.

- The tool attempts to connect to each port in the given range.

- Open ports and their related services are displayed in the results window.

- Click Stop Scan to halt the process anytime.



# 💡 Real-world Use Cases

- Internal network analysis and auditing

- Educational demonstrations for cybersecurity students

- Authorized penetration testing (with permission)

- Detecting and managing open ports on servers

- Lab tool for learning about TCP/IP and network services



# 🤖 AI Relation

- While the tool currently performs automated scanning, it forms the foundation for AI-based cybersecurity systems.
- Future versions can integrate machine learning for:

  Vulnerability prediction

  Risk scoring

  Anomaly detection based on past scan data



# ⚠️ Ethical & Legal Disclaimer

- This tool is intended strictly for educational and authorized security testing.
- Unauthorized scanning of public networks or systems you don’t own is illegal and unethical.
- Always obtain proper permission before scanning any network.



# 🧰 How to Run
# Clone the repository
git clone https://github.com/yourusername/Active-Reconnaissance-Scanner.git

# Navigate into the folder
cd Active-Reconnaissance-Scanner

# Run the project
python ai_project.py



# 🧑‍💻 Future Enhancements

- Multi-threaded / asynchronous scanning

- UDP port detection

- AI-based vulnerability prediction

- Export scan reports to PDF or CSV

- Integration with Nmap API
