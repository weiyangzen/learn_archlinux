# Research: sources/multimedia/alsa-lib/src/ucm/ucm_subs.c

Source group: `group-022910-316413d6d915`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-lib/src/ucm/ucm_subs.c`

- **Purpose**
  - Implements UCM string substitution and config-tree substitution (`${...}`) for runtime values in ALSA UCM configs.
  - Handles built-in variables (card metadata, config paths, env vars, sysfs reads, variable references), expression evaluation, and lookup-style queries with regex filtering.

- **Important symbols / configuration**
  - `uc_mgr_get_substituted_value()`: core parser/expander for `${...}` syntax, including escape handling and optional-ignore mode via `$${...}`.
  - `uc_mgr_substitute_tree()`: recursively applies substitution to config node IDs and string values, with `DefineMacro` exclusion and `${evali:...}` special replacement.
  - Resolver functions: `rval_*` family (`rval_card_*`, `rval_var`, `rval_env`, `rval_sysfs*`, `rval_eval`, `rval_card_lookup`, `rval_device_lookup`, `rval_card_info`).
  - Version gates via `uc_mgr->conf_format` (notably v3/v4/v5/v6/v8/v9 feature thresholds).
  - Lookup framework: `struct lookup_iterate`, `rval_lookup_main()` with config args `field`, `regex`, optional `return`, and per-type init/iteration hooks.
  - Sysfs range parsing: `parse_range()` / `parse_position()` support `[type=ascii|hex pos=... size=...]` prefix for `${sys:...}`/`${sys-card:...}`.

- **Dependencies**
  - Internal UCM helpers from `ucm_local.h` and `utils.c`: control-device resolution, variable access, config directory helpers.
  - ALSA config/control/PCM APIs (`snd_config_*`, `snd_ctl_*`, `snd_pcm_*`, `snd_card_next`).
  - POSIX/system APIs: `regex`, `open/read/lseek`, `lstat/readlink`, env access.
  - External evaluator hook `_snd_eval_string()` for `${eval:...}` and `${evali:...}`.

- **Integration role**
  - Sits on UCM config load/instantiation path to materialize dynamic values before sequence/device logic executes.
  - Bridges static UCM files with runtime hardware state (card info, discovered devices, sysfs content) and user/session variables.

- **Risks / edge cases**
  - Feature availability depends on `conf_format`; mis-versioned configs fail at runtime.
  - Unknown/empty substitutions can hard-fail unless ignore mode is used.
  - Lookup regex errors and missing query fields produce substitution failure.
  - Sysfs reads are runtime-fragile (missing paths, permissions, short reads, symlink assumptions).
  - Uses fixed temporary buffer `v2[128]` for substitution payload; long inline query args are rejected (`-ENOMEM` path).
  - Error handling is mostly fail-fast; one unresolved variable can abort full subtree substitution.

- **Study notes**
  - Read flow in order: `uc_mgr_substitute_tree()` -> `uc_mgr_get_substituted_value()` -> `rval_*`.
  - For modern syntax behavior, focus on v8/v9 additions (`LibCaps`, sysfs ranges, `$variable` indirection in lookup/info-card fields).
  - The lookup mini-framework is reusable pattern; card/device lookups differ mainly by iterator init and return converter.

---

## FILE: `sources/multimedia/alsa-lib/src/ucm/utils.c`

- **Purpose**
  - Provides UCM utility infrastructure: logging wrappers, control-device discovery/cache, config loading, list/value lifecycle management, variable CRUD, and global manager-card registry.

- **Important symbols / configuration**
  - Control helpers: `uc_mgr_get_master_ctl()`, `uc_mgr_get_ctl_by_card()`, `uc_mgr_get_ctl_by_name()`, `uc_mgr_open_ctl()`.
  - Control cache model: `struct ctl_list` with `dev_list`, `slave` flag, `ucm_group` handling (`_snd_is_ucm_device` offset logic).
  - Config path selection: `uc_mgr_config_dir(format)` choosing `ALSA_CONFIG_UCM2_VAR` vs `ALSA_CONFIG_UCM_VAR` and defaults.
  - Config loader: `uc_mgr_config_load_into()` / `uc_mgr_config_load()` with include-path setup.
  - Variable store: `uc_mgr_get_variable()`, `uc_mgr_set_variable()`, `uc_mgr_delete_variable()`, `uc_mgr_duplicate_variables()`.
  - Cleanup graph: `uc_mgr_free_*` functions for sequences/devices/modifiers/verbs/manager.
  - Global card mapping: `uc_mgr_card_open()/close()`, `uc_mgr_alibcfg_by_device()` for `_ucmXXXX.*` private ALSA names.
  - Sysfs root: `uc_mgr_sysfs_root()` honoring `SYSFS_PATH` env override.

- **Dependencies**
  - ALSA control/config APIs (`snd_ctl_*`, `snd_config_*`, `_snd_config_load_with_include`).
  - Linked-list macros/structures from ALSA internals.
  - pthread mutex for global `ucm_cards` registry synchronization.
  - Env vars and libc allocation/string routines.

- **Integration role**
  - Core runtime backbone used by parser/substitution/verb-device execution paths.
  - Ensures consistent control handle reuse and identity matching across multiple device naming forms.
  - Exposes local config retrieval by synthetic device name for ALSA private routing.

- **Risks / edge cases**
  - `uc_mgr_get_master_ctl()` errors if multiple non-slave controls exist; callers may see null behavior unexpectedly.
  - Control cache correctness depends on device-name normalization and `ucm_group`; misclassification could duplicate/open extra handles.
  - Extensive manual memory/list ownership; leaks or double-frees likely if future struct fields evolve without matching free paths.
  - Thread safety is limited to global card registry; most per-manager list operations appear single-thread-assumed.
  - `uc_mgr_get_ctl_by_name()` iterates cards dynamically and may open controls repeatedly; performance and transient failures can affect lookups.

- **Study notes**
  - Start with `uc_mgr_open_ctl()` to understand control identity/caching semantics.
  - Pair each allocator/adder path with matching `uc_mgr_free_*` to verify ownership.
  - Cross-reference with `ucm_subs.c` for how variable store and ctl lookup helpers are consumed during substitution.

