"""
CONFIGURATION FILE
Configure toolkit settings like threading, timeouts, etc.
"""

# ==================== SCANNING CONFIGURATION ====================

# Number of threads for port scanning
# Higher = Faster (but more resource intensive)
# Recommended: 50-100 for fast scanning
SCANNER_THREADS = 50

# Socket timeout in seconds (how long to wait for response)
SCANNER_TIMEOUT = 1

# Ports to scan if not specified
DEFAULT_PORT_RANGE = "1-1000"

# ==================== BRUTE FORCE CONFIGURATION ====================

# Default username list for brute force attacks
DEFAULT_USERNAMES = [
    'admin',
    'root',
    'user',
    'test',
    'guest',
    'administrator',
    'sys',
    'system',
]

# Default password list for brute force attacks
DEFAULT_PASSWORDS = [
    'password',
    '123456',
    '12345678',
    'admin',
    'letmein',
    'welcome',
    'monkey',
    '1q2w3e4r',
    'qwerty',
    'abc123',
]

# Max brute force attempts before stopping
MAX_BRUTE_FORCE_ATTEMPTS = 1000

# ==================== VULNERABILITY DATABASE CONFIGURATION ====================

# Enable/disable specific vulnerability checks
ENABLE_CVE_CHECKS = True
ENABLE_DEFAULT_CREDENTIAL_CHECKS = True
ENABLE_WEAK_CIPHER_CHECKS = True
ENABLE_OUTDATED_SOFTWARE_CHECKS = True

# ==================== REPORTING CONFIGURATION ====================

# Default report filename
DEFAULT_REPORT_FILENAME = "penetration_test_report.txt"

# Include detailed findings in report
DETAILED_FINDINGS = True

# Include recommendations in report
INCLUDE_RECOMMENDATIONS = True

# Report format ('txt', 'html', 'json')
REPORT_FORMAT = 'txt'

# ==================== LOGGING CONFIGURATION ====================

# Enable logging to file
ENABLE_FILE_LOGGING = True

# Log file location
LOG_FILE = "toolkit.log"

# Log level (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL = "INFO"

# ==================== TARGET CONFIGURATION ====================

# Timeout for target resolution (seconds)
TARGET_TIMEOUT = 5

# Enable IPv6 scanning
ENABLE_IPV6 = False

# ==================== SECURITY CONFIGURATION ====================

# Require confirmation for exploitation stage
REQUIRE_EXPLOITATION_CONFIRMATION = True

# Enable safety limits
ENABLE_SAFETY_LIMITS = True

# Maximum parallel connections
MAX_PARALLEL_CONNECTIONS = 100

# ==================== ADVANCED SETTINGS ====================

# Use raw sockets (requires admin/root)
USE_RAW_SOCKETS = False

# Enable aggressive scanning
AGGRESSIVE_MODE = False

# Custom DNS server (leave empty for system default)
CUSTOM_DNS_SERVER = ""

# Proxy configuration (for future use)
PROXY_ENABLED = False
PROXY_HOST = ""
PROXY_PORT = 0

# ==================== HELPER FUNCTIONS ====================

def get_config(key, default=None):
    """Get configuration value"""
    return globals().get(key, default)

def set_config(key, value):
    """Set configuration value"""
    globals()[key] = value

def print_config():
    """Print all configuration settings"""
    print("\n" + "="*60)
    print("TOOLKIT CONFIGURATION")
    print("="*60)
    
    sections = {
        'SCANNING': ['SCANNER_THREADS', 'SCANNER_TIMEOUT', 'DEFAULT_PORT_RANGE'],
        'BRUTE FORCE': ['DEFAULT_USERNAMES', 'DEFAULT_PASSWORDS', 'MAX_BRUTE_FORCE_ATTEMPTS'],
        'REPORTING': ['DEFAULT_REPORT_FILENAME', 'DETAILED_FINDINGS', 'REPORT_FORMAT'],
        'LOGGING': ['ENABLE_FILE_LOGGING', 'LOG_FILE', 'LOG_LEVEL'],
        'SECURITY': ['REQUIRE_EXPLOITATION_CONFIRMATION', 'ENABLE_SAFETY_LIMITS'],
    }
    
    for section, keys in sections.items():
        print(f"\n[{section}]")
        for key in keys:
            value = globals().get(key)
            if isinstance(value, list):
                value = f"[{len(value)} items]"
            print(f"  {key} = {value}")
    
    print("\n" + "="*60)


# ==================== USAGE EXAMPLE ====================

if __name__ == "__main__":
    # Print all configuration settings
    print_config()
    
    # Example: Modify configuration
    print("\n[*] Example: Modifying configuration")
    set_config('SCANNER_THREADS', 100)
    print(f"[+] Scanner threads set to: {get_config('SCANNER_THREADS')}")
