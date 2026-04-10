"""
Configuration module for the Todo App
Contains all configuration variables used across the application
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database Configuration
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://neondb_owner:npg_yUjW87pcOiHt@ep-bitter-meadow-an2oe3s1-pooler.c-6.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
)

# API Configuration
API_TITLE = "Todo App API"
API_DESCRIPTION = "A simple todo application API with FastAPI and Neon PostgreSQL"
API_VERSION = "0.1.0"

# Server Configuration
HOST = "0.0.0.0"
PORT = 8000
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# CORS Configuration
CORS_ORIGINS = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:8000",
    "http://localhost:8080",
    "*"  # Allow all origins
]

CORS_CREDENTIALS = True
CORS_METHODS = ["*"]
CORS_HEADERS = ["*"]

# Pagination (for future use with large datasets)
PAGE_SIZE = 20

# Logging
LOG_LEVEL = "INFO"
