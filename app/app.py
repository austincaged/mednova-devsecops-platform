
import os
import logging
from flask import Flask, jsonify

app = Flask(__name__)

# Configure application logging
logging.basicConfig(level=logging.INFO)

# Application configuration
APP_NAME = "MedNova Technologies API"
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "development")


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to MedNova Technologies",
        "status": "running"
    }), 200


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/ready")
def readiness():
    return jsonify({
        "status": "ready"
    }), 200


@app.route("/api/info")
def info():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV
    }), 200


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Resource not found"
    }), 404


@app.errorhandler(500)
def internal_error(error):
    app.logger.error("Internal server error")
    return jsonify({
        "error": "Internal server error"
    }), 500

