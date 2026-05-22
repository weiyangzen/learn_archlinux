# Research: sources/base-system/bash/pathnames.h.in

## Purpose
`pathnames.h.in` is a configuration template header defining default absolute/installation-time paths used by Bash for host completion, startup profile, and debugger startup file location.

## Important symbols/config
- `DEFAULT_HOSTS_FILE` -> `"/etc/hosts"`.
- `SYS_PROFILE` -> `"/etc/profile"`.
- `DEBUGGER_START_FILE` -> `"@DEBUGGER_START_FILE@"` substitution token to be replaced during configure/build.

## Dependencies
- Consumed by generated `pathnames.h` (configure substitution phase).
- Used by runtime features that need fallback paths for host completion and initialization scripts.

## Integration role
- Acts as the source template for distribution-/platform-specific path defaults.
- Keeps hardcoded path policy centralized and build-configurable.

## Risks
- Wrong defaults can break startup behavior on non-standard systems.
- Configure substitution token for debugger startup must be resolved correctly; otherwise runtime references may point to literal placeholder text.

## Study notes
- Treat as template input, not final generated header.
- Path changes should be validated against packaging conventions and init-file discovery logic.
