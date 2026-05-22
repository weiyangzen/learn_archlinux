# Research: `sources/arch-packaging/archinstall/archinstall/scripts/minimal.py`

## Purpose
Provides a reduced/demo installation flow that installs a minimal Arch system with a fixed profile and predefined credentials.

## Important symbols / config
- `perform_installation(...)`: mounts layout, runs `minimal_installation()`, sets hostname `minimal-arch`, installs `Bootloader.Systemd`, adds `nano/wget/git`, applies `MinimalProfile`, creates user `devel` with plaintext password wrapper.
- `main(...)` is `async`: acquires disk config via `DiskLayoutConfigurationMenu(...).show()`, persists config, confirms (unless silent), executes filesystem operations, then performs install.
- Logs static credential guidance after completion:
- `root` password `airoot`
- `devel` password `devel`

## Dependencies
- Profile/model layer: `MinimalProfile`, `ProfileConfiguration`, `profile_handler`.
- Install stack: `Installer`, `FilesystemHandler`, network setup helper.
- UI/config: TUI runner, disk layout menu, delayed warning, configuration output.

## Integration role
- Serves as an opinionated lightweight entry script, likely for examples/tests/quick installs rather than full guided customization.
- Reuses shared disk/config/install primitives from `archinstall.lib` while constraining choices.

## Risks
- Security risk if used in real deployments due to predictable credentials advertised in logs.
- Hardcoded hostname/packages/profile reduce flexibility and may not match user requirements.
- Recursive async `main(...)` on abort/reject can loop repeatedly with repeated cancellation.

## Study notes
- `tui.run(main)` executes an async `main` coroutine from sync entrypoint.
- Unlike `guided.py`, this flow does not handle advanced branches (mirrors, services, snapshots, custom commands).
