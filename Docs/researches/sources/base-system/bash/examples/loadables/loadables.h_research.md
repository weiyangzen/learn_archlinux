# Research: sources/base-system/bash/examples/loadables/loadables.h

## Purpose
Common umbrella include for loadable builtin sources.

## Important Symbols/Config
- Pulls in `config.h` (if available) and core Bash interfaces: `builtins.h`, `shell.h`, `bashgetopt.h`, `common.h`.

## Dependencies
- Depends on Bash internal header installation/build layout.

## Integration Role
Normalizes include set and reduces per-file boilerplate.

## Risks
- Tight coupling to Bash internals; ABI/header drift can break out-of-tree builds.

## Study Notes
Most sample builtins include this directly instead of manually listing internals.
