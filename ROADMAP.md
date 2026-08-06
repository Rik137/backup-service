# BSaveUp roadmap

This roadmap describes the intended direction, not fixed release dates. Each stage will be refined before implementation.

## 0.1 — Foundation

- basic command-line interface (in progress);
- safe local file and directory copying (implemented);
- human-readable configuration file;
- source and destination definitions;
- dry-run mode and clear error messages.

## 0.2 — Local backups

- back up selected files and directories;
- create local archives;
- include/exclude rules;
- basic integrity checks.

## 0.3 — Scheduling

- scheduled backup jobs;
- manual execution;
- run history and logs;
- missed-run handling.

## 0.4 — Multiple destinations

- save one backup to several destinations;
- independent destination status;
- initial remote storage support.

## 0.5 — Restore and reliability

- list available backups;
- verify backup integrity;
- guided restore;
- retention policies and safe cleanup.

## Later ideas

- WebDAV, SFTP and S3-compatible storage;
- encryption;
- notifications;
- packaged installers for supported operating systems.
