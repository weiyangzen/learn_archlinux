# Research: sources/arch-packaging/archinstall/archinstall/lib/log.py

- Purpose: Logging framework for terminal output, persistent install log files, optional journald forwarding, and log-sharing upload support.
- Important symbols/config: `Logger` (`path`, `directory`, `log`, `get_content`), global `logger`, level helpers (`info`, `debug`, `warn`, `error`), ANSI styling (`Font`, `_stylize_output`), `share_install_log()`.
- Dependencies: filesystem write permissions, timestamp utility, optional `systemd.journal`, urllib for upload endpoint.
- Integration role: Cross-cutting telemetry and user feedback channel consumed by virtually all modules and exception paths.
- Risks: Permission fallback rewrites log destination to current directory; debug-level logs may include sensitive command output from upstream modules.
- Study notes: Any incident analysis or support workflow depends on this module’s output fidelity and path handling.
