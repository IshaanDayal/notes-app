"""
WSGI config for notes_api project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'notes_api.settings')

application = get_wsgi_application()
