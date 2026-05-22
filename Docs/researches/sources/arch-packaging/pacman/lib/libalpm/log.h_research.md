# log.h Research

## Purpose
Declares internal logging helper API and shared caller prefix constant.

## Important Symbols And Config
- `ALPM_CALLER_PREFIX` (`"ALPM"`)
- `_alpm_log(alpm_handle_t *handle, alpm_loglevel_t flag, const char *fmt, ...)` with printf format checking
- Include guard: `ALPM_LOG_H`

## Dependencies
- Includes `alpm.h`.

## Integration Role
- Common include for internal modules that emit log callbacks.

## Risks
- Incorrect format usage can still cause runtime issues despite compiler checks in some build settings.

## Study Notes
- Works together with `handle` callback registration and `log.c` sinks.
