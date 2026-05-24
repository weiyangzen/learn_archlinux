## `v1.02.txt`
- **Purpose:** Early stabilization release for Linux 1.3-era compatibility and safer fs creation/checking behavior.
- **Important symbols/config:** `mke2fs -F` whole-disk force; `e2fsck` fragmentation stats; `lsattr` named-pipe hang fix.
- **Dependencies:** Kernel compatibility fixes (1.3 pl45+), link-order/build flag cleanups (`-ansi`, debugfs linking).
- **Integration role:** Tightens baseline behavior of core tools (`e2fsck`, `mke2fs`, `fsck`, `lsattr`) before major format evolution.
- **Risks/study notes:** Shows early focus on operator safety (whole-disk warning) and scheduler correctness in `fsck` pass ordering.

## `v1.03.txt`
- **Purpose:** Introduces cross-arch format consistency and early support for evolving ext2 revisions.
- **Important symbols/config:** m68k bit numbering alignment; fatal superblock consistency handling; root-parallel fsck flag.
- **Dependencies:** ext2 library correctness for readonly/device sizing; floating-point/lib interactions affecting tests.
- **Integration role:** Hardens library error semantics that downstream tools (`mke2fs`, `e2fsck`) rely on.
- **Risks/study notes:** Parallel root checking is explicitly “less safe”; release marks growing compatibility pressure across architectures.

## `v1.04.txt`
- **Purpose:** First official Linux 2.0-capable release plus packaging/build-system cleanup.
- **Important symbols/config:** `--enable-dynamic-e2fsck`; improved `e2fsck -b 8193` recovery hinting.
- **Dependencies:** RPM spec inclusion; linker behavior workarounds; generated headers/manpages via custom substitution.
- **Integration role:** Reduces accidental linkage to system libs and trims rescue-disk dependency footprint.
- **Risks/study notes:** Dynamic `e2fsck` is supported but discouraged for resilience reasons.

## `v1.05.txt`
- **Purpose:** Major feature expansion (UUID/label/last-mounted, HURD handling, byte-swap tooling).
- **Important symbols/config:** Superblock fields (`UUID`, label); `e2fsck -s`; `debugfs -R/-f`; `tune2fs -C`; `--enable-old-bitops`.
- **Dependencies:** `creator_os` handling across OS variants; new `lib/uuid`; ELF `.so` install correctness.
- **Integration role:** Builds cross-OS ext2 variant awareness and richer metadata lifecycle across `mke2fs`/`tune2fs`/`dumpe2fs`/`e2fsck`.
- **Risks/study notes:** Complex behavior changes in inode/link/deletion semantics highlight data-loss edge-case hardening.

## `v1.06.txt`
- **Purpose:** Critical data-protection fix around backup superblock writes and general e2fsck robustness.
- **Important symbols/config:** `EXT2_FLAG_SWAP_BYTES` rename; explicit preenhalt messaging; `-V` now reports linked lib version.
- **Dependencies:** HURD filesystem behavior fixes in block iteration; Linux/FT bootloader mode-bit compatibility.
- **Integration role:** Improves trustworthiness of repair paths and diagnosability of utility/lib version mismatches.
- **Risks/study notes:** High-severity prior bug could destroy backup metadata during close-on-error paths.

## `v1.07.txt`
- **Purpose:** Performance and scalability release for large filesystems plus stronger consistency checks.
- **Important symbols/config:** Memory reduction in inode-count tracking; new checks for direntry shape/root links/dot entries.
- **Dependencies:** New abstractions (`dblist`, range bitmap APIs, test I/O manager); shared-lib dependency metadata.
- **Integration role:** Refactors internal APIs out of apps into `libext2fs`, improving reuse and long-term maintainability.
- **Risks/study notes:** Strong checkpoint in moving from ad-hoc logic to reusable primitives and callback-rich iteration APIs.

## `v1.08.txt`
- **Purpose:** Fixes severe `e2fsck` hardlink-scale slowdown and extends sparse-super support.
- **Important symbols/config:** `ext2fs_create_icount2(hint)`; `-s` support in `mke2fs`/`tune2fs`; `ext2fs_get_library_version`.
- **Dependencies:** Library/app version-check integration; RAID-aware bitmap placement and larger block-group bounds.
- **Integration role:** Bridges compatibility checking, performance abstraction testing, and new feature-flag handling.
- **Risks/study notes:** 1.08 introduced regressions later fixed in 1.09; important for chronology of fast-follow fixes.

## `v1.09.txt`
- **Purpose:** Bugfix follow-up to 1.08 regressions (init sizing and version parsing).
- **Important symbols/config:** `ext2fs_initialize()` overhead sizing correction; version-string parser input fix.
- **Dependencies:** Minimal feature growth; quality/stability correction cycle.
- **Integration role:** Stabilizes newly changed initialization and parsing logic before broader adoption.
- **Risks/study notes:** Illustrates release cadence: performance/features in one release, correctness patch immediately after.

## `v1.10.txt`
- **Purpose:** Compatibility rollback/default tuning plus RAID stride option and serious bug fixes.
- **Important symbols/config:** `mke2fs -R stride=<n>`; revision-0 default restored; sparse-super warning language.
- **Dependencies:** Kernel compatibility (1.2/2.0), `-static` configure probing, library iterator/cache refactor.
- **Integration role:** Introduces handle-dup/copy APIs (`ext2fs_dup_handle`, bitmap/dblist copy) to enable future resizer work.
- **Risks/study notes:** Multiple infinite-loop/corruption edge fixes indicate high complexity in allocator/repair paths.

## `v1.11.txt`
- **Purpose:** Correctness fixes in bitmap/metadata conflict detection and badblocks coverage.
- **Important symbols/config:** Proper blocksize passing to badblocks; improved output formatting/manpage hygiene.
- **Dependencies:** New APIs (`ext2fs_allocate_group_table`, `ext2fs_move_blocks`, `ext2fs_dblist_count`).
- **Integration role:** Better metadata conflict diagnostics and stronger primitive support for resize/move workflows.
- **Risks/study notes:** Prior badblocks parameter bug meant incomplete media testing coverage.

## `v1.12.txt`
- **Purpose:** Large portability and feature release (glibc, large files, direntry filetype, progress reporting, robust e2fsck architecture).
- **Important symbols/config:** `EXT2_FEATURE_*` support (`FILETYPE`, `LARGE_FILE`, `DIR_PREALLOC`); `e2fsck -C`; new `e2label`.
- **Dependencies:** memory wrappers (`ext2fs_get_mem` family), header rename `ext2_io.h`, DOS I/O contributions.
- **Integration role:** Major internal decoupling (all pass problems through `fix_problem()`), making `e2fsck` library-callable.
- **Risks/study notes:** Pivotal architectural release; introduces many modernized APIs and compatibility layers.

## `v1.13.txt`
- **Purpose:** Reliability fixes across `debugfs`, `mke2fs`, `fsck`, and `e2fsck` safety.
- **Important symbols/config:** `/etc/fstab` direct parsing for pass-number semantics; auto-create `/lost+found`.
- **Dependencies:** Safer FD handling (0/1/2 checks), script-generation substitutions outside build tree.
- **Integration role:** Improves boot-time and diskless environments where `fstab` semantics are subtle.
- **Risks/study notes:** FD-sanity fix addresses catastrophic misbinding risk (device opened as stdio).

## `v1.14.txt`
- **Purpose:** Parsing and portability cleanup with smaller behavior fixes.
- **Important symbols/config:** Better `fstab` blank/comment/missing-pass handling; `chattr` recursion avoids symlink traversal.
- **Dependencies:** Linux 1.2 + Solaris build compatibility; updated `config.guess`.
- **Integration role:** Stabilizes tool behavior in heterogeneous Unix environments.
- **Risks/study notes:** Continues trend of defensive input handling in admin-facing tooling.

## `v1.15.txt`
- **Purpose:** Usability/performance improvements plus richer mkfs heuristics and progress bars.
- **Important symbols/config:** `mke2fs -T` usage type; fsck-driven `-C` multi-progress management; `MKE2FS_SYNC`.
- **Dependencies:** Kernel field rename compatibility (`i_version`/`i_generation`), UUID privacy strategy shift to random where possible.
- **Integration role:** Better operator visibility and policy control during large/parallel checks.
- **Risks/study notes:** Sparse-super default plus older-kernel RO behavior requires careful compatibility planning.

## `v1.16.txt`
- **Purpose:** fsck race-condition fix and broader feature-bit management (`filetype`, `imagic`).
- **Important symbols/config:** `mke2fs -O` and `tune2fs -O` feature toggling; `dumpe2fs -f/-h`; debugfs `features`.
- **Dependencies:** Pre-2.2 kernel compatibility behavior gating; non-Unix portability (NT mention).
- **Integration role:** Establishes explicit feature management workflow across create/tune/check/debug tools.
- **Risks/study notes:** Signal-timing race in parallel fsck had hard-failure impact (SIGUSR1 before handler install).

## `v1.17.txt`
- **Purpose:** Quick corrective release for fsck parallel loop typo and UUID comparison bug.
- **Important symbols/config:** `FSCK_FORCE_ALL_PARALLEL` debug hook; stricter pass-2 direntry rules.
- **Dependencies:** Binary UUID compare fixed (`strncmp` misuse).
- **Integration role:** Reinforces fsck scheduler correctness and deterministic recovery behavior.
- **Risks/study notes:** Infinite-loop bug severity justifies immediate follow-up cadence.

## `v1.18.txt`
- **Purpose:** e2fsck stability fixes (imagic/restart core dumps) plus badblock-list efficiency.
- **Important symbols/config:** non-preen immutable-clearing prompts; improved `/lost+found` filetype handling.
- **Dependencies:** Updated tests and API name migration to new badblocks interfaces.
- **Integration role:** Improves resilience under extreme corruption/restart scenarios.
- **Risks/study notes:** Close-filesystem-before-free strategy indicates lessons from crash-during-repair durability.

## `v1.19.txt`
- **Purpose:** Major ext3/journaling era transition, plus `resize2fs` release and i18n introduction.
- **Important symbols/config:** `/sbin/fsck.ext3` symlink; `--enable-compression`; `--enable-nls`; disable mount-count via `-1`.
- **Dependencies:** temporary mount for journal replay; new debugfs commands (`rdump`, `lcd`, catastrophic `-c` open mode).
- **Integration role:** Bridges ext2 tooling into ext3 operational model with shared binaries and updated policies.
- **Risks/study notes:** Journal replay and on-line dump interactions flagged as potentially subtle due to ext3 writeback behavior.

## `v1.20.txt`
- **Purpose:** User-mode ext3 journal replay and safer mounted-filesystem tuning; adds `e2image`.
- **Important symbols/config:** orphan-list handling; `e2fsck -C` FD validation; `EXT2_FLAG_SUPER_ONLY`; `set_super_value` command.
- **Dependencies:** new `ext2fs_find_block_device`, sync-device abstraction, kernel-header decoupling (`<ext2fs/ext2_fs.h>`).
- **Integration role:** Deepens ext3 lifecycle support (create/add/remove journal, replay, metadata imaging).
- **Risks/study notes:** API/source compatibility break (`ext2fs_sb` -> `ext2_super_block`) important for external consumers.

## `v1.21.txt`
- **Purpose:** Footprint-reduction build modes and targeted ext3/e2fsck correctness fixes.
- **Important symbols/config:** `--disable-swapfs`, `--disable-debugfs`, `--disable-imager`, `--disable-resizer`.
- **Dependencies:** Hurd device-number workaround; ext3 revoke sync with upstream.
- **Integration role:** Enables minimal rescue-oriented builds while keeping shared code paths stable.
- **Risks/study notes:** Regressions from 1.20 quickly addressed; highlights fragility of fast-moving ext3 support.

## `v1.22.txt`
- **Purpose:** Focused fixes for orphan/special-file handling, tune2fs regression, endian issues.
- **Important symbols/config:** platform-neutral `BLKFLSBUF`/`FDFLUSH` defines; BitKeeper workflow note.
- **Dependencies:** big-endian build behavior when `--disable-swapfs`; Hurd compile repair.
- **Integration role:** Keeps cross-platform and reduced-build configurations functional.
- **Risks/study notes:** Small but critical release, especially for mounted-journal modification reliability.

## `v1.23.txt`
- **Purpose:** Adds initial Extended Attributes support and external-journal operational support.
- **Important symbols/config:** EA checking in `e2fsck`; e2image raw mode; fsck `auto` type; ext3 orphan/journal error semantics.
- **Dependencies:** 64-bit block device patch support; manpage guidance for external journals.
- **Integration role:** Expands metadata model and journal topologies while preserving check/repair paths.
- **Risks/study notes:** Explicit warning behavior when errors persist at end of fsck is operationally important.

## `v1.24.txt`
- **Purpose:** 1.24/1.24a bugfixes and safer signature zapping/device detection behavior.
- **Important symbols/config:** `mke2fs` signature handling; external journal selection via `UUID=`/`LABEL=`.
- **Dependencies:** BLKGETSIZE64 support rollback due to unsafe unofficial ioctl semantics.
- **Integration role:** Balances feature ambition with real-world distro/kernel variance.
- **Risks/study notes:** 1.24a indicates immediate fix for version-string segfault in `mke2fs`.

## `v1.25.txt`
- **Purpose:** Bugfix-only cleanup with safety and build-system correctness.
- **Important symbols/config:** no fallback to alternate superblock when user explicitly specifies one.
- **Dependencies:** Hurd build fix (`linux/config.h` include removal), autoconf macro modernization.
- **Integration role:** Improves recovery determinism and toolchain robustness.
- **Risks/study notes:** Pathname-with-spaces failures in `compile_et`/`mk_cmds` show build script fragility.

## `v1.26.txt`
- **Purpose:** Large recovery/resilience release: better backup-SB discovery, external-journal correctness, debugfs recovery tooling.
- **Important symbols/config:** `tune2fs -T` last-check time; `e2fsck -c -c` read/write tests; new debugfs `undel`.
- **Dependencies:** kernel `ulimit` workarounds; mounted/swap detection improvements via `/proc/swaps`; large-file support across tools.
- **Integration role:** Strengthens disaster recovery workflows and correctness on 2k/4k blocks + ext3 transitions.
- **Risks/study notes:** External journal replay corruption bug fixed; high-severity historical issue.

## `v1.27.txt`
- **Purpose:** Targeted fixes and QoL upgrades, including ext3 command aliases and test environment correctness.
- **Important symbols/config:** hard links/man pages for `fsck.ext3` and `mkfs.ext3`; `mkfs.ext3` argv behavior.
- **Dependencies:** `LD_LIBRARY_PATH` for `make check`; locale setup (`setlocale(LC_CTYPE,0)` fix).
- **Integration role:** Tightens distro/tooling consistency and developer test fidelity.
- **Risks/study notes:** Journal inode-missing crash fix is key for robustness under metadata corruption.

## `v1.28.txt`
- **Purpose:** Adds htree checking/optimization and major fsck/resize scalability hardening.
- **Important symbols/config:** `e2fsck -D`; support for 8k/16k block filesystems; EVMS plugin support.
- **Dependencies:** V2 direntry/endian semantics (`EXT2_DIRBLOCK_V2_STRUCT`); synchronous directory feature support.
- **Integration role:** Significant modernization for indexed dirs, EVMS environments, and resize safety logic.
- **Risks/study notes:** Includes data-loss-critical fixes (orphan truncation `dtime` handling) and `SIGINT/SIGTERM` safe exit.

## `v1.29.txt`
- **Purpose:** Fixes `-D` directory optimization corruption bug and enables dir_index by default in mkfs.
- **Important symbols/config:** default directory indexing feature enablement; `tune2fs` support for same flag.
- **Dependencies:** LVM label resolution bugfix.
- **Integration role:** Consolidates htree feature into default creation path.
- **Risks/study notes:** Fencepost corruption risk (1/512 probability) in optimization path is severe and notable.

## `v1.30.txt`
- **Purpose:** Metadata evolution (mkfs time, meta_bg, default mount opts) and extensive htree/journal/debug fixes.
- **Important symbols/config:** new superblock `s_mkfs_time`; support for `meta_bg`; topdir inode flag for Orlov allocator.
- **Dependencies:** improved device/loop detection and ioctl-path handling (`BLKFLSBUF` preference).
- **Integration role:** Aligns userspace with emerging ext3/ext4-era metadata and mount policy persistence.
- **Risks/study notes:** Subtle htree correctness fixes indicate high algorithmic complexity in directory salvage/compression.

## `v1.31.txt`
- **Purpose:** EVMS plugin sync and key e2fsck close/exit-code correctness fixes.
- **Important symbols/config:** `E2FSCK_JBD_DEBUG` controls jbd debug level.
- **Dependencies:** backup superblock/descriptor write policy adjustments in close/flush paths.
- **Integration role:** Ensures fsck return codes correctly drive boot scripts/reboot decisions.
- **Risks/study notes:** Prior interruption could falsely mark dirty fs clean; this release patches that high-risk behavior.

## `v1.32.txt`
- **Purpose:** Performance bugfix release for Unix I/O cache writeback behavior.
- **Important symbols/config:** none major; cache dirty-marking fix.
- **Dependencies:** internal I/O path optimization.
- **Integration role:** Reduces unnecessary writeback overhead affecting `e2fsck` runtime.
- **Risks/study notes:** “Harmless but slow” bug underscores performance sensitivity to cache flags.

## `v1.33.txt`
- **Purpose:** Adds `logsave`, introduces `blkid` library, and broad distro/portability cleanup.
- **Important symbols/config:** `logsave`; blkid-backed `LABEL=`/`UUID=` resolution in `fsck`/`tune2fs`/`e2label`.
- **Dependencies:** readline dynamic linking in `ss` (`SS_READLINE_PATH`), EVMS bugfix import.
- **Integration role:** Major identity-resolution shift from full device scans to cache+verify model.
- **Risks/study notes:** `mke2fs` default dir_index reverted off in this release (after earlier default-on), showing policy recalibration.

## `v1.34.txt`
- **Purpose:** fsck spin fix, device-sector-aware mkfs defaults, resize semantics and diagnostics upgrades.
- **Important symbols/config:** `badblocks -t`; debugfs `dump_unused` and `imap`; `--enable-test-io-debug`.
- **Dependencies:** VM/page-size alignment workarounds for kernel bugs; blkid UDF/cache fixes.
- **Integration role:** Improves large-disk practical usability and forensic/debug tooling.
- **Risks/study notes:** Shrink then grow no longer reversible regarding chopped badblock metadata.

## `v1.35.txt`
- **Purpose:** Robustness and portability hardening with many `e2fsck`/`debugfs`/`badblocks` fixes.
- **Important symbols/config:** `e2fsck -k` with `-c`; journal inode location backup in superblock.
- **Dependencies:** SE Linux xattr/symlink handling; pager discovery (`DEBUGFS_PAGER`/`PAGER`).
- **Integration role:** Improves resilience in abort/error paths and user interaction polish.
- **Risks/study notes:** Double-`longjmp` invalid frame fix points to prior crash-risk in abort sequencing.

## `v1.36.txt`
- **Purpose:** Integrates Fedora patchset safely, especially resize inode support and corruption recovery.
- **Important symbols/config:** `mke2fs -R resize=...` now functional; image offsets `?offset=...`; `e2image -s/-I`; debugfs `-d`.
- **Dependencies:** 4TB+ handling, sector/ioctl updates, uuidd licensing/behavior changes, broad blkid probe expansion.
- **Integration role:** Very large consolidation release spanning ext2/3 operations, imaging, probing, portability.
- **Risks/study notes:** Explicit recovery instructions for Fedora-corrupted filesystems show real-world incident response.

## `v1.37.txt`
- **Purpose:** EA-in-inode validity support and correct initialization of large inode extra fields.
- **Important symbols/config:** checks for wrapped `i_blocks` edge at `2**32`; filefrag extent awareness.
- **Dependencies:** fixed I18N packaging path for `.gmo` artifacts.
- **Integration role:** Ensures inode creation paths in multiple tools do not leak stale metadata/EA garbage.
- **Risks/study notes:** “Uninitialized inode extra area” issue is a latent data-integrity/privacy risk.

## `v1.38.txt`
- **Purpose:** Stability/portability cleanup with blkid, filefrag, and e2fsck handling improvements.
- **Important symbols/config:** blkid single-match search option; `E2FSCK_TIME` env for deterministic tests.
- **Dependencies:** Linux 2.6 in-use detection in mkfs/badblocks; secure getenv behavior for setgid contexts.
- **Integration role:** Refines diagnostics, translation quality, and testability while fixing architecture-specific crashes.
- **Risks/study notes:** Includes strict-aliasing fixes (ia64) and safe error-path return corrections in libext2fs.

## `v1.39.txt`
- **Purpose:** 32-bit cleanliness for near-`2**32` blocks; configuration-driven defaults via `/etc/mke2fs.conf` and `/etc/e2fsck.conf`.
- **Important symbols/config:** exclusive opens; resize2fs online resize; `resize2fs -S`; superblock future-time checks.
- **Dependencies:** blkid/devmapper enhancements; RAID stride-aware allocation and resize propagation.
- **Integration role:** Moves policy to config files and improves safety for modern large-volume/admin workflows.
- **Risks/study notes:** Time sanity handling tied to distro boot clock issues; includes auto-fix behavior in preen mode.

## `v1.40.txt`
- **Purpose:** Aggregated multi-point release (1.40–1.40.11) centered on ext4 readiness, blkid/uuidd hardening, resize/e2fsck safety.
- **Important symbols/config:** ext4/ext4dev detection, `uuidd`, `mke2fs -E discard/nodiscard`, `tune2fs` feature controls, `fsck -M`, `blkid -g`.
- **Dependencies:** FIEMAP/FIBMAP support, devmapper/sysfs integration, pthread/static-link adjustments, broad distro bugfix stream.
- **Integration role:** Matures ext4-era tooling (extents, resize_inode/meta_bg constraints, progress/reporting, translation and packaging polish).
- **Risks/study notes:** Contains multiple corruption-regression fixes in resize/e2fsck and journal replay; chronology matters when bisecting issues.

## `v1.41.txt`
- **Purpose:** Aggregated ext4-era maintenance line (1.41–1.41.14) emphasizing correctness at scale, config governance, and UX safety.
- **Important symbols/config:** `e2fsck -E journal_only`; `force_no` in `e2fsck.conf`; stronger `mke2fs.conf` type validation; direct I/O options.
- **Dependencies:** extended rec_len policy consistency, 16T edge handling, ext4 error-tracking superblock fields (kernel 2.6.35/2.6.36 era).
- **Integration role:** Tightens interplay between kernel feature evolution and userspace repair/create/tune/debug behavior.
- **Risks/study notes:** Repeated fixes around resize inode/flex_bg, superblock reopen/exclusive open interactions, and big-endian compile/runtime correctness are key audit hotspots.
