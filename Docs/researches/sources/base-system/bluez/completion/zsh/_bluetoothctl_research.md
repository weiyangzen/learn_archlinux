# Research: sources/base-system/bluez/completion/zsh/_bluetoothctl

## Purpose
This file defines Zsh completion behavior for the `bluetoothctl` CLI (`#compdef bluetoothctl`). It provides command, option, and argument completions by querying live `bluetoothctl` output and dispatching to command-specific completion handlers.

## Important Symbols And Configuration
- `__bluetoothctl()`: thin wrapper for `bluetoothctl "$@" 2>/dev/null`; suppresses stderr noise during completion probing.
- `_bluezcomp_controller()`: builds `controllers` completion candidates from `bluetoothctl list` (`MAC:NAME` escaped for colons).
- `_bluezcomp_device()`: builds `devices` completion candidates from `bluetoothctl devices`.
- `_bluezcomp_agentcap()`: parses `bluetoothctl agent help`, filters out `on`/`off`, used for `--agent=` value completion.
- `_bluetoothctl_agent()` and `_bluetoothctl_advertise()`: dynamic subcommand completion from `agent help` and `advertise help`, plus explicit `help` candidate.
- `_bluetoothctl()`: main completion dispatcher.
  - Defines fallback classes: `toggle_commands`, `controller_commands`, `device_commands`.
  - Reads authoritative command set via `bluetoothctl --zsh-complete help` into `all_commands`.
  - Uses `_arguments -C` with states `command` and `argument`.
  - Validates command existence and emits `_message` for unknown commands.
  - Attempts `_call_function ret _bluetoothctl_$line[1]` then falls back to command-class logic (`on/off`, device picker, controller picker).

## Dependencies
- Runtime binaries: `bluetoothctl` from BlueZ.
- Zsh completion internals: `_arguments`, `_describe`, `compadd`, `_call_function`, `_message`, parameter expansion flags (`${(@f)...}`, pattern joins).
- Implicit dependency on Bluetooth daemon state and available adapters/devices for meaningful dynamic results.

## Integration Role
- Lives in BlueZ Zsh completion tree and is loaded by Zsh completion system.
- Bridges static option completion with dynamic command/device/controller discovery.
- Extensible design: new command handlers can be added as `_bluetoothctl_<command>` without changing the central dispatcher.

## Risks And Edge Cases
- Command parsing assumes `bluetoothctl list/devices` output format is stable (`read _ MAC NAME`); upstream format changes may degrade completion quality.
- Device/controller names containing whitespace are truncated because only one `NAME` token is captured.
- All stderr from probe commands is suppressed; useful diagnostics are hidden while debugging completion failures.
- Completion quality depends on runtime environment (Bluetooth powered, permissions, daemon availability).

## Study Notes
- The script intentionally combines dynamic discovery (`--zsh-complete help`) with fallback categories, which makes it resilient to command-set growth.
- Pattern `(${(~j.|.)toggle_commands})` is a concise Zsh idiom to generate alternation from arrays.
- Good reference for state-based `_arguments` flow and late dispatch to command-scoped helper functions.
