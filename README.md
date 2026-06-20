# Advanced Port Scanner

A Python-based GUI Port Scanner built using Tkinter and Socket Programming. The application allows users to scan a target host for open TCP ports, identify common services, perform banner grabbing, and generate a scan summary report.

## Features

* Scan target IP addresses and hostnames
* Hostname to IP resolution
* Open TCP port detection
* Common service identification
* Banner grabbing for service information
* Scan summary report
* Risk level assessment
* Scan duration tracking
* Export scan results to TXT files
* User-friendly Tkinter GUI
* Multithreaded scanning for improved performance

## Technologies Used

* Python 3
* Tkinter
* Socket Programming
* Multithreading
* File Handling

## Project Structure

advanced_port_scanner/

├── main.py

├── scanner.py

├── README.md

└── screenshots/

## How It Works

1. Enter a target hostname or IP address.
2. Specify the start and end port range.
3. Start the scan.
4. The application:

   * Resolves the hostname to an IP address.
   * Scans the specified TCP ports.
   * Identifies open ports.
   * Attempts banner grabbing on detected services.
   * Generates a scan summary.
5. Results can be exported to a text file.

## Example Output

Target: 192.168.1.42

Resolved IP: 192.168.1.42

Open Ports Found: 12

Risk Level: High

Port 21 OPEN (FTP)

Banner: 220 vsFTPd 2.3.4

Port 22 OPEN (SSH)

Banner: SSH-2.0-OpenSSH_4.7

## Learning Outcomes

This project helped me gain hands-on experience with:

* TCP/IP Networking
* Socket Programming
* Port Scanning Concepts
* Banner Grabbing Techniques
* Multithreading in Python
* GUI Development with Tkinter
* Cybersecurity Reconnaissance Fundamentals

## Disclaimer

This project is intended for educational purposes and should only be used on systems you own or have explicit authorization to assess.

## Future Improvements

* Service version detection
* PDF report generation
* Scan history management
* Advanced service fingerprinting
* Vulnerability database integration

## Author

Raksha S

GitHub: https://github.com/Raksha-15
