# BSaveUp

[English](README.md) | [Русский](README.ru.md)

> Project status: planning / pre-alpha. BSaveUp does not perform backups yet.

BSaveUp is a scheduled backup utility that saves selected files and directories to one or multiple user-defined destinations.

The project is intended to make regular backups understandable for both home users and system administrators. Users will choose what to save, where to store it, and when the backup should run. BSaveUp will handle the routine work while keeping configuration explicit and portable.

## Planned principles

- user-selected files and directories;
- scheduled and manual backup runs;
- one or multiple destinations;
- clear configuration and predictable behavior;
- backup verification and restore support;
- Linux and macOS first.

## Current scope

This repository currently contains only the initial Python project structure and documentation. The command-line interface and backup engine will be added gradually according to the [roadmap](ROADMAP.md).

## Project structure

```text
bsaveup/
├── src/bsaveup/       # Python package
├── tests/             # Tests will be added with functionality
├── CHANGELOG.md       # Notable project changes
├── ROADMAP.md         # Planned development stages
└── pyproject.toml     # Python project metadata
```

## License

BSaveUp is released under the [MIT License](LICENSE).
