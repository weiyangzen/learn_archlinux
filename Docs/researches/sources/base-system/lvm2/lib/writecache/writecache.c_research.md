# Research: sources/base-system/lvm2/lib/writecache/writecache.c

Source group: `group-003834-dfe4b59b6e5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/lvm2/lib/writecache/writecache.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/writecache/writecache.c)

**Purpose**
- Implements the LVM `writecache` segment type lifecycle: metadata import/export, kernel target capability checks, dm target line construction, and segtype registration.
- Bridges LVM metadata (`lv_segment`) with device-mapper `dm-writecache` runtime target parameters.

**Important Symbols / Configuration**
- `_writecache_text_import(...)`: parses segment config keys (`origin`, `writecache`, `writecache_block_size`, plus optional tunables) and binds referenced LVs.
- `_writecache_text_export(...)`: serializes active writecache config back to text metadata.
- `_target_present(...)`: probes `dm-writecache` target version and caches feature support (`cleaner`, `max_age` when minor >= 3).
- `writecache_cleaner_supported(...)`: public feature query helper.
- `_writecache_add_target_line(...)` (`DEVMAPPER_SUPPORT`): emits dm table line via `dm_tree_node_add_writecache_target`.
- `init_writecache_segtypes(...)`: allocates and registers segtype (`SEG_TYPE_NAME_WRITECACHE`, `SEG_WRITECACHE`).
- Compile-time gates: major behavior split under `#ifdef DEVMAPPER_SUPPORT`.
- Runtime feature flags: `_writecache_cleaner_supported`, `_writecache_max_age_supported`.

**Dependencies**
- LVM metadata/config stack: `find_lv`, `set_lv_segment_area_lv`, `add_seg_to_segs_using_this_lv`, `dm_config_*`.
- Activation/device-mapper: `activation()`, `target_present_version`, `build_dm_uuid`, `dm_tree_node_add_writecache_target`.
- Segment registry/framework: `segtype_handler`, `lvm_register_segtype`.
- Memory/list utilities: `zalloc`, `dm_pool_strdup`, `str_list_add`.

**Integration Role**
- Acts as the writecache plugin implementation for LVM segtype ops table (`_writecache_ops`).
- Ensures metadata-defined cache policy is translated into kernel target arguments at activation time.
- Enforces minimal compatibility by rejecting unsupported target versions and dropping unsupported settings with warnings.

**Risks / Edge Cases**
- `_writecache_add_target_line` mutates `seg->writecache_settings` when kernel lacks `cleaner`/`max_age`; this is activation-time state mutation that may surprise callers expecting immutable parsed config.
- Import path mostly checks presence/type, but does not validate value ranges/constraints (e.g., watermark relationships, conflicting `fua`/`nofua` intent).
- `writecache_setting_key/val` supports only one custom key/value pair; repeated entries would overwrite prior values semantically.
- Static probe cache in `_target_present` is process-global and not explicitly synchronized (likely acceptable in typical single-threaded command paths).

**Study Notes**
- Track the full `struct writecache_settings` definition to understand all `*_set` semantics and defaults.
- Compare with dm-writecache kernel target docs for valid parameter ranges and interactions.
- Review call sites that persist metadata after activation to see whether runtime clearing of unsupported settings can propagate unintentionally.

