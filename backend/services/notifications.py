# backend/services/notifications.py
# Simple no-op notification hooks; wire to Slack/Email later.
from typing import Optional

def notify_info(message: str, channel: Optional[str] = None):
    print(f"[INFO]{'['+channel+']' if channel else ''} {message}")

def notify_warn(message: str, channel: Optional[str] = None):
    print(f"[WARN]{'['+channel+']' if channel else ''} {message}")

def notify_error(message: str, channel: Optional[str] = None):
    print(f"[ERROR]{'['+channel+']' if channel else ''} {message}")
