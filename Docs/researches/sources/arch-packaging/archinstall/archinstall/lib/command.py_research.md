# Research: sources/arch-packaging/archinstall/archinstall/lib/command.py

- Purpose: Process execution abstraction for interactive and non-interactive system commands with logging, tracing, and error normalization.
- Important symbols/config: `SysCommandWorker` (pty-backed, epoll polling, buffered output, `write`, `poll`, `__contains__`), `SysCommand` (high-level blocking wrapper), `run()` (subprocess helper), `locate_binary()`, `_cmd_history`, `_cmd_output`.
- Dependencies: `os`, `pty`, `epoll`, `subprocess`, archinstall logging, exception types, VT100-cleaning utility.
- Integration role: Core execution engine for nearly all installer side effects (mounting, bootloader install, chroot commands, service operations).
- Risks: PTY-based process management is complex; child/parent wait edge cases can produce non-obvious exit handling. Command output logs can capture sensitive data if upstream callers pass secrets.
- Study notes: Understand this module first when debugging command failures, hanging operations, or mismatched exit-code behavior.
