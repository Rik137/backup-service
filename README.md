# BSaveUp

[English](README.md) | [Русский](README.ru.md)

> Project status: pre-alpha. The current version performs only a safe local copy.

BSaveUp is a command-line backup utility for administrators. Its long-term goal is to save selected files and directories to one or multiple destinations, manually or on a schedule.

The command-line core is developed first. A graphical application for non-technical users may be created later as a separate project built on the same core.

## Quick start

No installation is required at this stage:

```bash
./dsave --version
./dsave -h
./dsave <source> <destination>
```

For example, this copies `Documents` to `/Volumes/Backup/Documents`:

```bash
./dsave ~/Documents /Volumes/Backup
```

The command creates the destination directory when needed. It refuses to overwrite an existing target.

## Planned principles

- user-selected files and directories;
- scheduled and manual backup runs;
- one or multiple destinations;
- clear configuration and predictable behavior;
- backup verification and restore support;
- Linux and macOS first.

## Current scope

The first working command can copy one local file or directory to a local destination. Scheduling, archives, remote storage, versioned copies and restore are not implemented yet. They will be added gradually according to the [roadmap](ROADMAP.md).

## Project structure

```text
bsaveup/
├── src/bsaveup/       # Python package
├── tests/             # Automated tests
├── dsave              # Local command, no installation required
├── CHANGELOG.md       # Notable project changes
├── ROADMAP.md         # Planned development stages
└── pyproject.toml     # Python project metadata
```

## License

BSaveUp is released under the [MIT License](LICENSE).
