
import os
from datetime import datetime


def get_application_info():
    environment = os.getenv("APP_ENV", "development")
    version = os.getenv("APP_VERSION", "1.0.0")

    return {
        "application": "Automated Deployment Demo",
        "version": version,
        "environment": environment,
        "status": "Running successfully"
    }


def display_application_info():
    info = get_application_info()

    print("============================================= - main.py:21")
    print("AUTOMATED DEPLOYMENT APPLICATION - main.py:22")
    print("============================================= - main.py:23")

    print(f"Application : {info['application']} - main.py:25")
    print(f"Version     : {info['version']} - main.py:26")
    print(f"Environment : {info['environment']} - main.py:27")
    print(f"Status      : {info['status']} - main.py:28")
    print(f"Execution   : {datetime.now().strftime('%Y%m%d %H:%M:%S')} - main.py:29")

    print("============================================= - main.py:31")


if __name__ == "__main__":
    display_application_info()
