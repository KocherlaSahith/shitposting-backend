import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

application = get_wsgi_application()

# For local development, we need to export the application
# For Vercel, it will use the 'app' variable from api/index.py
app = application