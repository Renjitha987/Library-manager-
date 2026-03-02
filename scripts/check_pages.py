import os
import sys
import traceback

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LibraryManager.settings')
import django
django.setup()

from django.test import Client

client = Client()

urls = [
    '/',
    '/admin/',
    '/books/',
    '/books/?q=python',
    '/books/add/',
    '/members/',
    '/members/?q=John',
    '/members/memberlist/',
    '/members/add/',
    '/members/feedback/',
]

print('Checking URLs...')
for u in urls:
    try:
        resp = client.get(u)
        print(f"{u} -> {resp.status_code} ({len(resp.content)} bytes)")
    except Exception:
        print(f"{u} -> EXCEPTION")
        traceback.print_exc()
