# Research: sources/arch-packaging/archinstall/archinstall/main.py

## Purpose
Primary runtime orchestrator for archinstall CLI startup: argument handling, environment checks, network/package-db preparation, script dispatch, and top-level error/log/reporting flow.

## Important symbols/config
- `_log_sys_info()`: logs hardware and pre-install disk layout for diagnostics.
- `_check_online(wifi_handler=None)`: pings `1.1.1.1`; optionally runs TUI Wi-Fi flow on unreachable network.
- `_fetch_arch_db()`: runs `Pacman.run('-Sy')`; provides user-facing and debug diagnostics on failure.
- `_list_scripts()`: enumerates `archinstall/scripts/*.py` except `__init__`.
- `_share_log_command()`: interactive confirmation + upload install log to `https://paste.rs` (10 MiB cap).
- `run()`: core orchestration path.
  - Parses args via `ArchConfigHandler`.
  - Handles help and `share-log` subcommand.
  - Resolves selected install script.
  - Enforces root (`os.getuid() == 0`) except pre-root actions.
  - Saves/restores console font via translation handler (restore done in `main()`).
  - Optional online checks (`--offline`, `--skip-wifi-check`, `--skip-version-check`).
  - Optional version-upgrade notification.
  - Logs ISO vs host mode (`running_from_iso()`).
  - Dynamically imports and executes `archinstall.scripts.<script>.main(arch_config_handler)`.
- `_error_message(exc)`: prints traceback + bug-report and share-log guidance.
- `main()`: protected wrapper around `run()`; always restores console font and returns final exit code.

## Dependencies
- Standard library: `importlib`, `os`, `sys`, `textwrap`, `time`, `traceback`, `pathlib.Path`.
- Internal components:
  - Args/commands: `ArchConfigHandler`, `SubCommand`.
  - Hardware/disk: `SysInfo`, `disk_layouts`.
  - Logging: `debug`, `info`, `warn`, `error`, `logger`, `share_install_log`.
  - Networking: `WifiHandler`, `ping`.
  - Package/version: `Pacman`, `check_version_upgrade`.
  - I18n/UI: `tr`, `translation_handler`, `tui`, `Confirmation`, `MenuItemGroup`.
  - Runtime context: `running_from_iso`.

## Integration role
This file is the command-and-control layer joining CLI parsing, environment readiness, user interaction (TUI), package manager bootstrap, and selected installer script execution. It is the operational bridge between reusable `lib/*` components and concrete script entrypoints in `archinstall/scripts`.

## Risks
- Dynamic import (`importlib.import_module`) can fail at runtime for missing/renamed scripts; no local guard before import.
- `_check_online()` only handles an `OSError` branch containing `Network is unreachable`; other connectivity failures may bypass Wi-Fi remediation.
- `run()` uses `exit(0)` for `share-log` case instead of return; this can complicate embedding/testing contexts.
- Network and pacman sync behaviors are side-effect heavy; failures affect startup path and can be environment-sensitive.
- Uses `SysInfo._graphics_devices()` (private-style API), which may be brittle if internal interface changes.

## Study notes
- Control flow is intentionally staged: parse -> special commands -> privilege -> environment prep -> script dispatch.
- Error strategy is centralized in `main()` + `_error_message()`, reducing duplicated exception handling.
- Translation/font lifecycle matters: `save_console_font()` occurs before potentially interactive work; `restore_console_font()` is guaranteed in `finally`.
- Offline and skip flags materially alter startup behavior and are key for debugging deployment-specific issues.
