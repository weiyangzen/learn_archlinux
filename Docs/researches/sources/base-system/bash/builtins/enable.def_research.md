# Research: sources/base-system/bash/builtins/enable.def

Purpose: Implements `enable` builtin for listing/enabling/disabling builtins and optionally dynamic load/unload.

Important symbols/config:
- `enable_builtin`, `enable_shell_command`, `list_some_builtins`.
- Dynamic loading path: `dyn_load_builtin`, `dyn_unload_builtin`, `delete_builtin`, `local_dlclose`.
- Flag model: `AFLAG/DFLAG/FFLAG/NFLAG/PFLAG/SFLAG` and filter bits `ENABLED/DISABLED/SPECIAL/SILENT`.

Dependencies:
- Dynamic features gated by `HAVE_DLOPEN/HAVE_DLSYM/HAVE_DLCLOSE`.
- Integrates builtin table (`shell_builtins`, `num_shell_builtins`) and programmable completion item caches.

Integration role:
- Runtime mutator of builtin registry and enabled-state, including optional extension via shared objects.

Risks:
- Dynamic symbol naming contract (`_struct`, `_builtin_load`, `_builtin_unload`) is fragile across plugin implementations.
- Restricted shell behavior and error normalization must remain consistent for security/usability.

Study notes:
- Important operational surface when shipping loadable builtins; table reallocation and sort assumptions deserve careful review.
