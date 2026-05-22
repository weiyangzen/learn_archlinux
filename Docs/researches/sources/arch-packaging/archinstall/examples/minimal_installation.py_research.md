# Research: sources/arch-packaging/archinstall/examples/minimal_installation.py

## Purpose
This manifest entry is a symlink to `../archinstall/scripts/minimal.py`, a reduced installer flow that still performs partitioning, base install, bootloader setup, optional networking, and simple user/profile provisioning.

## Important Symbols / Config
- `perform_installation(...)` mounts layout, runs `minimal_installation()`, sets hostname, and installs `Bootloader.Systemd`.
- Adds packages `nano`, `wget`, `git`.
- Installs `MinimalProfile` through `ProfileConfiguration` and `profile_handler`.
- Creates `devel` user with plaintext sample password.
- `main(...)` acquires disk config via `DiskLayoutConfigurationMenu(...).show()`, saves config output, handles dry-run and TUI confirmation, then runs filesystem operations.

## Dependencies
Uses archinstall args/config, disk menu/filesystem handler, installer core, profile subsystem, network handler, TUI.

## Integration Role
Example of a constrained installer script for users who want predictable baseline behavior without full guided feature breadth.

## Risks
- Destructive disk changes once confirmation passes.
- Hard-coded weak credentials in sample path.
- Async `main` plus recursive retries can be easy to misuse when embedding.

## Study Notes
Good midpoint between trivial examples and guided full flow; easier to trace end-to-end than `guided.py`.
