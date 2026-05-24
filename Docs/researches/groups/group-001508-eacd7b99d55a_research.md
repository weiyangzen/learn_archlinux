## `sources/base-system/e2fsprogs/doc/RelNotes/v1.42.txt`
- **Purpose:** Consolidated release history for 1.42 → 1.42.13, mostly stabilization and safety hardening for ext2/3/4 tooling.
- **Key symbols/config:** `mke2fs`, `e2fsck`, `resize2fs`, `tune2fs`, `debugfs`, `e2image`, features like `bigalloc`, `meta_bg`, `sparse_super2`, `MMP`, `quota`, `lazy_itable_init`.
- **Dependencies/compat:** Heavy portability and build notes (Android, FreeBSD, Hurd, MacOS, cross-compiling, 32/64-bit, big-endian).
- **Integration role:** Baseline for understanding legacy behavior and regression ancestry of core fs tools and `libext2fs`.
- **Risks/study notes:** Many historical corruption/crash fixes and CVEs; useful for tracing why conservative checks and feature gating exist in current code.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.0.txt`
- **Purpose:** Major feature release adding modern ext4 capabilities and larger safety/perf upgrades.
- **Key symbols/config:** New support: metadata checksums, checksum seed, inline data, encryption, project quota, FUSE server; new undo format; `mke2fs -d`, `-O` handling improvements.
- **Dependencies/compat:** Kernel feature coupling for new on-disk flags; HURD feature exclusions; Android build support.
- **Integration role:** Transition point where defaults move to `metadata_csum` + `64bit`; strong impact on mkfs/fsck interoperability.
- **Risks/study notes:** Many “paranoid” e2fsck repairs indicate corrupted-metadata attack surface was actively being reduced.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.1.txt`
- **Purpose:** Follow-up bugfix/portability release for 1.43.
- **Key symbols/config:** `--enable-hardening`, `--disable-tdb`; project quota update correctness; timestamp and checksum fixes.
- **Dependencies/compat:** Significant FreeBSD fixes; Android makefile updates.
- **Integration role:** Stabilizes security posture and build-time hardening knobs for distro packaging.
- **Risks/study notes:** Direct I/O fallback bug was correctness-critical (read/modify/write path).

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.2.txt`
- **Purpose:** Reliability fixes across resize/mkfs/fsck/debug tooling.
- **Key symbols/config:** `resize2fs` xattr resize crash fix, larger default journal for >128GB, `debugfs` inode-copy command.
- **Dependencies/compat:** sparc64 alignment fix; big-endian `e2undo`; fuse2fs portability.
- **Integration role:** Reduces architecture-specific replay failures and improves operational defaults.
- **Risks/study notes:** Power-failure during journal replay scenario called out as corruption risk.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.3.txt`
- **Purpose:** Small hotfix release.
- **Key symbols/config:** 32-bit timestamp handling, extra `isize` repairs, journal recovery unaligned-pointer fix.
- **Dependencies/compat:** Reproducible-build focused packaging/build-script changes.
- **Integration role:** Important for cross-arch correctness of fsck journal paths.
- **Risks/study notes:** Short release but touches low-level journal recovery, so high impact.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.4.txt`
- **Purpose:** Bugfix release centered on xattr/ACL behavior and mkfs/tune/direct-I/O correctness.
- **Key symbols/config:** `system.data` xattr invariants, `mke2fs -d`, `fuse2fs` ACL handling, `uninit_bg` default in `mke2fs.conf`.
- **Dependencies/compat:** FreeBSD 11, Mac build, old libmagic/RHEL compatibility.
- **Integration role:** Aligns userspace invariants with kernel expectations (esp. inline/xattr handling).
- **Risks/study notes:** Mis-handled xattrs/ACLs can produce subtle metadata drift.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.5.txt`
- **Purpose:** Security/reliability release with broad fuzz-driven hardening.
- **Key symbols/config:** fixes in `e2fsck`, `debugfs`, `dumpe2fs`, `tune2fs`, `resize2fs`; quota/project quota correctness; `debugfs logdump -S`.
- **Dependencies/compat:** Big-endian backup superblock write fix; glibc/Cygwin portability.
- **Integration role:** Tightens fsck exit semantics (distinguish optimization vs corruption fix).
- **Risks/study notes:** Multiple malformed-fs crash/hang fixes indicate active fuzzing threat model.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.6.txt`
- **Purpose:** Targeted correctness/perf release.
- **Key symbols/config:** project quota messaging fixes, inode-size gating (`<256` with project feature), optional fsck hardlink-memory mode.
- **Dependencies/compat:** 32-bit, FreeBSD device model, LFS/e2image fixes.
- **Integration role:** Improves UX around quota/project feature constraints and large sparse-file performance.
- **Risks/study notes:** Optional memory-heavy optimization explicitly marked as unsafe-to-auto-enable.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.7.txt`
- **Purpose:** Crash-resilience and offline-resize corner-case fixes.
- **Key symbols/config:** journal replay error-handling in `debugfs/fuse2fs/tune2fs`; fsck/debugfs overflow protections.
- **Dependencies/compat:** Mostly packaging/tests cleanup.
- **Integration role:** Reduces fatal failure modes after journal replay/reopen sequences.
- **Risks/study notes:** Small release but includes corruption-prevention in resize path.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.8.txt`
- **Purpose:** Byte-order and bitmap integrity fixes.
- **Key symbols/config:** bitmap checksum write fix, superblock field byte-swap corrections, `resize2fs` 64-bit sanity check.
- **Dependencies/compat:** glibc 2.27 symbol collision handling.
- **Integration role:** Important for endian correctness and robust read-only (`-n`) handling of bad superblocks.
- **Risks/study notes:** Includes use-after-free/fpe fixes in fsck paths on malicious metadata.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.43.9.txt`
- **Purpose:** Minor cleanup release.
- **Key symbols/config:** remove unsupported huge-file attr exposure in `libe2p/chattr/lsattr`; compression-flag docs cleanup.
- **Dependencies/compat:** big-endian build fix.
- **Integration role:** Aligns user-visible attribute set with kernel reality.
- **Risks/study notes:** Mostly low risk; good signal for API/CLI surface curation.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.44.0.txt`
- **Purpose:** Feature release introducing `large_dir` and `ea_inode`.
- **Key symbols/config:** `INCOMPAT_LARGEDIR`, `INCOMPAT_EA_INODE`; metadata checksum default; tune2fs journal-replay policy improvements.
- **Dependencies/compat:** `GETFSMAP` use in `e2freefrag`; readline v7 compatibility.
- **Integration role:** Expands scalability of directory/xattr storage and updates consistency checks.
- **Risks/study notes:** `ea_inode` and larger directory semantics are major on-disk behavior shifts needing careful test coverage.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.44.1.txt`
- **Purpose:** Regression fix release for 1.44.0.
- **Key symbols/config:** big-endian HTree fix, e2image bigalloc/meta_bg handling, orphan/deleted inode handling on bigalloc.
- **Dependencies/compat:** Hurd, cross-build, macOS portability.
- **Integration role:** Critical compatibility patch for newly introduced 1.44 behavior.
- **Risks/study notes:** High value for big-endian and bigalloc deployments.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.44.2.txt`
- **Purpose:** Stability fixes with security-oriented xattr validation.
- **Key symbols/config:** recursion guards for xattr-value inodes, quota adjustment on orphan cleanup, `broken_system_clock` warning behavior.
- **Dependencies/compat:** cross-compiling (`@AR@`), `/dev/stdin` test portability.
- **Integration role:** Prevents crafted-fs crash loops in fsck/debugfs.
- **Risks/study notes:** xattr recursion sanity checks are important anti-fuzz defenses.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.44.3.txt`
- **Purpose:** Adds richer inspection/debug UX and hardens corrupted-superblock handling.
- **Key symbols/config:** deeper `debugfs inode_dump/block_dump`, `dumpe2fs` MMP output, `e2mmpstatus`.
- **Dependencies/compat:** Android sync, 32-bit MIPS/LFS consistency.
- **Integration role:** Better forensic tooling while tightening fsck behavior on malformed superblocks.
- **Risks/study notes:** Includes fixes for infinite loops and hangs on malicious metadata.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.44.4.txt`
- **Purpose:** Introduces basic fs-verity feature acceptance/creation support.
- **Key symbols/config:** ext4 verity feature pass-through in `e2fsck` + creation via `mke2fs`.
- **Dependencies/compat:** Darwin non-512 block devices, old gcc, Android sync.
- **Integration role:** Establishes early userspace compatibility for kernel verity adoption.
- **Risks/study notes:** “Basic support” means limited behavior; consumers should not assume full tooling maturity yet.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.44.5.txt`
- **Purpose:** Usability plus correctness fixes across verity/ACL/resize/tune paths.
- **Key symbols/config:** e2fsck prompt wording (“Optimize?”), verity bug fixes, extent-tree checksum update fix, fuse2fs arg parsing.
- **Dependencies/compat:** non-glibc build fixes.
- **Integration role:** Cleans up 1.44-era feature rough edges.
- **Risks/study notes:** Includes journal user-count corruption segfault guard.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.44.6.txt`
- **Purpose:** Bugfix release focused on large-dir and robustness.
- **Key symbols/config:** `largedir` fsck handling, hugefile metadata reserve fix, >2GiB copy/stat fixes.
- **Dependencies/compat:** Android sync; badblocks/libblkid link reduction.
- **Integration role:** Makes large-file and large-directory workflows safer.
- **Risks/study notes:** Explicit hardening against invalid group descriptors (“possibly being p0wned”).

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.45.0.txt`
- **Purpose:** Feature release adding `e2scrub` ecosystem and casefold groundwork.
- **Key symbols/config:** `force_fsck`, `e2scrub/e2scrub_all`, fuse2fs `fakeroot`, charset/casefold feature plumbing, debugfs checksum testing.
- **Dependencies/compat:** build support for LTO/UBSAN/ASAN/TSAN.
- **Integration role:** Adds operational scrub workflow for mounted LVM-backed ext filesystems.
- **Risks/study notes:** Casefold was initially partial; later point releases finalize behavior.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.45.1.txt`
- **Purpose:** Finalizes casefold behavior with kernel alignment.
- **Key symbols/config:** switch to Unicode 12.1 + NFD; feature name `fname_encoding` → `casefold`; fsck bitmap-unused-bit checks.
- **Dependencies/compat:** better e2scrub capability/error messaging, container capabilities metadata.
- **Integration role:** Locks userspace behavior to shipped kernel semantics.
- **Risks/study notes:** important migration point for deployments using early encoding experiments.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.45.2.txt`
- **Purpose:** Operational polish for cron-driven `e2scrub_all`.
- **Key symbols/config:** cron/no-LVM/no-package handling; mkfs proceed prompt fallback to English `y/Y`.
- **Dependencies/compat:** packaging/install fixes for cron directories.
- **Integration role:** Improves unattended system behavior and robustness.
- **Risks/study notes:** Small but reduces admin surprise and cron noise.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.45.3.txt`
- **Purpose:** Configuration and deployment refinements for scrub/fuse.
- **Key symbols/config:** `/etc/e2scrub.conf` `periodic_e2scrub`, fuse2fs path change to `/usr/bin`, FUSE v3 compatibility.
- **Dependencies/compat:** encrypted LUKS-on-LVM scrub handling.
- **Integration role:** Better packaging/runtime ergonomics for end users.
- **Risks/study notes:** Mount behavior differences between FUSE2/FUSE3 called out explicitly.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.45.4.txt`
- **Purpose:** Security fix release.
- **Key symbols/config:** CVE-2019-5094 (quota-code overrun), casefold-flag validation, root-dir recreation quota accounting.
- **Dependencies/compat:** cron behavior on non-systemd systems.
- **Integration role:** Important hardening checkpoint for fsck on corrupted inputs.
- **Risks/study notes:** Includes multiple e2scrub script safety fixes; relevant for distro maintenance.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.45.5.txt`
- **Purpose:** Security + reliability improvements with more mount-state sanity.
- **Key symbols/config:** CVE-2019-5188, tune2fs mounted `uninit_bg` prohibition, better `resize2fs -M` estimates.
- **Dependencies/compat:** Hurd/Illumos portability; reserve `fast_commit` codepoint.
- **Integration role:** Reinforces safe live-filesystem mutation boundaries.
- **Risks/study notes:** Highlights pseudo-fs naming edge case that can confuse mountpoint discovery.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.45.6.txt`
- **Purpose:** Hardening release with large-scale directory/memory handling improvements.
- **Key symbols/config:** `debugfs` command-file comments, >2GiB metadata structure handling in fsck, large-file `filefrag`.
- **Dependencies/compat:** gcc-10, Hurd portability; reserved `EXT2_ET_NO_GDESC`.
- **Integration role:** Improves resilience/perf for very large directory sets.
- **Risks/study notes:** Includes multiple fuzz-originated OOB fixes.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.45.7.txt`
- **Purpose:** Adds DAX/xattr namespace/casefold+encryption support and multiple correctness fixes.
- **Key symbols/config:** `chattr/lsattr` `'x'` (DAX), `gnu.*` xattrs, simultaneous casefold+encryption support.
- **Dependencies/compat:** kernel-version coupling for feature combinations.
- **Integration role:** Prepares userspace for newer ext4 feature combinations in production.
- **Risks/study notes:** Includes htree depth validation fix and MMP unlock correctness.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.46.0.txt`
- **Purpose:** Major feature release adding `fast_commit` and `stable_inodes`.
- **Key symbols/config:** `COMPAT_FAST_COMMIT`, `COMPAT_STABLE_INODES`, `check_encoding` in fsck, fuse2fs `-o norecovery`.
- **Dependencies/compat:** requires newer kernels for full fast_commit benefit; synced jbd2 recovery/revoke code with kernel.
- **Integration role:** Core inflection point for modern ext4 journaling and encrypted/casefold validation.
- **Risks/study notes:** Directory rehash ENOSPC/csum-space bugfix indicates tricky metadata accounting paths.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.46.1.txt`
- **Purpose:** Immediate stabilization of 1.46.0 features.
- **Key symbols/config:** xattr set segfault fix, `large_dir >4GB` acceptance, big-endian fast_commit fixes.
- **Dependencies/compat:** pthread-without-FUSE build fix; `qsort_r` portability.
- **Integration role:** Essential patch level for mixed-arch fast_commit deployments.
- **Risks/study notes:** `mke2fs -d` inline_data+ACL/xattr import path was a correctness hotspot.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.46.2.txt`
- **Purpose:** Feature increment + bugfixes.
- **Key symbols/config:** `tune2fs -c random`, `FS_NOCOMP_FL` in `chattr/lsattr`; debugfs uid/gid and path handling fixes.
- **Dependencies/compat:** direct I/O on non-1k logical sectors; avoid `loff_t`.
- **Integration role:** Improves admin ergonomics and broadens hardware-sector compatibility.
- **Risks/study notes:** fixes MMP-stop crash-on-open-error path.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.46.3.txt`
- **Purpose:** Correctness fixes with focus on MMP/resize and direct I/O regressions.
- **Key symbols/config:** `filefrag -V`; resize + MMP block overwrite corruption fix.
- **Dependencies/compat:** sparc64/arm64 fast_commit portability.
- **Integration role:** Critical for safe growth operations on MMP-enabled file systems.
- **Risks/study notes:** includes e2image QCOW2 multiplication-overflow fix (data-integrity risk).

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.46.4.txt`
- **Purpose:** Default policy shifts and quota/image correctness.
- **Key symbols/config:** default inode size now 256 (except Hurd), bigalloc warning threshold changed.
- **Dependencies/compat:** tests updated for new default; Hurd fixes.
- **Integration role:** Moves defaults toward modern feature compatibility (project quotas, timestamps, etc.).
- **Risks/study notes:** includes regression fix for creating image file into non-existent path.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.46.5.txt`
- **Purpose:** Resize/quota correctness and unix_io concurrency fixes.
- **Key symbols/config:** resize past inode-count limit via dropping last group; quota limit preservation during conversions.
- **Dependencies/compat:** `libuuid` entropy source improvements (`getrandom/getentropy`).
- **Integration role:** Better behavior near filesystem size boundaries and legacy quota formats.
- **Risks/study notes:** deadlock fixes in unix_io are high-impact for threaded bitmap loading.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.46.6.txt`
- **Purpose:** Large hardening/portability release and xattr-hash compatibility transition.
- **Key symbols/config:** signed/unsigned xattr-hash acceptance policy (Linux 6.2 transition), fuse2fs `offset=`, `E2FSPROGS_FAKE_TIME` honor in resize2fs.
- **Dependencies/compat:** autoconf 2.71, GitHub Actions CI, `--enable-largefile` (musl), mallinfo2 usage.
- **Integration role:** Bridges old/new kernel xattr hash behavior while strengthening corruption handling.
- **Risks/study notes:** CVE-2022-1304 class mitigations; many null/OOB/UBSAN defenses added.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.47.0.txt`
- **Purpose:** Feature release centered on `orphan_file` and mounted fs label/UUID ioctl updates.
- **Key symbols/config:** `orphan_file`, `metadata_csum_seed` defaults; `assume_storage_prezeroed`; mounted UUID/label ioctl path in `tune2fs/e2label`.
- **Dependencies/compat:** kernel-version dependence for ioctl support; fallback to legacy superblock writes.
- **Integration role:** Improves delete/truncate scalability and safer live label/UUID updates.
- **Risks/study notes:** casefold disable path now validated by scanning dirs for Casefold flag use.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.47.1.txt`
- **Purpose:** Large bugfix release with post-2038 handling and substantial safety/perf updates.
- **Key symbols/config:** post-2038 support (64-bit `time_t` builds), `mke2fs -d` tar import, `root_perms` option, udev anti-automount rule.
- **Dependencies/compat:** SOURCE_DATE_EPOCH reproducible builds; Fuse V3 build support; FreeBSD 14 `qsort_r` adjustments.
- **Integration role:** Strengthens journal-replay correctness, orphan-file init flow, and namespace/mount detection logic.
- **Risks/study notes:** includes major buffer-overrun fix in `ext2fs_image_super_read()` and multiple divide-by-zero/deadlock fixes.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.47.2.txt`
- **Purpose:** Feature and orphan_file correctness updates.
- **Key symbols/config:** deprecate `tune2fs -r` in favor of `-E revision=<fs-rev>`; debugfs orphan-list command; orphan_file big-endian/resize checksum fixes.
- **Dependencies/compat:** GCC 15 / C23 build fixes; `libarchive` optional build path.
- **Integration role:** Reduces user footguns around revision settings and stabilizes orphan-file lifecycle.
- **Risks/study notes:** fixes bug where fsck could skip needed orphan cleanup on orphan_file filesystems.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.47.3.txt`
- **Purpose:** Significant fuse2fs feature expansion + broad correctness alignment with kernel semantics.
- **Key symbols/config:** fuse2fs `XATTR_CREATE/REPLACE`, `FALLOC_FL_ZERO_RANGE`, fsxattr attrs, `lockfile` option; `mke2fs -d` copies fs-verity/chattr flags.
- **Dependencies/compat:** many xfstests-driven fixes; unsupported-feature mount refusal.
- **Integration role:** Major maturity step for fuse2fs as practical ext4 userspace implementation.
- **Risks/study notes:** extensive corruption/extent-tree/fallocate fixes show high complexity in write-path parity.

## `sources/base-system/e2fsprogs/doc/RelNotes/v1.47.4.txt`
- **Purpose:** Follow-up stabilization with additional mkfs/fuse fixes and config improvements.
- **Key symbols/config:** `root_selinux` extended option, multiple `-E` support in mke2fs, fuse2fs lockfile/ro/journal/ACL/FITRIM/inline-data correctness fixes.
- **Dependencies/compat:** autoconf 2.72/libtool refresh, FS-verity header portability, Debian packaging updates.
- **Integration role:** Hardens fuse2fs behavior to better match kernel ext4 and refines mkfs defaults/warnings.
- **Risks/study notes:** very dense fuse2fs error-path and data-correctness fixes; treat as important patch level before relying on advanced fuse2fs operations.
