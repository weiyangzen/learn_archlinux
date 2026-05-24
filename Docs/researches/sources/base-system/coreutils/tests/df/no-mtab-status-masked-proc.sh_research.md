# Research: sources/base-system/coreutils/tests/df/no-mtab-status-masked-proc.sh

Source group: `group-001184-c16bcc8f6aff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/df/df-P.sh`
- **Purpose:** Verifies `df -P` (POSIX format) ignores `BLOCK_SIZE` environment overrides.
- **Key symbols/config:** `BLOCK_SIZE=1M`, `df -P .`, header-only comparison via `head -n1 | tr -s ' '`.
- **Dependencies:** test harness from `tests/init.sh` (`path_prepend_`, `print_ver_`, `compare`, `framework_failure_`).
- **Integration role:** Guards CLI compatibility: `-P` must enforce stable block-size semantics independent of user env.
- **Risks:** Only checks header, not numeric rows; assumes header token normalization is sufficient.
- **Study notes:** Good example of minimizing flakiness by comparing invariant output portions only.

## `sources/base-system/coreutils/tests/df/df-output.sh`
- **Purpose:** Comprehensive coverage of `df --output` behavior and edge cases.
- **Key symbols/config:**  
  - Mutual exclusion checks with `-i/-P/-T` in both option orders.  
  - Duplicate field rejection (`field 'target' used more than once`).  
  - Full field list equivalence for bare `--output`.  
  - Header content checks (`1K-blocks`, `Filesystem Type ...`).  
  - `--total` formatting in `target` column (`-` vs `total`).  
  - `--help` contains `--output`; `file` column echoes input args.
- **Dependencies:** `sed`, `grep`, harness helpers (`compare`, `fail` flow).
- **Integration role:** Regression net for option parser + output formatter + total-line rendering.
- **Risks:** String-exact diagnostics can break with wording changes/localization; assumes stable English messages.
- **Study notes:** This script maps many user-visible contracts in one place; useful when editing `df` option parsing.

## `sources/base-system/coreutils/tests/df/df-symlink.sh`
- **Purpose:** Ensures `df` dereferences symlinks to filesystem nodes/devices consistently.
- **Key symbols/config:** `df --out=source,target`, `ln -s "$file_system" symlink`, conditional checks using `findmnt -nro FSROOT`.
- **Dependencies:** `tail`, `grep`, `wc`, `uniq`, `findmnt`; harness (`skip_`, `dump_mount_list_`).
- **Integration role:** Protects device/source canonicalization logic, including historical `/dev/mapper` symlink cases.
- **Risks:** Environment-sensitive; skips many systems (non-1:1 mappings, BTRFS subvolumes, missing `findmnt`).
- **Study notes:** Demonstrates targeted gating to avoid false failures on modern complex mount topologies.

## `sources/base-system/coreutils/tests/df/header.sh`
- **Purpose:** Confirms `df .` output contains at least one newline (header + data expectation).
- **Key symbols/config:** `case $(df .) in *'\n'*)`.
- **Dependencies:** Only base harness and `df`.
- **Integration role:** Very small sanity check against empty/single-token output regressions.
- **Risks:** Minimal assertion; does not validate specific header text.
- **Study notes:** Acts as a smoke test, not a formatting-spec test.

## `sources/base-system/coreutils/tests/df/no-mtab-status-masked-proc.sh`
- **Purpose:** Tests `df` behavior when `/proc` is unreadable, using user/mount namespaces (static-binary-friendly path).
- **Key symbols/config:**  
  - `skip_if_root_`, `sanitizer_build_ df`, `unshare -rm`.  
  - Function override `df()` masking `/proc` with tmpfs.  
  - Success-vs-failure matrix for argumented vs non-argumented modes.
- **Dependencies:** `unshare`, mount namespaces, shell function shadowing, harness `returns_`.
- **Integration role:** Validates fallback/error policy when mount metadata is unavailable at runtime.
- **Risks:** Highly kernel/config dependent; namespace support and sanitizer builds cause skips.
- **Study notes:** Kept intentionally in sync with `no-mtab-status.sh` to ensure equivalent policy across simulation methods.

## `sources/base-system/coreutils/tests/df/no-mtab-status.sh`
- **Purpose:** Simulates mount-list read failure via `LD_PRELOAD` and verifies exit-status behavior.
- **Key symbols/config:**  
  - `require_gcc_shared_`, `HAVE_GETMNTENT` gate.  
  - Injected `k.so` overriding `fopen`, `open`, `getmntent` to force ENOENT paths.  
  - `cleanup_` unsets `LD_PRELOAD`.
- **Dependencies:** Shared-library toolchain, dynamic loader behavior, libc symbols, harness compile helper `gcc_shared_`.
- **Integration role:** Regression test for fallback chain and command semantics when system mount enumeration breaks.
- **Risks:** Fragile across libc/loader/platform differences; static binaries or hardened envs may skip/fail.
- **Study notes:** Strong example of fault injection at libc boundary instead of kernel namespace tricks.

## `sources/base-system/coreutils/tests/df/over-mount-device.sh`
- **Purpose:** Ensures `df` reports an over-mounted device node error and continues with other args.
- **Key symbols/config:** loopback ext2 images (`blob1`, `blob2`), double mount on same `mnt`, expected stderr message for eclipsed device.
- **Dependencies:** root privileges, `dd`, `mkfs.ext2`, loop mounts, `umount`; harness `require_root_`.
- **Integration role:** Protects correctness when path resolves to a device hidden by later mount.
- **Risks:** Requires mount/ext2/loop support; exact error-string assertion is brittle.
- **Study notes:** Also verifies partial-success behavior (error on one arg, still outputs valid row for `.`).

## `sources/base-system/coreutils/tests/df/problematic-chars.sh`
- **Purpose:** Validates one-output-line-per-entry and handling of mountpoint names with newline/non-UTF8 bytes.
- **Key symbols/config:** newline-containing `mnt`, locale branch using `LOCALE_FR_UTF8`, `printf` byte escapes.
- **Dependencies:** root, loop mount + ext2, locale availability, `basename`, `tail`.
- **Integration role:** Guards output escaping/quoting and encoding robustness in target column.
- **Risks:** Locale-dependent branch may skip; mountpoint with newline can be platform-sensitive.
- **Study notes:** Useful for reviewing how `df` sanitizes/prints mount targets under hostile filenames.

## `sources/base-system/coreutils/tests/df/skip-duplicates.sh`
- **Purpose:** Stress-tests duplicate mount-entry filtering and related semantics.
- **Key symbols/config:**  
  - Preload shim (`k.so`) provides synthetic `getmntent` table with duplicates/invalid entries/remote entries.  
  - Dynamic env substitutions: `CU_NONROOT_FS`, `CU_REMOTE_FS`, `CU_TEST_DUPE_INVALID`.  
  - Assertions for unique row counts, `--total`, `-a`, devname preference (`/fsname` over `fsname`), and latest devtype (`virtfs2 t2`).
- **Dependencies:** GCC shared build, `LD_PRELOAD`, mount-list support via `getmntent`, shell arithmetic/tools.
- **Integration role:** High-value regression suite for dedup logic, entry preference heuristics, and mode-specific behavior.
- **Risks:** Complex, environment-coupled expectations; line-count checks can be brittle if formatting changes.
- **Study notes:** Encodes nuanced policy decisions (dedupe in default/total, no dedupe side effects in `-a` and explicit args).

## `sources/base-system/coreutils/tests/df/skip-rootfs.sh`
- **Purpose:** Verifies pseudo-filesystem `rootfs` is hidden by default but visible in specific `-a/-t` combinations.
- **Key symbols/config:** wrapper `DF_a() { df -a -x fuse.portal "$@"; }`, checks for presence/absence of `^rootfs`.
- **Dependencies:** mount list availability, `timeout`, `grep`; skips when no `rootfs` in active mount source.
- **Integration role:** Enforces filtering policy for pseudo mounts and type filters.
- **Risks:** Depends on whether system path uses mountinfo/libmount semantics; may skip on nonmatching setups.
- **Study notes:** Distinguishes default behavior, explicit include (`-a -t rootfs`), and explicit exclude (`-x rootfs`).

## `sources/base-system/coreutils/tests/df/sync.sh`
- **Purpose:** Ensures `df --sync` calls `sync()` before filesystem stat calls.
- **Key symbols/config:** `very_expensive_`, `require_strace_ 'sync,statfs,fstatfs'`, parser `check_sync`.
- **Dependencies:** `strace`, kernel syscall tracing, potentially slow systems.
- **Integration role:** Verifies ordering contract of data-flush semantics before usage sampling.
- **Risks:** Trace output format can vary by platform; marked expensive due to global sync latency.
- **Study notes:** Focuses on syscall order, not just presence, which is the key contract here.

## `sources/base-system/coreutils/tests/df/total-unprocessed.sh`
- **Purpose:** Confirms non-zero exit and proper error messages when `--total` processes no filesystems.
- **Key symbols/config:** type-filter miss case (`-t _non_existent_fstype_ --total .`), nonexistent path case.
- **Dependencies:** `require_mount_list_`, `df --output=fstype`.
- **Integration role:** Protects user-visible failure semantics for empty result sets and bad args.
- **Risks:** Guarded condition (`fstype != '-'`) means partial coverage on systems where fstype can’t be determined.
- **Study notes:** Separates “no FS processed” logic from ordinary ENOENT argument error path.

## `sources/base-system/coreutils/tests/df/total-verify.sh`
- **Purpose:** Verifies arithmetic correctness of `df --total` for space and inode modes.
- **Key symbols/config:** inline Perl checker (`check-df`) parses rows, sums numeric columns, compares with `total ... -` row.
- **Dependencies:** `require_perl_`, stable output format under `-P`; `--block-size=512` avoids rounding artifacts.
- **Integration role:** Numeric integrity test for aggregation codepaths (space and inode totals).
- **Risks:** Parser tied to specific output regex; formatting changes may break test independent of logic.
- **Study notes:** Good demonstration of choosing units (`512`) to make displayed sums exactly additive.

## `sources/base-system/coreutils/tests/df/unreadable.sh`
- **Purpose:** Ensures `df` handles unreadable paths and FIFO arguments without crashing/failing unexpectedly.
- **Key symbols/config:** `skip_if_root_`, permission drop (`chmod a-r`), `mkfifo_or_skip_`, `timeout 10 df fifo`.
- **Dependencies:** filesystem permissions semantics, FIFO support.
- **Integration role:** Hardens argument-path handling for non-regular/non-readable inputs.
- **Risks:** Root bypasses permission checks, so test intentionally skips as root.
- **Study notes:** Lightweight resilience test for stat/query behavior on special files and restricted perms.

