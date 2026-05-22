# hook.h Research

## Purpose
Declares hook entry point and canonical hook file suffix.

## Important Symbols And Config
- `ALPM_HOOK_SUFFIX` = `.hook`
- `_alpm_hook_run(alpm_handle_t *handle, alpm_hook_when_t when)`
- Include guard: `ALPM_HOOK_H`

## Dependencies
- Includes `alpm.h`.

## Integration Role
- Bridge from transaction engine to hook subsystem.

## Risks
- Small surface but operational impact is large because hook execution can alter transaction behavior.

## Study Notes
- Suffix constant is used by directory scanner to filter candidate files.
