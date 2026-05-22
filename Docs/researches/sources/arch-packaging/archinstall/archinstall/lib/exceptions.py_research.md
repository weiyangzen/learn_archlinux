# Research: sources/arch-packaging/archinstall/archinstall/lib/exceptions.py

- Purpose: Central exception taxonomy for installer/runtime failure classes.
- Important symbols/config: `RequirementError`, `DiskError`, `UnknownFilesystemFormat`, `SysCallError` (captures `message`, `exit_code`, `worker_log`), `HardwareIncompatibilityError`, `ServiceException`, `PackageError`, `Deprecated`, `DownloadTimeout`.
- Dependencies: Built-in `Exception` only.
- Integration role: Provides semantic error channels across command execution, storage workflows, networking timeout handling, and hardware validation.
- Risks: Most subclasses are marker-only; rich context exists primarily in `SysCallError`. Inconsistent throwing/catching discipline across modules can flatten diagnostics.
- Study notes: `SysCallError.worker_log` is especially important for postmortem debugging of failed shell/system commands.
