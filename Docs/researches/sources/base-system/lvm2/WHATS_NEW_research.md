# Research: sources/base-system/lvm2/WHATS_NEW

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/lvm2/WHATS_NEW`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/lvm2/WHATS_NEW/chunk-521c6fc0dba4-00001-of-00002_research.md` |
| 2 | 262144-320899 | `Docs/researches/chunks/sources/base-system/lvm2/WHATS_NEW/chunk-521c6fc0dba4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-521c6fc0dba4-00001-of-00002`

## `sources/base-system/lvm2/WHATS_NEW` (chunk 1/2)

**Purpose**
- Historical release log for LVM2, spanning roughly `2.02.37` through `2.03.42` in this chunk.
- Captures behavior changes, bug fixes, new CLI/config surface, and build/runtime dependency shifts.
- Primary use: version-to-feature/regression mapping during incident analysis and upgrade planning.

**Important symbols / configuration surface seen repeatedly**
- Commands/options: `lvconvert`, `lvchange`, `lvcreate`, `lvresize`, `pvmove`, `vgchange`, `pvscan`, `lvmdevices`, `lvmconfig`, `--repair`, `--syncaction`, `--poll`, `--monitor`, `--interval`, `--splitmirrors`, `--mergesnapshot`, `--setautoactivation`, `--discards`, `--cachepolicy`, `--cachesettings`.
- Config namespaces: `activation/*`, `devices/*`, `allocation/*`, `global/*`, `metadata/*`, `log/*`, `report/*`.
- Frequently changed internals/features: RAID, thin/thin-pool, cache/cachevol, writecache, VDO/vdopool, snapshot/origin handling, lvmlockd locking behavior.
- Reporting/API growth: many new report fields, JSON/report format options, and liblvm/lvm2app improvements.

**Dependencies and ecosystem touchpoints**
- Kernel/device-mapper target capabilities heavily gate behavior (raid/thin/cache/vdo features and validation).
- Cluster/locking stack: `lvmlockd`, `sanlock`, `dlm`, `clvmd` (older history), with many lock correctness fixes.
- Userspace integration: `udev`, `systemd` units/generator flow, `dmeventd` plugins, `lvmpolld`.
- Build/runtime deps noted across entries: `libdm`, `libaio`, `libblkid`, `zlib` (crc), optional dbus/systemd/readline/editline.

**Integration role in the source tree**
- `WHATS_NEW` is a release-level contract/history artifact, not executable logic.
- Useful index for locating when a capability changed, then jumping into corresponding code paths/tests/manpages.
- Helps correlate distro package version with expected semantics (especially around locking, activation, and conversion workflows).

**Risks / caveats**
- Not normative spec: entries are concise and sometimes ambiguous; must verify exact code/manpage behavior.
- High churn areas (locking, metadata cache, RAID/thin conversions) imply regression risk across version jumps.
- Security/stability relevance: many fixes for leaks, overflow/underflow, NULL deref, race/deadlock, and error-path cleanup.
- This is only chunk `1/2`; the text is truncated at the end, so conclusions are partial.

**Study notes**
- Prioritize deep reading in these themes:  
  1. Locking correctness (`lvmlockd`/cluster paths, lock ordering, shared vs exclusive activation).  
  2. Thin/cache/RAID conversion and repair flows (`lvconvert`, `lvchange --syncaction repair`).  
  3. Metadata/cache consistency paths (`lvmcache`, precommit/commit, pv/vg scan behavior).  
  4. Udev/systemd synchronization points and polling daemons (`dmeventd`, `lvmpolld`).  
- For root-cause work, build a version timeline from this file first, then confirm in code/tests for the exact tagged release.

### Chunk 2: `chunk-521c6fc0dba4-00002-of-00002`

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
