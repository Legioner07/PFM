#!/usr/bin/env python3
"""
Точка входа в приложение Personal Finance Manager
"""

from src.application.app import PFMApplication

if __name__ == "__main__":
    app = PFMApplication()
    app.run()