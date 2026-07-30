# Python based File-Event-Monitoring

# Overview

This is a python based File event monitoring project which monitors activities and event of selected directory like creation, deletion and modification.

It uses 'watchdog' library to detect file system events in real time and generates detailed logs containing information such as timestamps, file name, file location, file extension, and file size.

And is currently being extended into a basic File Integrity Monitoring (FIM) solution by integrating SHA-256 hashing to verify file integrity.


# Features

Current Features

- Monitor a selected directory for file system events.
- Detect file creation, modification, and deletion.
- Generate detailed logs with timestamps.
- Record file information including:
  - File name
  - File location
  - File extension
  - File size
- Generate SHA-256 hashes for monitored files to support file integrity verification.

Planned Features

- Store file hashes in a JSON database.
- Compare previous and current hashes for integrity verification.
- Detect file rename and move events.
- Generate summary reports.
- Improve log formatting and error handling.


# Technologies and libraries used

Python 3
- watchdog -Real time file system event monitoring
- hashlib  -Calculating SHA256 hash for file integrity verification
- logging  -Event logging
- os  -File and directory operations
- datetime  -Timestamp generation

# Project Structure

```
Python-File-Event-Monitor/
│
├── file_change_tracker.py # Main monitoring script
├── README.md              # Project documentation
├── logs/
│   └── file_change_log.txt
```
