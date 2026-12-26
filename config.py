"""
config.py — Configuration for the standalone TeraBox API.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / '.env')

# ── Server ──────────────────────────────────────────────────────────
PORT = int(os.getenv('PORT', 5001))
HOST = os.getenv('HOST', '0.0.0.0')
DEBUG = os.getenv('DEBUG', 'false').lower() == 'true'

# ── CORS ────────────────────────────────────────────────────────────
CORS_HEADERS = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
}

# ── API Branding ────────────────────────────────────────────────────
API_AUTHOR = os.getenv('API_AUTHOR', 'Sonzai X シ')
API_CONTACT = os.getenv('API_CONTACT', 'https://t.me/November2k')

# ── TeraBox ─────────────────────────────────────────────────────────
TERABOX_SCAN_TIMEOUT_SECONDS = int(os.getenv('TERABOX_SCAN_TIMEOUT_SECONDS', '25'))
