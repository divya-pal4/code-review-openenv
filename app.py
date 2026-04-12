"""Hugging Face Spaces `app_file` shim; real app lives in `server.app`."""
from server.app import app

__all__ = ["app"]
