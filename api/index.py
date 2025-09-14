import os
import sys
from django.core.wsgi import get_wsgi_application

# Add the project base directory to the sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

application = get_wsgi_application()

# Vercel requires a callable named app
app = application