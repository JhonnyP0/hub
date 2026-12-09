from flask import Flask, jsonify, send_from_directory

SITE_DIR = "site"

app = Flask(__name__, static_folder=SITE_DIR, static_url_path="")


@app.route("/")
def index():
    return send_from_directory(SITE_DIR, "index.html")

@app.after_request
def security_headers(response):
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline'; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src https://fonts.gstatic.com; "
        "img-src 'self' data:; "
        "frame-ancestors 'none'"
    )
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    return response

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=9091)