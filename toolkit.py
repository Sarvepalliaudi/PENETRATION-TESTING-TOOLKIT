"""
PENETRATION TESTING TOOLKIT
5 Stages of Ethical Hacking - Working Independently
"""

import socket
import sys
from datetime import datetime
from modules.port_scanner import PortScanner
from modules.brute_force import BruteForcer
from modules.vulnerability_scanner import VulnerabilityScanner
from modules.report_generator import ReportGenerator


class PenetrationTestingToolkit:
    """Main Toolkit - Orchestrates all 5 stages"""
    
    def __init__(self):
        """Initialize toolkit with all modules"""
        self.port_scanner = PortScanner()
        self.brute_forcer = BruteForcer()
        self.vuln_scanner = VulnerabilityScanner()
        self.report_gen = ReportGenerator()
        self.results = {}
        self.target = None
        self.timestamp = datetime.now()
    
    def display_banner(self):
        """Display banner"""
        banner = """
        ============================================================
           PENETRATION TESTING TOOLKIT FOR B.TECH STUDENTS
                   Version 1.0 (Educational)
         5 STAGES OF ETHICAL HACKING IN ONE INTEGRATED TOOLKIT
        ============================================================
        """
        print(banner)
    
    def stage_1_reconnaissance(self, target):
        """STAGE 1: RECONNAISSANCE (Information Gathering)"""
        print("\n" + "="*60)
        print("[STAGE 1] RECONNAISSANCE - Information Gathering")
        print("="*60)
        
        self.target = target
        recon_data = {}
        
        try:
            # Get IP address
            print(f"\n[*] Resolving target: {target}")
            ip_address = socket.gethostbyname(target)
            print(f"[+] IP Address: {ip_address}")
            recon_data['ip_address'] = ip_address
            
            # Get hostname
            try:
                hostname = socket.gethostbyaddr(ip_address)
                print(f"[+] Hostname: {hostname[0]}")
                recon_data['hostname'] = hostname[0]
            except:
                pass
            
            self.results['reconnaissance'] = recon_data
            print("\n[+] Reconnaissance Complete!")
            return recon_data
            
        except socket.gaierror:
            print(f"[-] Could not resolve hostname: {target}")
            recon_data = {'error': f'Could not resolve: {target}'}
            self.results['reconnaissance'] = recon_data
            return recon_data
        except Exception as e:
            print(f"[-] Error: {e}")
            recon_data = {'error': str(e)}
            self.results['reconnaissance'] = recon_data
            return recon_data
    
    def stage_2_scanning(self, target, port_range="1-1000"):
        """STAGE 2: SCANNING & ENUMERATION (Port Discovery)"""
        print("\n" + "="*60)
        print("[STAGE 2] SCANNING & ENUMERATION - Port Discovery")
        print("="*60)
        
        print(f"\n[*] Starting port scan on {target}")
        print(f"[*] Port Range: {port_range}")
        
        # Parse port range
        if "-" in port_range:
            start_port, end_port = map(int, port_range.split("-"))
        else:
            start_port = end_port = int(port_range)
        
        # Run port scanner
        scan_results = self.port_scanner.scan(target, start_port, end_port)
        
        self.results['scanning'] = scan_results
        print(f"\n[+] Scanning Complete! Found {len(scan_results)} open ports")
        return scan_results
    
    def stage_3_vulnerability_assessment(self, target):
        """STAGE 3: VULNERABILITY ASSESSMENT (Finding Weaknesses)"""
        print("\n" + "="*60)
        print("[STAGE 3] VULNERABILITY ASSESSMENT - Finding Weaknesses")
        print("="*60)
        
        print(f"\n[*] Assessing vulnerabilities on {target}")
        
        # Get vulnerabilities based on open ports
        vuln_results = self.vuln_scanner.assess(
            target, 
            self.results.get('scanning', {})
        )
        
        self.results['vulnerabilities'] = vuln_results
        print(f"\n[+] Assessment Complete! Found {len(vuln_results)} potential vulnerabilities")
        return vuln_results
    
    def stage_4_exploitation(self, target, username="admin"):
        """STAGE 4: EXPLOITATION (Simulated Attack)"""
        print("\n" + "="*60)
        print("[STAGE 4] EXPLOITATION - Simulated Attack")
        print("="*60)
        
        print(f"\n[!] IMPORTANT: Only test on systems you own or have permission!")
        print(f"\n[*] Attempting to exploit on {target} (Educational simulation)")
        
        exploit_results = {
            'ssh_bruteforce': False,
            'ftp_bruteforce': False,
            'http_bruteforce': False,
            'message': 'Exploitation simulation (disabled for safety)'
        }
        
        print("[*] Exploitation simulated (Full exploitation disabled for safety)")
        print("[*] In real scenarios, tools would attempt:")
        print("    - SSH credential brute forcing")
        print("    - FTP credential testing")
        print("    - HTTP authentication attacks")
        
        self.results['exploitation'] = exploit_results
        return exploit_results
    
    def stage_5_reporting(self, output_file="penetration_test_report.txt"):
        """STAGE 5: REPORTING (Documentation)"""
        print("\n" + "="*60)
        print("[STAGE 5] REPORTING - Documentation")
        print("="*60)
        
        print(f"\n[*] Generating report...")
        
        report = self.report_gen.generate(
            self.target,
            self.results,
            self.timestamp
        )
        
        print("\n[+] Report generation complete!")
        self.results['reporting'] = report
        return report
    
    def run_full_test(self, target, port_range="1-1000"):
        """Execute all 5 stages"""
        self.display_banner()
        
        print(f"\n[*] Starting full penetration test on: {target}")
        print(f"[*] Timestamp: {self.timestamp}")
        
        # Run all 5 stages
        self.stage_1_reconnaissance(target)
        self.stage_2_scanning(target, port_range)
        self.stage_3_vulnerability_assessment(target)
        self.stage_4_exploitation(target)
        self.stage_5_reporting()
        
        print("\n" + "="*60)
        print("[+] PENETRATION TEST COMPLETED")
        print("="*60)
        
        return True


def main():
    """Main function"""
    toolkit = PenetrationTestingToolkit()
    
    if len(sys.argv) > 1:
        target = sys.argv[1]
        port_range = sys.argv[2] if len(sys.argv) > 2 else "1-1000"
        toolkit.run_full_test(target, port_range)
    else:
        print("\n[!] Usage: python toolkit.py <target> [port_range]")
        print("[!] Example: python toolkit.py example.com 1-1000")
        print("\n[*] Running demo on localhost...")
        toolkit.run_full_test("localhost", "1-100")


if __name__ == "__main__":
    main()
