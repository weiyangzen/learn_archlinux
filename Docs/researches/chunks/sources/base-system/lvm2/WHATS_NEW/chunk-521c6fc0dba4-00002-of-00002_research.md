## Chunk Notes: `sources/base-system/lvm2/WHATS_NEW` (bytes 262144-320899)

### Purpose
This chunk is historical release-note content for LVM2 (roughly 2008 back to 2002), documenting behavior changes, bug fixes, CLI/manpage updates, clustering work, and metadata/locking evolution. It is an operational history reference, not executable code.

### Important symbols / configuration surfaced
- Core commands/features repeatedly touched: `lvcreate`, `lvresize/lvextend`, `lvconvert`, `vgsplit`, `vgmerge`, `vgremove`, `pvcreate/pvremove/pvresize`, `pvmove`, `vgcfgbackup/vgcfgrestore`, `clvmd`.
- Key flags/options introduced or adjusted: `--clustered`, `--ignorelockingfailure`, `--monitor`, `--ignoremonitoring`, `--corelog`, `--mirrorlog`, `--nosync`, `--partial`, `--config`, `--test`, `-M/--metadatatype`.
- Config keys and concepts called out: device cache settings (`devices/cache_dir`, `devices/cache_file_prefix`), locking fallback knobs, `devices/preferred_names`, `devices/md_component_detection`, reporting fields, readahead settings, and metadata backup/archive locations (`/etc/lvm/backup`, `/etc/lvm/archive`).
- Internal/API-level names visible in notes: `VG_GLOBAL`, `VG_ORPHANS`, `is_orphan_vg()`, `vg_lock_and_read()`, `add_pv_to_vg()`, segment/mirror helpers, and many lock/cache validation additions.

### Dependencies and ecosystem links
- Strong coupling with `device-mapper`/`libdevmapper` (many functions moved there, target/version checks, activation paths).
- Cluster stack integration (`clvmd` with CMAN/GULM/OpenAIS) and distributed locking behavior.
- Monitoring/event path via `dmeventd` (mirror/snapshot monitoring toggles and interface changes).
- System-level dependencies/contexts: kernel target support, sysfs layout handling, udev `/dev` behavior, SELinux, pthread/static-linking nuances, init scripts.

### Integration role in the source tree
- Acts as a compatibility and migration map for maintainers packaging or operating LVM2.
- Explains why legacy scripts/configs may fail after upgrades (changed defaults, renamed options, locking/cache semantics, cluster behavior).
- Provides provenance for manpage/tool behavior differences across versions in `sources/base-system/lvm2`.

### Risks / gotchas highlighted by this history
- Clustered vs local locking misconfiguration can cause hangs, stale locks, or unsafe operations.
- Metadata/cache invalidation issues were frequent; stale cache assumptions are risky in automation.
- Mirror/snapshot operations had many historical correctness fixes (allocation, resync, log handling, activation/deactivation dependencies).
- CLI/manpage drift across versions means old runbooks may use obsolete flags or semantics.
- Early LVM2 metadata transition period explicitly warned about incomplete recovery/testing; old recovery docs must be version-checked.

### Study notes
- Major theme progression:
1. Early era: LVM1→LVM2 metadata transition, backup/archive and recovery model establishment.
2. Mid era: heavy mirror/snapshot/segment architecture work and `lvconvert` maturation.
3. Later in chunk: cluster robustness (`clvmd`) and cache/locking correctness hardening.
4. Continuous thread: reporting/manpage polish plus defensive validation/error-path fixes.
- For practical research, correlate any behavior question with the exact target LVM2 version before drawing conclusions from these notes.
