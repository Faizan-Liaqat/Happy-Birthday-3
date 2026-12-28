from flask import Flask, render_template
import os
from datetime import datetime
from flask import jsonify


def create_app() -> Flask:
    app = Flask(__name__, static_folder="static", template_folder="templates")
    recipient_name = os.environ.get("BIRTHDAY_RECIPIENT", "Friend").strip() or "Friend"
    sender_name = (
        os.environ.get("BIRTHDAY_SENDER", "Someone who cares").strip()
        or "Someone who cares"
    )

    @app.route("/")
    def index():
        return render_template(
            "index.html",
            recipient_name=recipient_name,
            sender_name=sender_name,
        )

    @app.route("/surprise")
    def surprise():
        return render_template(
            "surprise.html",
            recipient_name=recipient_name,
            sender_name=sender_name,
        )
        
    @app.route("/health")
    def health():
        return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

    return app


# For Vercel deployment
app = create_app()

if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }
    app.run(host="127.0.0.1", port=5000, debug=debug)
