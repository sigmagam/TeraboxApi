"""
app.py — Standalone TeraBox API (Flask)
Single-purpose API for TeraBox URL scraping & download link extraction.
No api_key required.
"""
import os
from pathlib import Path
from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
from werkzeug.middleware.proxy_fix import ProxyFix
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / '.env')

app = Flask(__name__)
app.url_map.strict_slashes = False
app.url_map.merge_slashes = False
app.wsgi_app = ProxyFix(
    app.wsgi_app,
    x_for=1, x_proto=1, x_host=1, x_prefix=1,
)
CORS(app, resources={r"/*": {"origins": "*"}})

from routes.terabox import terabox_bp

app.register_blueprint(terabox_bp)

from routes.terabox import terabox_download
app.add_url_rule('/dl', 'dl', terabox_download, methods=['GET', 'HEAD'])


@app.route('/')
def index():
    from config import API_AUTHOR, API_CONTACT
    return jsonify({
        "author": API_AUTHOR,
        "contact": API_CONTACT,
        "service": "TeraBox Standalone API",
        "version": "1.0.0",
        "status": "online",
        "endpoints": {
            "terabox": "/terabox?url=TERABOX_URL",
            "terabox_with_pwd": "/terabox?url=TERABOX_URL&pwd=PASSWORD"
        },
        "examples": [
            "/terabox?url=https://1024terabox.com/s/1HcZ4bbKShOS8o69NX7MXFg",
            "/terabox?url=https://1024terabox.com/s/xxxxx&pwd=1234"
        ]
    })


@app.route('/dashboard')
def dashboard():
    from config import API_AUTHOR, API_CONTACT, TERABOX_SCAN_TIMEOUT_SECONDS
    from routes.terabox import SESSION_DB_FILE, _db_get
    session = _db_get(SESSION_DB_FILE, 'current') or {}
    return render_template(
        'dashboard.html',
        author=API_AUTHOR,
        contact=API_CONTACT,
        scan_timeout=TERABOX_SCAN_TIMEOUT_SECONDS,
        uptime='Vercel',
        request_count='-',
        session_active=bool(session.get('jsToken')),
        ip_restricted=False,
        allowed_ip_count=0,
        client_ip=request.headers.get('X-Forwarded-For', request.remote_addr or '-'),
    )

@app.errorhandler(404)
def not_found(e):
    from utils import json_response
    return json_response({'error': 'Not Found'}, 404)


@app.errorhandler(500)
def server_error(e):
    from utils import json_response
    return json_response({'error': 'Internal Server Error', 'message': str(e)}, 500)


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    host = os.getenv('HOST', '0.0.0.0')
    debug = os.getenv('DEBUG', 'false').lower() == 'true'

    print(f"""
    +==========================================+
    |   TeraBox Standalone API - Flask         |
    |   Running on http://{host}:{port}        |
    +==========================================+
    """)

    app.run(host=host, port=port, debug=debug)
