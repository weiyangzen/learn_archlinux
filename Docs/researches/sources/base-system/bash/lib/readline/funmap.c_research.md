# funmap.c Research

## Purpose
Maintains Readline's command-function name registry (`FUNMAP`) so keybinding/config layers can resolve string names (e.g., `"kill-line"`) to callable `rl_command_func_t` function pointers.

## Important Symbols / Config
- Global registry state: `FUNMAP **funmap`, `funmap_program_specific_entry_start`.
- Capacity tracking: `funmap_size`, `funmap_entry`.
- Built-in map: `default_funmap[]` (large static table for Emacs/VI and core commands).
- APIs:
  - `rl_add_funmap_entry(const char *, rl_command_func_t *)`
  - `rl_initialize_funmap(void)`
  - `rl_funmap_names(void)` (returns sorted name list).
- Uses `_WIN32` and `VI_MODE` feature gates in table population.

## Dependencies
- `readline.h` for `FUNMAP` and command declarations.
- `xmalloc.h` for `xmalloc/xrealloc`.
- `_rl_qsort_string_compare` from elsewhere for sorted output.

## Integration Role
- Bridge between textual command names (from inputrc/bind logic) and actual function implementations.
- `funmap_program_specific_entry_start` delineates default vs runtime-added program-specific commands.

## Risks
- No deduplication/normalization in `rl_add_funmap_entry`; callers can register conflicting names.
- Growth strategy is manual; misuse by callers could leak/fragment if registry is churned heavily.
- Name matching behavior in other modules may be case-insensitive, which can create ambiguity (noted in VI entries comments).

## Study Notes
- `rl_funmap_names()` allocates only the pointer array, not strings.
- Registry is lazily initialized via `rl_initialize_funmap()` and guarded by `funmap_initialized`.
