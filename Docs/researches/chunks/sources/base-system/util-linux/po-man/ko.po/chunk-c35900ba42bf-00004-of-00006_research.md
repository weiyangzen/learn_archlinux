## `sources/base-system/util-linux/po-man/ko.po` (chunk `c35900ba42bf-00004-of-00006`)

### Purpose
This chunk is part of the Korean man-page translation catalog for util-linux (`po-man/ko.po`).  
It maps English man-page source strings (`msgid`) to Korean translations (`msgstr`) for many `sys-utils` tools (e.g., `eject`, `fallocate`, `flock`, `fsfreeze`, `fstab`, `fstrim`, `hwclock`, `ipcmk/ipcrm/ipcs/lsipc`, `irqtop/lsirq`, `ldattach`, `losetup`, `lscpu`, `lsmem`, `lsns`, `mount`).

### Important symbols / configuration patterns
- PO mechanics present throughout:
  - `msgid` / `msgstr`
  - flags like `#, fuzzy` and `#, no-wrap`
  - source references like `#: ../sys-utils/<tool>.adoc:<line>`
- High-value option surfaces updated in this chunk:
  - `fallocate`: `--report-holes`, `--write-zeroes`, mutually-exclusive mode set.
  - `flock`: `--nonblocking`, `--fcntl`, range locking (`--start`, `--length`).
  - `fstrim`: `--fstab`, `--all`, `--listed-in`, `--quiet-unsupported`.
  - `losetup`: lifecycle split between `--detach` vs `--remove`; `--loop-ref`, `--sector-size`, `--direct-io`.
  - `mount`: newer semantics/options like `--beneath`, `--exclusive`, `--onlyonce`, `--options-mode`, `ro=`/`rw=` modifiers, recursive/VFS-vs-FS semantics.
- Repeated size grammar is standardized across tools (KiB/MiB and KB/MB suffix handling).

### Dependencies
- Upstream text source dependencies are explicit: `../sys-utils/*.adoc` manpage sources.
- Runtime behavior dependencies described by those strings include kernel/ioctl/filesystem support (e.g., `FITRIM`, `flock(2)` vs `fcntl(2)`, loop/mount APIs), but this file itself is translation data only.

### Integration role
- Acts as localization layer in util-linux docs/man build pipeline.
- This chunk is a cross-cutting doc surface for core system-admin tools; translation quality here directly affects Korean operator guidance for storage, mounts, IPC, clocks, and interrupts.

### Risks observed in this chunk
- Many `msgstr ""` entries remain untranslated.
- Multiple `#, fuzzy` entries indicate potentially stale translations after upstream option/wording changes.
- Safety-sensitive docs are included (`mount`, `losetup`, `fstrim`, `hwclock`); outdated translation can cause operational mistakes.
- Command synopsis/options appear to have evolved (new flags added), so mismatch risk is high if fuzzy/empty strings are shipped.

### Study notes
- Prioritize reviewing fuzzy/empty entries for:
  - `mount.8.adoc` (large, complex semantics),
  - `losetup.8.adoc`,
  - `hwclock.8.adoc`,
  - `fallocate.1.adoc` / `fstrim.8.adoc`.
- Validate translation consistency for:
  - option names (must stay exact),
  - units/suffixes,
  - mutually exclusive option groups,
  - warnings/caveats around kernel/filesystem support.
- Because this is chunk `4/6`, final quality assessment should be deferred until all chunks are reviewed for consistency (terminology, style, and option naming).
