# Research: sources/arch-packaging/archinstall/archinstall/lib/pacman/pacman.py

## Purpose
Implements `Pacman`, a thin operational wrapper around package synchronization and `pacstrap`, with retry handling and pacman lock coordination.

## Important Symbols / Config
- `Pacman.run(args, default_cmd='pacman')`:
  - Waits for `/var/lib/pacman/db.lck` to clear.
  - Wait timeout: 10 minutes, then logs error and exits process.
  - Executes via `SysCommand`.
- `ask(error_message, bail_message, func, *args, **kwargs)`:
  - Generic retry loop wrapper.
  - In non-silent mode prompts user whether to retry.
  - Raises `RequirementError` on final failure.
- `sync()`:
  - One-time database sync guard via `self.synced`.
  - Runs `pacman -Syy` through retry wrapper.
- `strap(packages)`:
  - Ensures sync first.
  - Runs plugin hooks `on_pacstrap` to mutate package list.
  - Executes `pacstrap -C /etc/pacman.conf -K <target> ... --noconfirm --needed`.

## Dependencies
- `SysCommand` command runner.
- Logging and translation: `error`, `info`, `warn`, `tr`.
- `RequirementError` for failure escalation.
- Plugin registry `plugins` (optional mutation hooks).
- `PACMAN_CONF` path constant.

## Integration Role
- Core installation execution path (`Installer` instantiates `Pacman` and calls `strap`).
- Sits between high-level install orchestration and system package tooling.
- Exposes plugin extension point to alter package set before bootstrap.

## Risks
- `run()` calls `sys.exit(1)` on lock timeout, causing hard process termination instead of exception propagation.
- Retry prompt condition uses `input(...).lower().strip() in 'y'`; empty input evaluates true in Python, potentially causing unintended retries.
- Command string is assembled with joined package names; malformed plugin output could affect command safety/behavior.
- `-Syy` forces full DB refresh each run; robust but may increase network/load cost.

## Study Notes
- The class intentionally centralizes pacman invocation policies (lock wait + retry).
- Plugin hook behavior is critical when auditing package provenance in custom install pipelines.
