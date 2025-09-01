import sys
project_home = '/home/Homestudy256/WIK-AI-2026'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

from main import app as application
