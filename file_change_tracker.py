import time
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os
import hashlib
from datetime import datetime


# Folder to monitor
FOLDER_TO_TRACK = "/home/kali/Important"  

# Log file location
LOG_FILE = "/home/kali/Desktop/file_change_log.txt"  
      
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        return None
        
def log_event(action, path):
    file_name = os.path.basename(path)
    folder = os.path.dirname(path)
    extension = os.path.splitext(path)[1]
    
    try:
        size = os.path.getsize(path)
    except FileNotFoundError:
        size = "N/A"
        
    file_hash = calculate_hash(path)    
    
    if file_hash is None:
        file_hash = "Unavailable"
    
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    message = (
        f"\n{'='*50}\n"
        f"Time      : {current_time}\n"
        f"Action    : {action}\n"
        f"File Name : {file_name}\n"
        f"Location  : {folder}\n"
        f"Extension : {extension}\n"
        f"Size      : {size} bytes\n"
        f"SHA-256   : {file_hash}\n"
        f"{'-'*50}"
    )

    logging.info(message)
    print(message)
    
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

class WatcherHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            log_event("Created", event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            log_event("Modified", event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            log_event("Deleted", event.src_path)
             

if __name__ == "__main__":
    if not os.path.exists(FOLDER_TO_TRACK):
        os.makedirs(FOLDER_TO_TRACK)
        print(f"Created folder to monitor: {FOLDER_TO_TRACK}")

    event_handler = WatcherHandler()
    observer = Observer()
    observer.schedule(event_handler, FOLDER_TO_TRACK, recursive=True)
    observer.start()
    print(f"Monitoring started on folder: {FOLDER_TO_TRACK}\nPress Ctrl+C to stop.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("Monitoring stopped.")

    observer.join()
