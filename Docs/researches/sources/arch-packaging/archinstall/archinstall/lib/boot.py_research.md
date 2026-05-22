# Research: sources/arch-packaging/archinstall/archinstall/lib/boot.py

- Purpose: Context manager for temporary booting the target root filesystem using `systemd-nspawn`, then running commands inside that booted environment.
- Important symbols/config: `Boot` class with singleton-like `_active_boot`, lifecycle methods `__enter__`/`__exit__`, readiness detection via `b' login:'`, wrappers `SysCommand()` and `SysCommandWorker()` that proxy through `systemd-run --machine=archinstall --pty`.
- Dependencies: `SysCommand`/`SysCommandWorker` from `command.py`, `SysCallError`, logging.
- Integration role: Used by installer keyboard localization routines that require system services in a running target OS rather than plain chroot operations.
- Risks: Single active session model (`_active_boot`) prevents parallel boots; shutdown depends on container state and may raise if session/`shutdown` exit codes disagree.
- Study notes: This module is a narrow, operational bridge between file-based chroot setup and service-aware runtime configuration.
