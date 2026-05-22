# Research: sources/arch-packaging/archinstall/docs/cli_parameters/config/custom_commands.rst

## Purpose
Explains the `custom_commands` config entry, which runs user-provided commands after base installation inside the target system via `arch-chroot`.

## Important Symbols / Config Surface
- Top-level key: `custom_commands`
- Type: JSON array of command strings
- Example:
1. `"hostname new-hostname"`

## Dependencies
- Relies on `arch-chroot` execution context (`arch-install-scripts`).
- References repository `examples/` as additional usage material.

## Integration Role
- Extends installer behavior with post-install provisioning steps without modifying core installer code.
- Complements declarative options by enabling imperative finalization commands.

## Risks / Caveats
- Commands execute with install-time privileges in chroot; malformed or unsafe commands can break bootability or security.
- Quoting/escaping complexity is shifted to user-provided strings.
- Idempotency is not guaranteed; repeated runs can produce divergent system state.

## Study Notes
- Doc explicitly clarifies commands run in installed target environment, not in the live ISO runtime.
- Best used for small deterministic operations; larger provisioning is safer through dedicated scripts/config management.
