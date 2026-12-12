import os

BACKEND_URL = os.environ.get(
    "BACKEND_URL",
    "https://stereo-estrogen-valid.ngrok-free.dev/",
).rstrip("/") + "/"
BACKEND_API_KEY = os.environ.get("BACKEND_API_KEY", "")
