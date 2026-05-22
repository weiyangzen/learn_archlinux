# Research: sources/arch-packaging/archinstall/docs/examples/python.rst

## Purpose
This reStructuredText page documents how to run `archinstall` in Python module mode and how to add a custom script under the repository’s `archinstall/scripts` directory so it can be invoked with the module entrypoint.

## Important Symbols / Config / Interfaces
- Module invocation pattern: `python -m archinstall`.
- Script selection flag: `--script test_installer` (text also shows `python -m archinstall test_installer` later; this is a minor documentation inconsistency to note).
- Referenced script location contract: internal `scripts` folder in the archinstall project.
- Example imports:
  - `from archinstall.lib.disk.device_handler import device_handler`
  - `from pprint import pprint`
- Example runtime behavior: `pprint(device_handler.devices)` emits structured block-device and partition metadata.
- Cross-reference dependency: `:ref:\`installing.python.manual\`` for installation steps.
- External link alias: ``.. _scripts: https://github.com/archlinux/archinstall/tree/master/archinstall/scripts``.

## Dependencies
- Python module execution support (`python -m ...`).
- Installed `archinstall` package built from source/manual-install flow documented elsewhere.
- Root/superuser privileges for many disk-related API calls.
- Runtime environment with accessible block devices (example output uses `parted`-backed disk objects).

## Integration Role
- Serves as an onboarding bridge between installation docs and extension scripting.
- Encodes current operational limitation: only scripts under the packaged scripts directory are runnable in module mode.
- Demonstrates practical API surface exposure (`device_handler.devices`) for users writing custom automation/profile logic.

## Risks / Caveats
- Explicitly marked as “subject to change”; hard-coded script path constraint may be replaced by a parameter later.
- Privilege requirement creates safety risk if learners run scripts as root without guardrails.
- Command syntax inconsistency (`--script` vs positional name form) may confuse users and should be validated against CLI behavior.
- Example output includes concrete device metadata, which could mislead readers into assuming identical structures across versions.

## Study Notes
- Treat this file as usage guidance, not stable API guarantee.
- If maintaining docs, verify current CLI parser behavior and align all invocation examples to one canonical form.
- Pair with install docs and scripts folder contents to understand what names are discoverable at runtime.
- For safe experimentation, test with read-only inspection scripts before any mutating disk operations.
