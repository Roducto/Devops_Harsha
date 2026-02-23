"""
Gunicorn entrypoint for the Flask app.
"""

from app import create_app

# Create the application for production mode
app = create_app("production")

# Allow running directly (optional)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)