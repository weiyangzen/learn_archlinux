# sandbox.c Research

## Purpose
Implements sandbox enablement checks, privilege dropping setup for child processes, and IPC relay for sandboxed log/download callbacks.

## Important Symbols / Config
- `_alpm_use_sandbox`: requires root caller, configured `sandboxuser`, and at least one sandbox feature enabled.
- `alpm_sandbox_setup_child`: applies filesystem and syscall restrictions, sets `PR_SET_NO_NEW_PRIVS` when available, then `setgid/setgroups/setuid` to sandbox user.
- `_alpm_sandbox_cb_log`, `_alpm_sandbox_cb_dl`: serialize callback payloads to a pipe.
- `_alpm_sandbox_process_cb_log`, `_alpm_sandbox_process_cb_download`: deserialize and replay into normal ALPM callback paths.

## Dependencies
- `sandbox_fs`, `sandbox_syscalls`, `util`, `log`, POSIX user/group/process syscalls.

## Integration Role
Used by download and child-exec flows to confine operations while preserving frontend-observable callbacks.

## Risks
- Pipe protocol is custom; both sides must stay structurally consistent.
- Trust boundary around callback payload sizes (`PATH_MAX` and size checks mitigate but require maintenance discipline).

## Study Notes
Design separates policy (`_alpm_use_sandbox`) from mechanism (`alpm_sandbox_setup_child`) and bridges child/parent observability via typed callback framing.
