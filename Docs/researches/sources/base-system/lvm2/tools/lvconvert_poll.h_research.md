# Research: sources/base-system/lvm2/tools/lvconvert_poll.h

Source group: `group-003874-ad463b038f5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/tools/license.inc`
- **Purpose:** Shared license/copyright header include for LVM2 tool sources.
- **Important symbols/configuration:** None; comment-only legal boilerplate.
- **Dependencies:** None at compile/runtime.
- **Integration role:** Standardizes LGPLv2.1 notice across source files.
- **Risks:** Low technical risk; legal text drift if not kept consistent with project policy.
- **Study notes:** No behavior here; skip during functional tracing.

### `sources/base-system/lvm2/tools/lv_props.h`
- **Purpose:** Central macro list of LV property predicates (`lvp(...)`) used by command parsing/filtering.
- **Important symbols/configuration:** `lvp(is_locked)`, `lvp(is_partial)`, `lvp(is_thin_snapshot)`, `lvp(is_cache_origin)`, etc.; comment mandates updating `toollib.c:_lv_is_prop()` when adding entries.
- **Dependencies:** Macro-expansion pattern from includer; status/type helpers defined elsewhere.
- **Integration role:** Provides a canonical property vocabulary used in command rules and LV selection logic.
- **Risks:** Adding/removing properties without syncing `toollib.c` can silently break CLI property matching.
- **Study notes:** Compare with `lv_types.h`; properties are state/flags, not segment “type” strings.

### `sources/base-system/lvm2/tools/lv_types.h`
- **Purpose:** Central macro list of LV type tokens (`lvt(...)`) used in command definitions and LV suffix parsing.
- **Important symbols/configuration:** `linear`, `striped`, `snapshot`, `cache`, `raid*`, `thin*`, `vdo*`, `writecache`, `zero`, `error`; comment mandates updating `toollib.c:_lv_is_type()`.
- **Dependencies:** Macro-expansion pattern; type-test helpers and command definition system.
- **Integration role:** Canonical LV type enum/string mapping for command dispatch and validation.
- **Risks:** Desync with `toollib.c` leads to invalid type filtering/CLI behavior.
- **Study notes:** Distinguish `snapshot` type alias comment (`lv_is_cow`, `lv_is_thick_snapshot`) from thin snapshot handling elsewhere.

### `sources/base-system/lvm2/tools/lvchange.c`
- **Purpose:** Implements `lvchange` subcommands for LV property mutation, activation/refresh/monitoring/polling, resync, rebuild, and related checks.
- **Important symbols/configuration:**
- `MR_COMMIT`/`MR_RELOAD`: internal metadata write/reload request flags.
- `_option_allows_group_commit()` vs `_option_requires_direct_commit()`: two-phase option processing model.
- Command entrypoints: `lvchange_properties_cmd`, `lvchange_activate_cmd`, `lvchange_refresh_cmd`, `lvchange_resync_cmd`, etc.
- Many arg gates: `permission_ARG`, `cachemode_ARG`, `vdosettings_ARG`, `integritysettings_ARG`, `activate_ARG`, `monitor_ARG`, `poll_ARG`.
- **Dependencies:** Heavy coupling to tool/metadata/activation stack (`process_each_lv`, `lv_update_and_reload`, `vg_write/vg_commit`, `lockd_lv`, `dmeventd`, raid/cache/vdo/thin helpers).
- **Integration role:** Main mutation orchestrator between CLI options and metadata/kernel table transitions; preserves compatibility paths that combine activation with property changes.
- **Risks:**
- Complex side-effect ordering (archive/commit/reload/backup) can regress consistency.
- Hidden LV exceptions are selective; misclassification can allow/block unsafe operations.
- Compatibility behavior combining activation + other ops is explicitly “ugly” and hard to reason about.
- Interactive prompts (`yes/no`) affect control flow and automation reliability.
- **Study notes:**
- Trace `_lvchange_properties_single` first; it is the core batching/commit logic.
- Then inspect specialized mutators (`_lvchange_cache`, `_lvchange_vdo`, `_lvchange_integrity`, `_lvchange_persistent`).
- Locking/visibility policy is split across `_check` callbacks per command.

### `sources/base-system/lvm2/tools/lvconvert.c`
- **Purpose:** Implements `lvconvert` command family: mirror/raid reshape, snapshot split/merge, thin/cache/vdo conversions, pool metadata swap, repair flows, writecache attach/detach, and polling setup.
- **Important symbols/configuration:**
- `struct lvconvert_params`: shared parse/state carrier (type, mirrors, region/stripe settings, allocation, polling, names).
- Conversion categorization: `conversion_type_t` with `CONV_SPLIT_MIRRORS` and `CONV_OTHER`.
- Poll plumbing: `_create_id`, `_lvconvert_poll_by_id`, `struct convert_poll_id_list`, `struct lvconvert_result`.
- Extensive command entrypoints (`lvconvert_*_cmd`) per command def.
- **Dependencies:** Very broad: metadata allocation/manipulation, lvmpolld, raid/mirror/cache/thin/vdo/integrity libraries, lockd, external repair binaries (`thin_repair`, `cache_repair`, optional `thin_dump`).
- **Integration role:** High-level conversion router from CLI intent to type-specific transformation routines; also mediates safety prompts, locking, metadata commit/update, and deferred background completion.
- **Risks:**
- Large stateful workflows with many early exits increase partial-update/error-path complexity.
- Some comments explicitly note missing rollback/cleanup guarantees after main conversion commit.
- External tool invocation and parsing (`exec_cmd`, `thin_dump` transaction check) adds environment sensitivity.
- Shared-VG/lockd behavior is nuanced (lock transfer/free on identity swaps), easy to break.
- **Study notes:**
- Start with `_read_params()` + `_lvconvert_raid_types()` dispatch tree.
- For pool conversions, follow `_lvconvert_to_pool()` carefully; it handles lock semantics and irreversible commit boundaries.
- For snapshot/thin merge finalization, cross-read `lvconvert_poll.c` (`thin_merge_finish`, `swap_lv_identifiers`).

### `sources/base-system/lvm2/tools/lvconvert_poll.c`
- **Purpose:** Poll/finish helpers for long-running `lvconvert` operations (mirror conversion collapse, snapshot/thin merge completion) plus LV identifier swapping utilities.
- **Important symbols/configuration:**
- `lvconvert_mirror_finish()`: collapses temporary mirror sync layer and clears `CONVERTING`.
- `swap_lv_identifiers()`: swaps IDs/names/core attrs/tags, with staged rename via temporary `"pvmove_tmeta"`.
- `thin_merge_finish()` and `lvconvert_merge_finish()`: finalize metadata state after merge completion.
- `poll_merge_progress()` and `poll_thin_merge_progress()`: progress semantics and terminal/error conditions.
- **Dependencies:** `tools.h`, `lvconvert_poll.h`, snapshot/merge helpers, `lv_remove_single`, `lv_update_and_reload`.
- **Integration role:** Called by polldaemon flow configured in `lvconvert.c`; bridges runtime progress to final metadata mutation.
- **Risks:**
- Identifier/name swapping is high-impact; failures mid-sequence could leave unusual naming/state.
- Merge progress relies on snapshot percent and specific sentinel values (`DM_PERCENT_INVALID`, `LVM_PERCENT_MERGE_FAILED`).
- **Study notes:** Validate assumptions around temporary rename token and lock interactions when auditing recovery behavior.

### `sources/base-system/lvm2/tools/lvconvert_poll.h`
- **Purpose:** Public interface for `lvconvert_poll.c` functions used by `lvconvert.c` and polling framework.
- **Important symbols/configuration:** Prototypes for `lvconvert_mirror_finish`, `swap_lv_identifiers`, `thin_merge_finish`, merge finish/progress callbacks.
- **Dependencies:** Includes `lib/lvmpolld/polldaemon.h`; forward-declares core structs.
- **Integration role:** Contract layer enabling conversion code to register polling callbacks and completion handlers.
- **Risks:** Interface drift between header and implementation can break build or callback wiring.
- **Study notes:** Keep signatures aligned with polldaemon expectations (`progress_t`, `daemon_parms`, finish callback shape).

