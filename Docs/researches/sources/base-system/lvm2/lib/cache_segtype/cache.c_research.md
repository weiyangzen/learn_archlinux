# Research: sources/base-system/lvm2/lib/cache_segtype/cache.c

Source group: `group-003799-0797e616f59a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/cache_segtype/cache.c`

**Purpose**
- Implements LVM cache segment-type support for both `cache_pool` and `cache` LVs.
- Handles metadata text import/export, human-readable display, kernel target capability checks, and device-mapper target line construction.
- Registers two segtypes at init: `SEG_TYPE_NAME_CACHE_POOL` and `SEG_TYPE_NAME_CACHE`.

**Important symbols and configuration**
- Defaults for older metadata compatibility:
  - `CACHE_POLICY_WHEN_MISSING = "mq"`
  - `CACHE_MODE_WHEN_MISSING = CACHE_MODE_WRITETHROUGH`
  - `_fix_missing_defaults()` backfills missing `policy_name`, `cache_metadata_format`, and `cache_mode`.
- Shared settings parser/exporter:
  - `_settings_text_import()` reads `chunk_size`, `cache_mode`, `policy`, and `policy_settings`.
  - `_settings_text_export()` writes them back with validation of `policy_settings` root key.
- Cache-pool metadata import/export:
  - `_cache_pool_text_import()` requires `data` and `metadata` LV names, optional `metadata_format`.
  - `_cache_pool_text_export()` writes `data`, `metadata`, and selected metadata format.
- Cache LV import/export:
  - `_cache_text_import()` requires `cache_pool` and `origin`, optional `cleaner`, metadata format/ranges/IDs for cachevol mode.
  - `_cache_text_export()` writes core fields and cachevol-only range/ID fields.
- Device-mapper feature gating:
  - `_target_present()` probes kernel cache target version and optional modules (`cache-smq`, `cache-mq`), tracks feature bits, applies `global/cache_disabled_features`.
- Activation path:
  - `_cache_add_target_line()` composes either classic cache target (`dm_tree_node_add_cache_target`) or cachevol target (`dm_tree_node_add_cachevol_target`) with mode/metadata/policy validation.

**Dependencies**
- LVM metadata/core: `segtype.h`, `metadata.h`, `lv_alloc.h`, `activate.h`, `toolcontext.h`.
- Config/text IO: `config.h`, `defaults.h`, `text_export.h`, `dm_config_*` APIs.
- Device-mapper activation APIs under `#ifdef DEVMAPPER_SUPPORT` (`target_present_version`, `module_present`, `dm_tree_node_add_*`).
- Memory and string/list helpers: `zalloc`, dm pool alloc/dup, `str_list_add`, ID read/write helpers.

**Integration role**
- Sits at the boundary between on-disk VG/LV text metadata and runtime DM target programming.
- Encodes backward-compatibility behavior for old metadata while enforcing constraints required by kernel target and policy semantics.
- Provides segtype handler vtables (`_cache_pool_ops`, `_cache_ops`) consumed by LVM’s segtype library registration flow.

**Risks / edge cases**
- Global static state (`_feature_mask`, `_cache_checked`, `_attrs`) is process-global; behavior depends on initialization order and may limit dynamic re-evaluation timing.
- Backward-compat defaults can mask missing explicit settings in old metadata, potentially hiding configuration drift.
- Policy settings are sanitized late (activation time) for known policies; unsupported keys are dropped with warnings, which may surprise operators.
- Cachevol range/ID validation is strict; malformed ranges or unsupported metadata format fail activation/import.
- Some behavior depends on load order (comments note unknown load order); code compensates but complexity increases regression risk.

**Study notes**
- Trace end-to-end flow: text import (`_cache_*_text_import`) -> defaults fixup -> attach LV relationships -> target construction (`_cache_add_target_line`).
- Compare semantics between classic cache pool (separate metadata/data LVs) and cachevol (single LV with metadata/data regions).
- Review feature-bit mapping in `_target_present()` against current kernel target versions/modules to understand policy/format availability behavior.
- Pay attention to how `cleaner_policy` overrides mode/policy selection at activation time.

