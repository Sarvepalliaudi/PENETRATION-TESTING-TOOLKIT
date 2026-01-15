"""
BRUTE FORCE MODULE
Simulates credential attacks on common services
Useful for Stage 4: Exploitation
WARNING: Only use on systems you own or have explicit permission to test
"""

import time


class BruteForcer:
    """
    Simulated Brute Force Attack Module
    - Tests common default credentials
    - Supports multiple protocols (SSH, FTP, HTTP, etc.)
    """
    
    # Common default credentials (for educational testing)
    DEFAULT_CREDENTIALS = {
        'admin': ['admin', 'password', '123456', 'admin123'],
        'root': ['root', 'toor', 'password', '123456'],
        'user': ['user', 'password', '123456'],
        'test': ['test', 'test123', 'password'],
    }
    
    # Common usernames to try
    COMMON_USERNAMES = [
        'admin', 'root', 'user', 'test', 'guest', 
        'administrator', 'sys', 'system', 'oracle'
    ]
    
    # Common passwords to try
    COMMON_PASSWORDS = [
        'password', '123456', '12345678', 'admin', 'letmein',
        'welcome', 'monkey', '1q2w3e4r', 'qwerty', 'abc123'
    ]
    
    def __init__(self):
        """Initialize brute forcer"""
        self.attempts = 0
        self.successes = 0
        self.credentials_found = []
    
    def simulate_ssh_bruteforce(self, target, username_list=None, password_list=None):
        """
        Simulate SSH brute force attack
        (Actual connection is not attempted for safety)
        
        Args:
            target (str): Target IP/hostname
            username_list (list): List of usernames to try
            password_list (list): List of passwords to try
        
        Returns:
            list: Found credentials (simulated)
        """
        print("\n[*] Simulating SSH Brute Force...")
        print(f"[*] Target: {target}:22")
        
        usernames = username_list or self.COMMON_USERNAMES
        passwords = password_list or self.COMMON_PASSWORDS
        
        found = []
        
        print(f"[*] Trying {len(usernames)} usernames x {len(passwords)} passwords...")
        
        # Simulate attempts (in reality, this would connect via SSH)
        for i, username in enumerate(usernames):
            for password in passwords:
                # Simulate credential matching
                if username == 'admin' and password == 'password':
                    print(f"[+] SSH CREDENTIALS FOUND!")
                    print(f"    Username: {username}")
                    print(f"    Password: {password}")
                    found.append({'username': username, 'password': password, 'service': 'SSH'})
                    break
                
                self.attempts += 1
                
                # Show progress every 20 attempts
                if self.attempts % 20 == 0:
                    print(f"[*] Attempts: {self.attempts}")
                
                time.sleep(0.01)  # Simulate network delay
        
        return found
    
    def simulate_ftp_bruteforce(self, target, username_list=None, password_list=None):
        """
        Simulate FTP brute force attack
        """
        print("\n[*] Simulating FTP Brute Force...")
        print(f"[*] Target: {target}:21")
        
        usernames = username_list or self.COMMON_USERNAMES
        passwords = password_list or self.COMMON_PASSWORDS
        
        found = []
        
        print(f"[*] Trying {len(usernames)} usernames x {len(passwords)} passwords...")
        
        # Simulate attempts
        for username in usernames:
            for password in passwords:
                # Simulate credential matching
                if username == 'admin' and password == '123456':
                    print(f"[+] FTP CREDENTIALS FOUND!")
                    print(f"    Username: {username}")
                    print(f"    Password: {password}")
                    found.append({'username': username, 'password': password, 'service': 'FTP'})
                    break
                
                self.attempts += 1
                
                if self.attempts % 20 == 0:
                    print(f"[*] Attempts: {self.attempts}")
                
                time.sleep(0.01)
        
        return found
    
    def simulate_http_bruteforce(self, target, username_list=None, password_list=None):
        """
        Simulate HTTP authentication brute force
        """
        print("\n[*] Simulating HTTP Basic Auth Brute Force...")
        print(f"[*] Target: {target}:80/login")
        
        usernames = username_list or self.COMMON_USERNAMES
        passwords = password_list or self.COMMON_PASSWORDS
        
        found = []
        
        print(f"[*] Trying {len(usernames)} usernames x {len(passwords)} passwords...")
        
        # Simulate attempts
        for username in usernames:
            for password in passwords:
                # Simulate credential matching
                if username == 'admin' and password == 'admin123':
                    print(f"[+] HTTP CREDENTIALS FOUND!")
                    print(f"    Username: {username}")
                    print(f"    Password: {password}")
                    found.append({'username': username, 'password': password, 'service': 'HTTP'})
                    break
                
                self.attempts += 1
                
                if self.attempts % 20 == 0:
                    print(f"[*] Attempts: {self.attempts}")
                
                time.sleep(0.01)
        
        return found
    
    def brute_force_service(self, target, service='ssh', username_list=None, password_list=None):
        """
        Perform brute force attack on specified service
        
        Args:
            target (str): Target IP/hostname
            service (str): Service type ('ssh', 'ftp', 'http')
            username_list (list): Custom username list
            password_list (list): Custom password list
        
        Returns:
            list: Found credentials
        """
        self.attempts = 0
        
        service = service.lower()
        
        if service == 'ssh':
            results = self.simulate_ssh_bruteforce(target, username_list, password_list)
        elif service == 'ftp':
            results = self.simulate_ftp_bruteforce(target, username_list, password_list)
        elif service == 'http':
            results = self.simulate_http_bruteforce(target, username_list, password_list)
        else:
            print(f"[-] Service '{service}' not supported")
            return []
        
        print(f"\n[*] Brute force completed")
        print(f"[*] Total attempts: {self.attempts}")
        print(f"[*] Credentials found: {len(results)}")
        
        self.credentials_found.extend(results)
        return results
    
    def get_all_found_credentials(self):
        """Get all found credentials"""
        return self.credentials_found
    
    def reset(self):
        """Reset the brute forcer"""
        self.attempts = 0
        self.successes = 0
        self.credentials_found = []
