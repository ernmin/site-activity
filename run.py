from flask import Flask, render_template, request, jsonify
from app import create_app
from dotenv import load_dotenv

load_dotenv()

app = create_app()

if __name__ == "__main__":
    app.run(port=5050, debug=True)
