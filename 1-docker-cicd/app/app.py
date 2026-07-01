from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "ok",
        "message": "Docker CI/CD Pipeline Demo",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": os.getenv("APP_ENV", "development")
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/info")
def info():
    return jsonify({
        "app": "devops-showcase",
        "pipeline": "Docker CI/CD",
        "tools": ["Jenkins", "GitHub Actions", "Docker", "DockerHub"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
