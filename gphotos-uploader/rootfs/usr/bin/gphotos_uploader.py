#!/usr/bin/env python3
"""
Google Photos Uploader for Home Assistant Apps
Monitors a folder and automatically uploads photos to Google Photos
"""
import os
import sys
import time
from watchdog.observers.polling import PollingObserver as Observer
from watchdog.events import FileSystemEventHandler
from gpmc import Client

# Configuration from environment variables
WATCHED_FOLDER = os.environ.get("WATCHED_FOLDER", "/media")
AUTH_DATA = os.environ.get("AUTH_DATA", "")
DELETE_AFTER_UPLOAD = os.environ.get("DELETE_AFTER_UPLOAD", "true").lower() == "true"
FILE_EXTENSIONS = os.environ.get("FILE_EXTENSIONS", ".jpg,.jpeg,.png,.heic,.mp4,.mov,.webp").split(",")
SCAN_INTERVAL = int(os.environ.get("SCAN_INTERVAL", "10"))

# Validate required configuration
if not AUTH_DATA:
    print("ERROR: AUTH_DATA is required! Please set it in the app configuration.")
    print("To get your AUTH_DATA, follow the instructions in the documentation.")
    sys.exit(1)

# Initialize Google Photos client
try:
    client = Client(auth_data=AUTH_DATA)
    print("Successfully connected to Google Photos!")
except Exception as e:
    print(f"ERROR: Failed to connect to Google Photos: {e}")
    print("Please check your AUTH_DATA configuration.")
    sys.exit(1)

# ============ DEBUG INFO ============
print("\n" + "=" * 60)
print("DEBUG - Filesystem Information")
print("=" * 60)

# Show what's in /media, /share, /config
for debug_path in ["/media", "/share", "/config"]:
    if os.path.exists(debug_path):
        print(f"\n[{debug_path}] EXISTS - Listing contents:")
        try:
            items = os.listdir(debug_path)
            for item in items[:10]:  # Show first 10 items
                full_path = os.path.join(debug_path, item)
                if os.path.isdir(full_path):
                    print(f"  📁 {item}/")
                else:
                    print(f"  📄 {item}")
            if len(items) > 10:
                print(f"  ... and {len(items) - 10} more items")
        except Exception as e:
            print(f"  ERROR: {e}")
    else:
        print(f"\n[{debug_path}] DOES NOT EXIST")

# Show watched folder details
print(f"\n[WATCHED FOLDER] {WATCHED_FOLDER}")
if os.path.exists(WATCHED_FOLDER):
    print(f"  ✅ Exists")
    print(f"  Absolute path: {os.path.abspath(WATCHED_FOLDER)}")
    print(f"  Permissions: {oct(os.stat(WATCHED_FOLDER).st_mode)[-3:]}")
else:
    print(f"  ❌ Does NOT exist - creating it...")
    os.makedirs(WATCHED_FOLDER, exist_ok=True)

print("=" * 60 + "\n")
# ============ END DEBUG INFO ============

class PhotoHandler(FileSystemEventHandler):
    """Handler for file system events"""

    def __init__(self):
        self.processing = set()

    def on_created(self, event):
        """Handle new file creation"""
        if event.is_directory:
            return

        file_path = event.src_path
        file_ext = os.path.splitext(file_path)[1].lower()

        if file_ext not in FILE_EXTENSIONS:
            return

        # Avoid processing the same file multiple times
        if file_path in self.processing:
            return
        self.processing.add(file_path)

        print(f"[NEW] Found new file: {file_path}")
        self.process_file(file_path)

    def on_modified(self, event):
        """Handle file modifications (for files still being written)"""
        if event.is_directory:
            return

        file_path = event.src_path
        file_ext = os.path.splitext(file_path)[1].lower()

        if file_ext not in FILE_EXTENSIONS:
            return

        # Only process if not already being processed
        if file_path not in self.processing:
            self.processing.add(file_path)
            print(f"[MODIFIED] File modified: {file_path}")
            self.process_file(file_path)

    def process_file(self, file_path):
        """Process a single file: upload and optionally delete"""
        # Wait a moment to ensure file is fully written
        time.sleep(1)

        try:
            # Check if file still exists and has content
            if not os.path.exists(file_path):
                print(f"[SKIP] File no longer exists: {file_path}")
                self.processing.discard(file_path)
                return

            file_size = os.path.getsize(file_path)
            if file_size == 0:
                print(f"[SKIP] Empty file: {file_path}")
                self.processing.discard(file_path)
                return

            print(f"[UPLOAD] Uploading: {file_path} ({file_size} bytes)")

            # Upload file
            output = client.upload(target=file_path, show_progress=True)
            print(f"[SUCCESS] Uploaded: {output}")

            # Delete file after upload if configured
            if DELETE_AFTER_UPLOAD:
                max_retries = 3
                for attempt in range(max_retries):
                    try:
                        os.remove(file_path)
                        print(f"[DELETE] Removed: {file_path}")
                        break
                    except PermissionError:
                        if attempt < max_retries - 1:
                            wait_time = 0.5 * (attempt + 1)
                            print(f"[RETRY] Waiting {wait_time}s before retry...")
                            time.sleep(wait_time)
                            continue
                        print(f"[ERROR] Could not delete file after {max_retries} attempts")
                        raise
        except Exception as e:
            print(f"[ERROR] Failed to process {file_path}: {e}")
            # Try to cleanup on error
            if os.path.exists(file_path) and DELETE_AFTER_UPLOAD:
                try:
                    os.remove(file_path)
                    print(f"[CLEANUP] Removed failed file: {file_path}")
                except:
                    pass
        finally:
            self.processing.discard(file_path)

def scan_existing_files():
    """Scan for existing files in the watched folder on startup"""
    print("[SCAN] Checking for existing files in watched folder...")
    print(f"[SCAN] Watching: {WATCHED_FOLDER}")
    print(f"[SCAN] Looking for extensions: {FILE_EXTENSIONS}")

    all_files = 0
    matching_files = 0

    print("\n[SCAN] All files in watched folder:")
    for root, dirs, files in os.walk(WATCHED_FOLDER):
        for file in files:
            all_files += 1
            file_path = os.path.join(root, file)
            file_ext = os.path.splitext(file)[1].lower()

            if file_ext in FILE_EXTENSIONS:
                print(f"  ✅ {file_path} (MATCH - will be monitored)")
                matching_files += 1
            else:
                print(f"  ⏭️  {file_path} (skipped - extension: {file_ext})")

    print(f"\n[SCAN] Total files found: {all_files}")
    print(f"[SCAN] Matching files: {matching_files}")

    if matching_files > 0:
        print(f"[SCAN] These {matching_files} files will be uploaded when modified.")
    else:
        print("[SCAN] No matching files found. Waiting for new files...")

if __name__ == "__main__":
    print("=" * 60)
    print("Google Photos Uploader for Home Assistant")
    print("=" * 60)
    print(f"Watched folder: {WATCHED_FOLDER}")
    print(f"Delete after upload: {DELETE_AFTER_UPLOAD}")
    print(f"File extensions: {', '.join(FILE_EXTENSIONS)}")
    print(f"Scan interval: {SCAN_INTERVAL} seconds")
    print("=" * 60)

    # Create watched folder if it doesn't exist
    os.makedirs(WATCHED_FOLDER, exist_ok=True)

    # Scan for existing files
    scan_existing_files()

    # Start monitoring
    event_handler = PhotoHandler()
    observer = Observer()
    observer.schedule(event_handler, WATCHED_FOLDER, recursive=True)
    observer.start()

    print(f"[MONITOR] Started monitoring {WATCHED_FOLDER}...")
    print("[READY] Waiting for new files...")

    try:
        while True:
            time.sleep(SCAN_INTERVAL)
    except KeyboardInterrupt:
        print("\n[STOP] Shutting down...")
        observer.stop()
    observer.join()
    print("[STOP] Stopped.")
