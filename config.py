# config.py
# Database configuration for the Inventory Management System

import os

class Config:
    """Application configuration class."""

    # Flask secret key for session management
    SECRET_KEY = os.environ.get('SECRET_KEY', 'inventory-secret-key-2024')

    # MySQL Database Configuration
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = 'chandru07'  # MySQL root password
    MYSQL_DB = 'inventory_db'

    # Admin credentials (hardcoded for simplicity)
    ADMIN_USERNAME = 'admin'
    ADMIN_PASSWORD = 'admin123'
