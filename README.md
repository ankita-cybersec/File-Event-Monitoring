# Python based File-Event-Monitoring

Overview

This is a python based File event monitoring project which monitors activities and event of selected directory like creation, deletion and modification.

It uses 'watchdog' library to detect file system events in real time and generates detailed logs containing information such as timestamps, file name, file location, file extension, and file size.

And is currently being extended into a basic File Integrity Monitoring (FIM) solution by integrating SHA-256 hashing to verify file integrity.
