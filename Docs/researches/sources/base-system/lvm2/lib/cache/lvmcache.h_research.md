# Research: sources/base-system/lvm2/lib/cache/lvmcache.h

Source group: `group-003798-a157430705ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/cache/lvmcache.c`

**Purpose**
- Implements LVM’s in-memory cache that maps PV devices (`PVID`) to per-device scan state (`lvmcache_info`) and groups them into per-VG state (`lvmcache_vginfo`).
- Bridges unlocked `label_scan` results to locked `vg_read` processing, then reconciles/repairs cache associations using full VG metadata.
- Handles duplicate PV visibility (multipath, md components, cloned devices) and chooses a single preferred device per PVID.

**Important symbols / configuration**
- Core structs:
- `struct lvmcache_info`: per-device label/metadata/data-area state, seqno mismatch flags, bad MDA tracking, device pointer.
- `struct lvmcache_vginfo`: per-VG membership lists, seqno/checksum summary, duplicate-vgname flags, status/system_id/lock_type.
- Global indexes/lists:
- `_pvid_hash`, `_vgid_hash`, `_vgname_hash`, `_vginfos`
- `_initial_duplicates`, `_unused_duplicates`
- Key control flags: `_found_duplicate_vgnames`, `_vgs_locked`, `_outdated_warning`.
- Major entry points:
- Lifecycle: `lvmcache_init`, `lvmcache_destroy`
- Scan pipeline: `lvmcache_label_scan`, `lvmcache_label_rescan_vg[_rw]`, `lvmcache_label_reopen_vg_rw`
- Update/reconcile: `lvmcache_update_vgname_and_id`, `lvmcache_update_vg_from_read`
- Duplicate handling: `_choose_duplicates`, `_all_multipath_components`, `_all_md_components`, `_warn_unused_duplicates`
- Outdated metadata APIs: `lvmcache_has_old_metadata`, `lvmcache_get_outdated_*`, `lvmcache_del_outdated_devs`
- Config-sensitive behavior:
- Multipath resolution gated by `devices_multipath_component_detection`.
- MD component strategy depends on `cmd->md_component_detection`, `cmd->use_full_md_check`, and `cmd->md_component_checks` (`none/start/auto/full` semantics).

**Dependencies**
- Device scanning and identities: `dev-cache`, `device_id`, `filter`, `label_scan*`, `dev_is_md_component`, `dev_has_mpath_uuid`.
- Metadata/model objects: `metadata.h`, `format-text.h`, MDA/DA/BA helpers (`add_mda`, `del_mdas`, etc.).
- Core infra: `dm_hash`, `dm_list`, mem alloc (`zalloc`, pool alloc), logging, locking/toolcontext.

**Integration role**
- Central cache layer consumed by VG/PV read-write flows:
- `label_scan` populates initial cache quickly.
- `vg_read` uses `lvmcache_fid_add_mdas_vg` to import MDAs and then calls `lvmcache_update_vg_from_read` to correct scan-time inaccuracies (especially no-MDA PV placement and stale PV claims).
- Supports user-visible diagnostics (`dev_filtered_reason`, duplicate warnings, outdated metadata warnings).
- Supports policy decisions for foreign/local VG accessibility via `system_id` and duplicate VG-name handling.

**Risks / edge cases**
- Known correctness caveats are explicitly documented:
- Scan-time VG view is incomplete/possibly wrong until post-`vg_read` reconciliation.
- No-MDA PVs are temporarily misclassified as orphans during scan (TODO notes this as harmful).
- Duplicate resolution is heuristic and ordering-sensitive when tie-breakers are equal (“seen first” fallback).
- Duplicate VG names disable normal name-hash lookup path; code falls back to list scans.
- Some paths marked “shouldn’t happen”/`INTERNAL_ERROR` indicate fragile assumptions around hash/list consistency.
- Potential performance cost from extra md end-of-device checks; code tries to limit by triggers.

**Study notes**
- Best reading path:
1. `lvmcache_label_scan` (end-to-end flow)
2. `_choose_duplicates` + helper detectors
3. `lvmcache_update_vgname_and_id` (seqno/checksum handling)
4. `lvmcache_update_vg_from_read` (scan-to-metadata reconciliation)
- Track object lifetimes carefully: `lvmcache_del` may cascade VG removal when last `info` detaches.
- Important invariant: one preferred device per PVID in cache; non-preferred duplicates move to `_unused_duplicates` unless treated like filtered components.

---

## FILE: `sources/base-system/lvm2/lib/cache/lvmcache.h`

**Purpose**
- Public interface for the lvmcache subsystem: initialization/destruction, scan orchestration, cache mutation, queries, duplicate handling, and metadata reconciliation hooks.

**Important symbols / configuration**
- Macros:
- `ORPHAN_PREFIX`, `ORPHAN_VG_NAME(fmt)` for orphan VG naming.
- Data contract:
- `struct lvmcache_vgsummary`: lightweight VG summary from label scan (name/id/status/system_id/lock_type/seqno/checksum/mda_size/mda_num + mismatch flags + `pvsummaries` list).
- API groups:
- Scan/rescan: `lvmcache_label_scan`, `lvmcache_label_rescan_vg[_rw]`, reopen RW.
- Object mutation: `lvmcache_add`, `lvmcache_del`, `lvmcache_update_vgname_and_id`, `lvmcache_update_vg_from_read`.
- Lookup/query: VG/PV mappings (`from_vgid`, `from_vgname`, `from_pvid`), name/id transforms, count helpers.
- Metadata areas and disk areas: `lvmcache_fid_add_mdas*`, add/del/update MDA/DA/BA, iterators.
- Duplicate/outdated handling: duplicate presence APIs, outdated dev/MDA APIs, bad-MDA APIs.
- Diagnostics: `dev_filtered_reason`, `devname_error_reason`.

**Dependencies**
- Pulls in device/type/id/label/locking headers; forward-declares command, VG, PV, format, metadata structures to keep compile coupling manageable.

**Integration role**
- Defines the contract used by scan, metadata, and command layers to exchange device/VG association state.
- Exposes enough hooks for both read path (building `fid` metadata areas) and repair/validation path (old metadata and outdated device checks).

**Risks / study notes**
- Header exposes many low-level operations; callers must preserve cache invariants (especially around PVID/VGID consistency and lifecycle ordering).
- `valid_only` appears in lookup signatures but current implementation in `.c` largely ignores it; worth verifying intended future semantics.
- Good map for subsystem boundaries: group functions by call phase (scan, reconcile, consume, cleanup) before deep debugging.

