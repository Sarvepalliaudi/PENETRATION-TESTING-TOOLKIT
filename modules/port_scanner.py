"""
PORT SCANNER MODULE
Scans target for open ports and identifies services
Useful for Stage 2: Scanning & Enumeration
"""

import socket
import threading
from queue import Queue


class PortScanner:
    """
    Simple Port Scanner
    - Multi-threaded scanning for speed
    - Identifies open ports and common services
    """
    
    # Common port-to-service mapping
    COMMON_PORTS = {
        20: "FTP-DATA",
        21: "FTP",
        22: "SSH",
        23: "TELNET",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        3389: "RDP",
        5432: "PostgreSQL",
        8080: "HTTP-Alt",
        8443: "HTTPS-Alt",
        5900: "VNC"
    }
    
    def __init__(self):
        """Initialize scanner"""
        self.open_ports = {}
        self.lock = threading.Lock()
    
    def get_service_name(self, port):
        """Get service name for a port"""
        return self.COMMON_PORTS.get(port, "Unknown")
    
    def check_port(self, host, port):
        """
        Check if a port is open on the target host
        """
        try:
            # Create socket with timeout
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            
            # Try to connect
            result = sock.connect_ex((host, port))
            sock.close()
            
            if result == 0:
                # Port is open
                service = self.get_service_name(port)
                
                with self.lock:
                    self.open_ports[port] = service
                    print(f"[+] Port {port:5d} - OPEN ({service})")
                
                return True
            
            return False
            
        except socket.error as e:
            print(f"[-] Error scanning port {port}: {e}")
            return False
    
    def scan(self, target, start_port=1, end_port=1000, threads=50):
        """
        Scan target for open ports
        
        Args:
            target (str): Target IP or hostname
            start_port (int): Starting port number
            end_port (int): Ending port number
            threads (int): Number of threads for parallel scanning
        
        Returns:
            dict: Dictionary of open ports and services
        """
        print(f"\n[*] Scanning {target} from port {start_port} to {end_port}")
        print(f"[*] Using {threads} threads...")
        
        self.open_ports = {}
        
        # Validate port range
        if start_port < 1 or end_port > 65535:
            print("[-] Invalid port range (1-65535)")
            return {}
        
        # Create thread queue
        port_queue = Queue()
        
        # Add all ports to queue
        for port in range(start_port, end_port + 1):
            port_queue.put(port)
        
        # Worker function for threads
        def worker():
            while not port_queue.empty():
                try:
                    port = port_queue.get(timeout=1)
                    self.check_port(target, port)
                    port_queue.task_done()
                except:
                    break
        
        # Create and start threads
        thread_list = []
        for _ in range(min(threads, end_port - start_port + 1)):
            thread = threading.Thread(target=worker, daemon=True)
            thread.start()
            thread_list.append(thread)
        
        # Wait for all threads to complete
        for thread in thread_list:
            thread.join()
        
        return self.open_ports
    
    def get_results(self):
        """Get scan results"""
        return self.open_ports
    
    def print_results(self):
        """Print scan results in formatted table"""
        if not self.open_ports:
            print("\n[-] No open ports found")
            return
        
        print("\n" + "="*50)
        print("SCAN RESULTS")
        print("="*50)
        print(f"{'PORT':<10} {'SERVICE':<20} {'STATUS':<10}")
        print("-"*50)
        
        for port in sorted(self.open_ports.keys()):
            service = self.open_ports[port]
            print(f"{port:<10} {service:<20} {'OPEN':<10}")
        
        print("-"*50)
        print(f"Total Open Ports: {len(self.open_ports)}")
        print("="*50)
