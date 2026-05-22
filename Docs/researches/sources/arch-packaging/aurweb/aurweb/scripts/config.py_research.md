# Research: sources/arch-packaging/aurweb/aurweb/scripts/config.py

## Purpose
Command-line wrapper around aurweb configuration getters/setters/unsetters.

## Important symbols/config
- Actions: `get`, `set`, `unset`.
- `do_action(func, *args, save=True)`:
  - skips mutation when env `AUR_CONFIG_IMMUTABLE` is truthy,
  - saves config after mutating actions,
  - handles missing section/option errors.
- `parse_args()` positional args: `action`, `section`, `option`, optional `value`.

## Dependencies
- Internal: `aurweb.config` APIs (`get`, `set_option`, `unset_option`, `save`).
- Standard: `argparse`, `configparser`, `os`, `sys`.

## Integration role
- Operational helper for scripting config management and querying within deployment/maintenance flows.

## Risks
- `action_get` prints `None` if option missing after handled exception path.
- `AUR_CONFIG_IMMUTABLE` bypass is global and silent, which can mask expected writes.

## Study notes
- Action dispatch is dynamic via `getattr(sys.modules[__name__], f"action_{args.action}")`.
