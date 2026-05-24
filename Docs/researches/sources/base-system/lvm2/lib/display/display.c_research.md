# Research: sources/base-system/lvm2/lib/display/display.c

Source group: `group-003806-8d56308d1a67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/display/display.c`

**Purpose**  
Central formatting/output layer for LVM metadata and runtime status: PV/LV/VG human-readable views, colon-delimited machine-ish legacy views, size/percent/name formatting helpers, and interactive yes/no prompt parsing.

**Important symbols / configuration**
- `_policies[]`, `get_alloc_string`, `get_alloc_from_string`, `alloc_policy_char`: allocation policy enum/string/char mapping, including backward-compat `"next free"` and `cling_by_tags -> cling` normalization.
- `get_lock_type_string` / `get_lock_type_from_string`: lock type serialization.
- `display_lvname`, `display_percent`: write into `cmd->display_buffer` ring-like region using `display_lvname_idx`.
- `_display_size` + `display_size*`: honor `cmd->current_settings` (`unit_type`, `unit_factor`, `suffix`) and `cmd->si_unit_consistency`.
- `lvdisplay_full`: major status printer with many feature branches (snapshot, thin, cache, integrity, RAID, VDO), and config toggle `global_lvdisplay_shows_full_device_path_CFG`.
- `yes_no_prompt`: strict prompt parser; defaults to `no` in silent/EOF cases; signal-aware (`sigint_allow/caught/restore`).

**Dependencies**
- Metadata/model layer: `logical_volume`, `physical_volume`, `volume_group`, segment APIs (`first_seg`, `seg_lv`, `seg_pv`, etc.).
- Activation/status queries: `lv_info`, `lv_snapshot_percent`, `lv_thin_status`, `lv_thin_pool_status`, `lv_cache_status`, `lv_vdo_pool_status`, RAID/integrity helpers.
- Config/logging/utilities: `find_config_tree_bool`, `log_print/log_error/log_warn`, `id_write_format`, `dm_snprintf`, `dm_size_to_string`, device-mapper percent/size helpers.

**Integration role**
- Used by command implementations (`pvdisplay/lvdisplay/vgdisplay` family) as canonical rendering logic.
- Bridges static metadata and live kernel state into CLI output.
- Encapsulates compatibility behavior for historical/legacy output formats.

**Risks**
- `cmd->display_buffer` reuse is stateful and not thread-safe; returned pointers are short-lived and can be overwritten by subsequent display helper calls.
- Many status branches depend on runtime availability; partial/missing state can produce mixed outputs and harder-to-test paths.
- Colon-format outputs include legacy/FIXME fields; compatibility changes can break scripts parsing exact positions.
- `yes_no_prompt` accepts only precise `yes`/`no` prefixes with newline termination semantics; unusual stdin behavior may surprise callers.

**Study notes**
- Follow call graph from command handlers into `*_display_*` functions to map exact CLI output paths.
- Track feature-specific branches in `lvdisplay_full` by LV type predicates (`lv_is_thin_pool`, `lv_is_cache`, `lv_is_vdo_pool`, etc.).
- Verify ownership/lifetime of status structs (`dm_pool_destroy(...)` paths) when modifying output logic.

---

## FILE: `sources/base-system/lvm2/lib/display/display.h`

**Purpose**  
Public interface for display/formatting services implemented in `display.c`.

**Important symbols / configuration**
- Declares all top-level printers: PV (`pvdisplay_*`), LV (`lvdisplay_*`), VG (`vgdisplay_*`), plus segment/type/tag listers.
- Declares formatting helpers for names, sizes, percents, policy/lock conversions, and percent-type strings.
- `yes_no_prompt` carries `printf`-style format checking attribute.

**Dependencies**
- Includes exported metadata types (`metadata-exported.h`) and name error type (`lvm-string.h`).
- Exposes APIs expecting `cmd_context`, LV/PV/VG structs, segment structs, and enum types (`alloc_policy_t`, `lock_type_t`, `percent_type_t`).

**Integration role**
- Stable boundary used by other LVM library/command modules to produce consistent CLI-visible rendering and prompt behavior.
- Keeps rendering policy centralized rather than duplicated in command code.

**Risks**
- Header exposes many formatting entry points tightly coupled to internal model structs; interface changes can have broad downstream impact.
- Callers must respect returned string lifetimes for display helpers tied to command memory/buffers.

**Study notes**
- Keep this header and `display.c` synchronized; adding/removing display functions here affects multiple command modules.
- When researching output regressions, start from this API list to identify which display path a command uses.

