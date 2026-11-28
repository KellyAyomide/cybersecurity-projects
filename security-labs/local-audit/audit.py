import json
import platform
import sys

if __name__ == '__main__':
    print(json.dumps({'os': platform.system(), 'release': platform.release(), 'architecture': platform.machine(), 'python': platform.python_version(), 'python_supported_version_check_needed': True}, indent=2))
