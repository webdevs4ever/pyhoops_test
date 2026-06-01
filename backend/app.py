"""
PyHoops - Fantasy Basketball Prediction App
Flask Backend Entry Point

STATIC MODE ACTIVE: The frontend is currently deployed as a static site (GitHub Pages).
This backend is inactive in production but still runs locally for learning exercises.

Before re-enabling Flask for production, review and decide:
  1. serve_frontend() catch-all — is Flask still serving the React build, or is there a CDN?
  2. CORS origins — update to match your actual deployed frontend URL.
  3. Port — confirm 5000 doesn't conflict with anything in your hosting environment.
  4. Secret key — app.config['SECRET_KEY'] will be required for sessions in v1.5+.
  5. Debug mode — set DEBUG=False and use environment variables in production.
"""

import os
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from routes.players import players_bp
from routes.stats import stats_bp

FRONTEND_DIST = os.path.join(os.path.dirname(__file__), '..', 'frontend', 'dist')

def create_app():
    app = Flask(__name__, static_folder=FRONTEND_DIST, static_url_path='')

    app.config['DEBUG'] = True
    app.config['JSON_SORT_KEYS'] = False

    # CORS only needed when running the Vite dev server separately
    CORS(app, origins=['http://localhost:5173'])

    app.register_blueprint(players_bp, url_prefix='/api/players')
    app.register_blueprint(stats_bp, url_prefix='/api/stats')

    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({
            'status': 'healthy',
            'service': 'PyHoops Backend',
            'version': '1.0.0'
        })

    # Serve React app — catch-all must come after all API routes
    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve_frontend(path):
        full_path = os.path.join(app.static_folder, path)
        if path and os.path.exists(full_path):
            return send_from_directory(app.static_folder, path)
        return send_from_directory(app.static_folder, 'index.html')

    return app


if __name__ == '__main__':
    app = create_app()
    print("PyHoops running on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
