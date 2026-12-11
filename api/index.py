import os
import sys

# Add backend directory to Python path for Vercel serverless function
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend")))

from main import app  # noqa: E402, F401
