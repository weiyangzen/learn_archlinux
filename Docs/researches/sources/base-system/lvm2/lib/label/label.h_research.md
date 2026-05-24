# Research: sources/base-system/lvm2/lib/label/label.h

Source group: `group-003813-e1ec0a2bce27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/lib/label/hints.c`
- **Purpose:** Implements LVM hint-file lifecycle (`/run/lvm/hints`, `nohints`, `newhints`) to reduce full-device scans by reusing prior PV discovery, with safeguards to fall back to full scans when hints are stale or unsafe.
- **Important symbols/config:**
  - `HINTS_VERSION_MAJOR/MINOR` and on-disk keys (`hints_version`, `filter`, `global_filter`, `scan_lvs`, `devices_file`, `devs_hash`).
  - State flags: `NEWHINTS_*` values drive whether caller should recreate hints.
  - Locking: `_lock_hints`/`_unlock_hints` via `flock` (shared for read, exclusive for clear/rebuild).
  - Core APIs: `get_hints`, `validate_hints`, `write_hint_file`, `clear_hint_file`, `pvscan_recreate_hints_begin`, `invalidate_hints`.
- **Dependencies:**
  - Device iteration and filtering (`dev_iter_*`, `cmd->filter`, `dev_get_size`, LV/type checks).
  - Cache/metadata checks (`lvmcache_*` duplicate PV/VG detection and VG/PVID validation).
  - Config tree (`find_config_tree_*`) for filter/devices-file compatibility.
  - CRC (`calc_crc`) for device-set hash.
- **Integration role:** Called from label scan flow to preselect scan targets, then post-validate against actual scan results; coordinates with global-state-changing commands by forcing hint invalidation/recreation.
- **Risks/edge cases:**
  - Stale locks or crash timing around `nohints/newhints` files can temporarily disable hint optimization.
  - Hash-based device-set consistency depends on stable iteration ordering.
  - Partial unreadable devices (`DEV_SCAN_NOT_READ`) force conservative invalidation.
  - Hint correctness tied to filter/devices-file/scan_lvs parity; mismatch causes full-scan fallback.
- **Study notes:**
  - Read `get_hints` + `validate_hints` + `write_hint_file` as a state machine.
  - Track when exclusive lock is intentionally retained for caller (new-hints creation paths).
  - Note conservative design preference: extra full scans are acceptable; missed PVs are not.

### FILE: `sources/base-system/lvm2/lib/label/hints.h`
- **Purpose:** Public interface and data model for hint handling used by label scanning and command paths.
- **Important symbols/config:**
  - `struct hint`: device identity (`devt`, `name`), PV identity (`pvid`), optional `vgname`, and `chosen` marker.
  - API surface for lifecycle operations: acquire/apply/validate/write/clear/invalidate hints.
- **Dependencies:** `cmd_context`, `dm_list`, path/name/ID limits (`PATH_MAX`, `NAME_LEN`, `ID_LEN`).
- **Integration role:** Contract between scan engine (`label.c`) and hint subsystem (`hints.c`), including pvscan-specific recreate entrypoint.
- **Risks/edge cases:**
  - `chosen` bit semantics are critical for validation logic; misuse can produce false invalidation.
  - Fixed-size buffers imply strict truncation/copy discipline in parser/writer.
- **Study notes:** Keep this header aligned with hint-file format evolution and caller expectations in `label_scan`.

### FILE: `sources/base-system/lvm2/lib/label/label.c`
- **Purpose:** Core label scanning and device I/O orchestration: discovers PV labels/metadata, populates `lvmcache`, manages bcache-backed device reads/writes, and integrates hint-based scan reduction.
- **Important symbols/config:**
  - Label constants and parsing helpers (`LABEL_SIZE`, `LABEL_SCAN_SECTORS`, `_find_lvm_header`, `_process_block`).
  - Scan engine: `_scan_list` (prefetch/read/process loop), `label_scan` (top-level orchestration).
  - Bcache sizing/setup: `label_scan_setup_bcache`, `MIN_BCACHE_BLOCKS/MAX_BCACHE_BLOCKS`, `io_memory_size`, optional async I/O.
  - Device-open modes via flags: `DEV_BCACHE_EXCL`, `DEV_BCACHE_WRITE`, `DEV_IN_BCACHE`.
  - Hint integration points: `get_hints`, `validate_hints`, `write_hint_file`.
- **Dependencies:**
  - LVM cache/metadata stack (`lvmcache_*`, metadata readers via labeller ops).
  - Device cache/filters (`setup_devices`, `dev_cache_*`, `cmd->filter`).
  - Device-ID features (`device_ids_*`, devices file matching/validation).
  - Online activation helpers (`get_pvs_online/get_pvs_lookup`) in `label_scan_vg_online`.
- **Integration role:** Central bridge from raw block devices to higher-level VG operations; provides prepared cache state for `vg_read`/metadata operations and handles scan-time optimizations/fallbacks.
- **Risks/edge cases:**
  - Filter timing complexity (nodata filter pre-pass + full filter post-read) can create subtle state issues if not wiped/reset correctly.
  - Open-file pressure mitigated by `prepare_open_file_limit`, but permission failures can still limit scalability.
  - Metadata larger than bcache capacity can cause downstream read/write failures; warnings are best-effort.
  - Reopen/invalidate paths are delicate; stale fd/di state or alias churn can cause scan instability.
  - `label_scan_vg_online` relies on `/run/lvm` online files that may be incomplete/stale; includes fallback/reset logic.
- **Study notes:**
  - Follow execution in order: `label_scan` -> hint decision -> `_scan_list` -> cache validation -> optional second scan.
  - Separate concerns mentally: discovery/filtering, on-disk parsing, cache lifecycle, hint optimization.
  - Pay attention to when bcache blocks are intentionally kept vs invalidated (impacts later VG reads).

### FILE: `sources/base-system/lvm2/lib/label/label.h`
- **Purpose:** Public API/types for label format handling, scan operations, and bcache-backed device I/O wrappers.
- **Important symbols/config:**
  - On-disk `struct label_header` and in-core `struct label`.
  - `struct label_ops`/`struct labeller` plugin interface (`can_handle`, `read`, `write`, lifecycle hooks).
  - Exported scan APIs (`label_scan*`, invalidate/drop/destroy helpers, online scan path).
  - Exported I/O wrappers (`dev_read_bytes`, `dev_write_bytes`, etc.) used across label/metadata code.
- **Dependencies:** Core device/id/bcache headers and forward-declared command/filter/LV types.
- **Integration role:** Defines extension boundary for format-specific labellers and stable entrypoints consumed by other LVM subsystems.
- **Risks/edge cases:**
  - `LABEL_SIZE` and packed header layout are protocol-critical; changes are high risk.
  - API exposes many scan variants; callers must pick correct mode (cached/rw/excl) to avoid stale reads or write failures.
- **Study notes:** Treat this file as the contract map; pair each exported function with corresponding behavior in `label.c` during review.

