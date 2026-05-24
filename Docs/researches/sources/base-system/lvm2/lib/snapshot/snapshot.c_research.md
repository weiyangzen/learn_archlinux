# Research: sources/base-system/lvm2/lib/snapshot/snapshot.c

Source group: `group-003829-74c4b8a767c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/lib/snapshot/snapshot.c`

**Purpose**
- Implements the LVM snapshot segment type handler: metadata import/export, device-mapper target selection, runtime capability checks, status-to-percent mapping, optional dmeventd monitoring hooks, and segtype initialization/destruction.

**Important symbols and configuration**
- `SEG_LOG_ERROR(...)`: standardized parse/import error with segment + LV context.
- `_snap_target_name(...)`: chooses `TARGET_NAME_SNAPSHOT_MERGE` when `MERGING` and merging is allowed; otherwise uses `lvseg_name(seg)`.
- `_snap_text_import(...)`: parses text metadata keys:
  - required: `chunk_size`, `origin`, and one of `cow_store` / `merging_store`
  - resolves LV names via `find_lv(...)`
  - calls `init_snapshot_seg(seg, org, cow, chunk_size, merge)`.
- `_snap_text_export(...)`: writes `chunk_size`, `origin`, and either `cow_store` or `merging_store` based on `MERGING`.
- `_snap_target_percent(...)`: parses dm status (`dm_get_status_snapshot`) and computes percent; special states:
  - `DM_PERCENT_INVALID` if invalid
  - `LVM_PERCENT_MERGE_FAILED` if merge failed
  - handles metadata-only usage as `DM_PERCENT_0`.
- `_snap_target_present(...)`: probes kernel DM target availability/version and caches results in static locals; sets `SNAPSHOT_FEATURE_FIXED_LEAK` for sufficiently new snapshot target versions.
- `_snap_modules_needed(...)`: adds `MODULE_NAME_SNAPSHOT`.
- `_snapshot_ops`: segtype vtable wiring all handlers.
- `init_snapshot_segtype` / `init_segtype`: allocates and configures `segment_type` (`SEG_SNAPSHOT | SEG_CANNOT_BE_ZEROED | SEG_ONLY_EXCLUSIVE`, optional `SEG_MONITORED`).

**Compile-time gates**
- `DEVMAPPER_SUPPORT`: enables target presence checks, status parsing, modules list.
- `DMEVENTD`: enables monitor registration/unregistration and DSO path setup.
- `SNAPSHOT_INTERNAL`: controls exported init symbol name (`init_snapshot_segtype` vs shared `init_segtype`).

**Dependencies**
- Metadata and segment APIs: `metadata.h`, `segtype.h`, `init_snapshot_seg`, `find_lv`.
- Config/text APIs: `dm_config_*`, `formatter/outf`.
- Activation and target probing: `activation()`, `target_present*`.
- DM status parsing: `dm_get_status_snapshot`, `dm_percent_t`.
- Monitoring: `target_registered_with_dmeventd`, `target_register_events`.
- Utility infra: memory (`zalloc`), lists (`str_list_add`), logging.

**Integration role**
- This is the snapshot segtype plugin entrypoint used by LVM core during:
  - VG metadata parse/serialize
  - LV activation decision logic (target naming/capability gating)
  - Progress reporting for snapshot usage/merge
  - Optional event-monitoring integration with dmeventd.

**Risks / caveats visible in code**
- Static cache in `_snap_target_present` is process-global and not synchronized; may be stale across dynamic environment changes.
- TODO/FIXME markers indicate known technical debt:
  - merge-target probing “test everything at once”
  - dmeventd registration cache missing
  - event operations may run while suspended and do “banned operations”
  - hardcoded timeout `10` for event registration.
- Import validation enforces mutually exclusive `cow_store`/`merging_store`; malformed metadata fails hard.
- Percent aggregation depends on caller-managed `total_numerator/denominator` semantics; misuse upstream could skew results.

**Study notes**
- Snapshot metadata contract here is explicit and compact; good anchor for understanding on-disk text format.
- Version gate for leak fix is embedded in code; check corresponding kernel DM snapshot target release mapping when auditing behavior across kernels.
- For merge behavior, track interactions among `MERGING` flag, `laopts->no_merging`, and target availability (`snapshot-merge` present).

