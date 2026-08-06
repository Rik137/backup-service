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
- explicitly update or replace an existing backup;
- provide safe overwrite modes with confirmation, dry-run support and recovery where possible;
- include/exclude rules;
- basic integrity checks.

## 0.3 — Scheduling

- scheduled backup jobs;
- manual execution;
- watched folders: automatically save new or changed files placed in a configured directory;
- configurable delay and duplicate-event handling for watched folders;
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

## 0.6 — Distribution and platform support

- publish the Python package and `dsave` command on PyPI;
- provide documented installation and upgrade commands;
- support Linux and macOS;
- add Windows support;
- test supported operating systems automatically before releases;
- prepare native packages or installers where useful.

## Later ideas

- WebDAV, SFTP and S3-compatible storage;
- encryption;
- notifications;
- an optional graphical interface for non-technical users;
- keep the graphical interface separate from the reusable command-line core.
