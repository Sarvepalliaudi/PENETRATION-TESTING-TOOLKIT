# Web Application Vulnerability Scanner

**Company Name:** CODTECH IT SOLUTIONS PRIVATE LIMITED

**Intern Name:** SARVEPALLI AUDI SIVA BHANUVARDHAN

**Intern ID:** CTIS2221

**Domain:** CYBERSECURITY & ETHICAL HACKING

**Batch Duration:** 4 WEEKS

**Mentor Name:** NEELA SANTHOSH KUMAR

---

## Project Overview

A comprehensive penetration testing toolkit built in Python that covers all 5 stages of ethical hacking:

1. **Reconnaissance** - Information gathering about the target
2. **Scanning** - Port and service discovery using multi-threaded scanning
3. **Vulnerability Assessment** - Identification of known vulnerabilities
4. **Exploitation** - Simulated attack demonstrations (educational)
5. **Reporting** - Comprehensive documentation of findings

## Features

- ✅ Web-based interface (Flask)
- ✅ RESTful API endpoints
- ✅ Multi-threaded port scanning
- ✅ Vulnerability database with severity ratings
- ✅ Real-time progress tracking
- ✅ Professional report generation
- ✅ Educational and safe by design

## Quick Start

### Web Interface
```bash
python app.py
# Open http://localhost:5000
```

### Command Line
```bash
python toolkit.py <target> <port_range>
# Example: python toolkit.py localhost 1-100
```

### Windows Launcher
```bash
run.bat
```

## Project Structure

```
├── app.py                          # Flask web application
├── toolkit.py                      # Core penetration testing engine
├── config.py                       # Configuration settings
├── run.bat                         # Windows launcher
├── modules/
│   ├── port_scanner.py            # Port scanning module
│   ├── brute_force.py             # Credential attack simulation
│   ├── vulnerability_scanner.py   # Vulnerability assessment
│   ├── report_generator.py        # Report generation
│   └── __init__.py
└── templates/
    └── index.html                 # Web interface

```

## API Endpoints

- `GET /` - Web interface
- `POST /api/test` - Start penetration test
- `GET /api/status/<test_id>` - Get test status
- `GET /api/results/<test_id>` - Get test results
- `GET /api/info` - Get toolkit information

## Technology Stack

- **Language:** Python 3.12+
- **Web Framework:** Flask
- **Architecture:** Modular, independent stages
- **Scanning:** Multi-threaded socket connections
- **Database:** In-memory vulnerability database

## Important Disclaimer

⚠️ **EDUCATIONAL PURPOSE ONLY**

This toolkit is designed for educational purposes and authorized security testing only:

- Only test systems you own or have explicit permission to test
- Unauthorized access to computer systems is illegal
- Exploitation features are simulated for safety
- Always follow ethical hacking principles and legal requirements

## Usage Examples

### Run Full Test
```bash
python toolkit.py example.com 1-1000
```

### Run Individual Stages
```bash
python toolkit.py localhost 1-100
```

### Web Interface
1. Open http://localhost:5000
2. Enter target IP or domain
3. Set port range (1-1000)
4. Click "Start Penetration Test"
5. View real-time progress and results

## Modules Description

### Port Scanner
- Multi-threaded scanning for speed
- Service identification on open ports
- Configurable thread count and timeout

### Vulnerability Scanner
- Maps services to known vulnerabilities
- Severity-based categorization (CRITICAL, HIGH, MEDIUM)
- Supports: FTP, SSH, HTTP, HTTPS, MySQL

### Brute Force Module
- Simulated credential attack demonstrations
- SSH, FTP, HTTP protocol support
- Educational simulation only

### Report Generator
- Comprehensive penetration test reports
- All 5 stages documented
- Professional formatting

## System Requirements

- Python 3.6 or higher
- Windows, Linux, or macOS
- No external dependencies (uses Python standard library only)
- 50MB disk space

## Installation

1. Navigate to project directory
2. Run: `python app.py` (for web) or `python toolkit.py <target>` (for CLI)
3. No additional installation required

## Performance

- Port scanning: ~50 threads (configurable)
- Typical 1000-port scan: 60-120 seconds
- Web interface: Real-time progress updates

## output 
<img width="1919" height="1079" alt="Image" src="https://github.com/user-attachments/assets/fdd184e3-47f9-4f04-a0b5-ce940b8d88c0" />

<img width="1919" height="1027" alt="Image" src="https://github.com/user-attachments/assets/6d495ed0-c9e6-4b60-afe3-053f85090f51" />

<img width="1919" height="1066" alt="Image" src="https://github.com/user-attachments/assets/61163382-058a-45ed-9659-f44f39249cf4" />
## Support & Documentation

For more information, refer to individual module documentation in the code comments.

---

**Developed as part of CODTECH IT SOLUTIONS Cybersecurity & Ethical Hacking internship program**

*Last Updated: January 15, 2026*
