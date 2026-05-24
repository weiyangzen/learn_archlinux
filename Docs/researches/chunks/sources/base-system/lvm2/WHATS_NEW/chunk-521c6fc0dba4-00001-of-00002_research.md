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
