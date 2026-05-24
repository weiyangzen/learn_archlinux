# Research: sources/base-system/coreutils/tests/cp/keep-directory-symlink.sh

Source group: `group-001179-9a20b7faa451`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/cp/abuse.sh`
- Purpose: regression test that `cp` refuses to write through a just-created destination symlink during multi-source copy.
- Key symbols/config: `cp -dR a/1 b/1 c`, expected stderr in `exp`, loop cases `dangling-dest` vs `existing-dest`.
- Dependencies: test harness (`tests/init.sh`, `compare`, `Exit`), symlink behavior in filesystem.
- Integration role: guards a symlink-clobber safety check in `cp` path handling.
- Risks/study notes: sensitive to exact diagnostics; validates both non-creation for dangling target and non-modification for writable pointed file.

## `sources/base-system/coreutils/tests/cp/acl.sh`
- Purpose: verify ACL preservation behavior across normal copy, `-p`, and `--attributes-only`.
- Key symbols/config: `require_acl_`, `USE_ACL` in `$CONFIG_HEADER`, `getfacl`/`setfacl`, `cp -p --attributes-only`.
- Dependencies: ACL-capable filesystem and utilities.
- Integration role: confirms attribute-preservation logic in `cp` for ACL metadata.
- Risks/study notes: skips aggressively when ACL support is partial; compares raw `getfacl` output, so format changes may affect stability.

## `sources/base-system/coreutils/tests/cp/attr-existing.sh`
- Purpose: ensure `--attributes-only` does not truncate or replace existing destination data unless explicitly forced.
- Key symbols/config: `cp --attributes-only`, `cp -a --attributes-only`, `--remove-destination`, `returns_ 1` for symlink source.
- Dependencies: hardlink/symlink support.
- Integration role: regression coverage for destination-preservation semantics.
- Risks/study notes: checks old bug where destination could be removed for hardlinked/non-regular source paths.

## `sources/base-system/coreutils/tests/cp/backup-1.sh`
- Purpose: basic self-copy backup behavior (`cp file file`) with explicit suffix/versioning.
- Key symbols/config: `--force --backup=simple --suffix=.b`, `-T`.
- Dependencies: standard file operations.
- Integration role: validates backup creation path independent of user env (`VERSION_CONTROL`, `SIMPLE_BACKUP_SUFFIX`).
- Risks/study notes: tightly checks both primary and backup file existence and content equality.

## `sources/base-system/coreutils/tests/cp/backup-dir.sh`
- Purpose: verify `cp -b` behavior with directory targets and recursive replacement edge cases.
- Key symbols/config: `cp -ab x y`, check absence of `y/x~`, bug note `62607` with `cp --recursive --backup src/* dst`.
- Dependencies: recursive copy semantics.
- Integration role: regression for directory backup naming and rename-based backup path.
- Risks/study notes: wildcard expansion (`src/*`) is shell-dependent but standard in POSIX sh.

## `sources/base-system/coreutils/tests/cp/backup-is-src.sh`
- Purpose: ensure backup is refused when it would destroy source (`a~` copying onto `a` with backup).
- Key symbols/config: `cp --b=simple a~ a`, expected diagnostic normalization via `sed`.
- Dependencies: deterministic stderr wording.
- Integration role: protects source-safety logic in backup collision detection.
- Risks/study notes: message text is asserted nearly verbatim (after prefix normalization).

## `sources/base-system/coreutils/tests/cp/capability.sh`
- Purpose: ensure capability xattrs survive preservation options.
- Key symbols/config: `HAVE_CAP`, `setcap/getcap`, `cp --preserve=xattr`, `cp --preserve=all`.
- Dependencies: root, libcap-enabled build, working cap tools/filesystem support.
- Integration role: validates ordering of ownership/xattr restore (historical bug lost caps).
- Risks/study notes: environment-heavy; skips if capability plumbing is unavailable.

## `sources/base-system/coreutils/tests/cp/copy-FMR.sh`
- Purpose: trigger and detect historical free-memory-read bug in fiemap copy path.
- Key symbols/config: generated sparse-ish file via Perl seeks/writes, `valgrind --error-exitcode=3 cp --reflink=never`.
- Dependencies: `valgrind`, `perl`.
- Integration role: memory-safety regression for extent/fiemap logic.
- Risks/study notes: primarily a sanitizer-style test; may be slow and toolchain-sensitive.

## `sources/base-system/coreutils/tests/cp/cp-HL.sh`
- Purpose: test `-H` recursive symlink-dereference behavior for command-line symlink arguments.
- Key symbols/config: `cp -H -R slink src-dir dest-dir`, readable copied file vs dangling inner symlink.
- Dependencies: symlink handling.
- Integration role: covers dereference policy distinction between top-level arg and nested entries.
- Risks/study notes: script itself notes missing `-L` coverage (`FIXME`).

## `sources/base-system/coreutils/tests/cp/cp-a-selinux.sh`
- Purpose: comprehensive SELinux context behavior test for `-a`, `-Z`, `--preserve=context`, `--preserve=all`, `--context`.
- Key symbols/config: `require_selinux_`, `ctx`, `mls_enabled_`, loopback mount with fixed `context=`, mutual-exclusion checks.
- Dependencies: root, SELinux tools (`chcon`, `restorecon`, `ls -Z`), mount/mkfs support.
- Integration role: major regression suite for context propagation, reset, override precedence, and ENOTSUP diagnostics.
- Risks/study notes: very environment-sensitive; many skip paths; asserts nuanced behavior for existing dirs and `--parents`.

## `sources/base-system/coreutils/tests/cp/cp-deref.sh`
- Purpose: regression for `cp -RL` when source/destination trees contain symlinks to common third directory.
- Key symbols/config: `cp -RL a b d` with `a`/`b` symlinked to `../c`.
- Dependencies: recursive dereference semantics.
- Integration role: prevents incorrect hardlink-to-directory failure path.
- Risks/study notes: small targeted case around prior 5.94 behavior.

## `sources/base-system/coreutils/tests/cp/cp-i.sh`
- Purpose: validate prompting/precedence across `-i`, `-f`, `-n`, and `--update=*`.
- Key symbols/config: piped answers `echo y/n | cp ...`, checks verbose output files, mutual exclusion with backup/update modes.
- Dependencies: deterministic prompt-driven exit status behavior.
- Integration role: option-resolution regression matrix for overwrite logic.
- Risks/study notes: extensive precedence checks; fragile if output text formats change.

## `sources/base-system/coreutils/tests/cp/cp-mv-backup.sh`
- Purpose: shared baseline for `cp` and `mv` backup policy combinations.
- Key symbols/config: loops over `--backup={none,off,numbered,t,existing,nil,simple,never}` and initial file states; compare against generated golden table.
- Dependencies: `ls` ordering/format assumptions in expected table.
- Integration role: catches behavioral drift in backup naming/versioning algorithms.
- Risks/study notes: large combinational test; output normalization via controlled setup.

## `sources/base-system/coreutils/tests/cp/cp-mv-enotsup-xattr.sh`
- Purpose: verify xattr-preservation behavior and diagnostics when destination FS lacks xattr support.
- Key symbols/config: loopback/ext2 and ramfs mounts, `setfattr/getfattr`, `cp -a`, `cp --preserve=all`, `cp --preserve=xattr`, `mv`.
- Dependencies: root, mount/mkfs, attr utilities, build-time `USE_XATTR`.
- Integration role: ensures graceful fallback for optional attrs and hard failure when explicitly required.
- Risks/study notes: heavy environment setup; includes symlink xattr copy regression (`trusted.*` namespace).

## `sources/base-system/coreutils/tests/cp/cp-parents.sh`
- Purpose: test `--parents` correctness for trailing slash, file/dir distinction, permission re-protection, no-preserve interactions, absolute path ACL regression.
- Key symbols/config: `cp -R --parents foo/ bar`, `cp -a --parents ...`, failure case `cp --parents f/g d`.
- Dependencies: umask/setgid sensitivity, symlink behavior.
- Integration role: validates path construction and metadata restoration in parent-directory creation logic.
- Risks/study notes: checks multiple historical regressions (6.7, 8.25, 9.1-9.3).

## `sources/base-system/coreutils/tests/cp/cross-dev-symlink.sh`
- Purpose: ensure symlink replacement works correctly across device boundaries.
- Key symbols/config: ext4 loop mount, pre-existing symlink in `path2`, `cp -dsf`.
- Dependencies: root, mkfs/mount loopback.
- Integration role: regression for cross-device destination replacement semantics.
- Risks/study notes: mount support required; narrow scenario but security-relevant.

## `sources/base-system/coreutils/tests/cp/debug.sh`
- Purpose: validate documented `--debug` output behavior in normal, attributes-only, update-skip, and write-failure paths.
- Key symbols/config: grep for `copy offload/reflink/sparse detection`, `--update=none` expects `skipped`, `/dev/full` failure test.
- Dependencies: `/dev/full` availability for last check.
- Integration role: protects user-facing debug contract and non-crash behavior on debug output failures.
- Risks/study notes: string-based assertions may need updates if debug phrasing evolves.

## `sources/base-system/coreutils/tests/cp/deref-slink.sh`
- Purpose: regression for `cp -d` with existing destination symlink.
- Key symbols/config: `cp -d f slink`.
- Dependencies: basic symlink semantics.
- Integration role: ensures no incorrect dereference/rewrite path when `-d` used.
- Risks/study notes: minimal but important for compatibility.

## `sources/base-system/coreutils/tests/cp/dir-rm-dest.sh`
- Purpose: verify `--remove-destination` for recursive dir copy and symlink-loop destination.
- Key symbols/config: repeated `cp -R --remove-destination d e`, then `cp --remove-destination file loop`.
- Dependencies: symlink loop behavior (`ELOOP` handling).
- Integration role: checks removal-before-copy semantics and loop edge case regression (<=8.29).
- Risks/study notes: simple functional checks, no diagnostic assertions.

## `sources/base-system/coreutils/tests/cp/dir-slash.sh`
- Purpose: ensure trailing slash on source dir does not flatten into destination root.
- Key symbols/config: `cp -R dir1/ dir2`, absence of `dir2/file`, presence of `dir2/dir1/file`.
- Dependencies: recursive copy path rules.
- Integration role: classic pathname interpretation regression.
- Risks/study notes: protects historical fileutils-4.0w bug.

## `sources/base-system/coreutils/tests/cp/dir-vs-file.sh`
- Purpose: ensure directory copy cannot replace existing regular file.
- Key symbols/config: `returns_ 1 cp -R dir file`, then `test -f file`.
- Dependencies: none beyond basic FS.
- Integration role: safety check against destructive type replacement.
- Risks/study notes: small but fundamental invariant.

## `sources/base-system/coreutils/tests/cp/existing-perm-dir.sh`
- Purpose: ensure recursive copy into existing directory does not “restore” broader permissions unexpectedly.
- Key symbols/config: crafted `src/dir` and `dst/dir` modes, `cp -r src/. dst/`, assert `dst/dir` stays `drwx------`.
- Dependencies: `stat --p=%A` support.
- Integration role: regression for permission propagation bug #9170.
- Risks/study notes: mode exactness depends on umask and chmod success.

## `sources/base-system/coreutils/tests/cp/existing-perm-race.sh`
- Purpose: race-style test that `cp -p --copy-contents` keeps destination permissions safe while copying FIFO.
- Key symbols/config: dual-group setup, background `cp`, mid-copy `ls -l -n`, mode/group assertions before and after completion.
- Dependencies: membership in two groups, local FS, FIFO support.
- Integration role: security-focused test against transient over-permissive windows.
- Risks/study notes: timing-sensitive; includes known FIXME for stricter expected mode.

## `sources/base-system/coreutils/tests/cp/fail-perm.sh`
- Purpose: validate failure semantics and directory mode restoration when source subtree has unreadable file/paths.
- Key symbols/config: non-root only, expected mode `dr-x------` on partial dest, EACCES diagnostics for symlink target-dir variants.
- Dependencies: `getlimits_`, non-root execution.
- Integration role: ensures robust error handling and sane partial-state permissions.
- Risks/study notes: exact errno text (`$EACCES`) asserted.

## `sources/base-system/coreutils/tests/cp/file-perm-race.sh`
- Purpose: ensure `cp -p --copy-contents` keeps destination file restrictive while FIFO copy is in progress.
- Key symbols/config: background `cp`, wait for file creation, check `ls -l` matches `-???------*`.
- Dependencies: local FS, FIFO support.
- Integration role: transient-permission security regression for file-copy path.
- Risks/study notes: race/timing sensitive but bounded with `timeout`.

## `sources/base-system/coreutils/tests/cp/into-self.sh`
- Purpose: ensure copying a directory into itself fails with stable diagnostics and no infinite loops.
- Key symbols/config: `cp -R dir dir`, `cp -rl dir dir`, repeated commands with numbered markers; compare full expected output.
- Dependencies: message stability.
- Integration role: protects cycle detection in recursive copy/link modes.
- Risks/study notes: strict text assertion; catches both semantic failure and hang regressions.

## `sources/base-system/coreutils/tests/cp/keep-directory-symlink.sh`
- Purpose: test `--keep-directory-symlink` behavior with `-RT --copy-contents`.
- Key symbols/config: symlink `a/d -> b`, runs with and without `--keep-directory-symlink`, verifies `a/b/e`.
- Dependencies: directory symlink semantics.
- Integration role: new option behavior coverage (2024+).
- Risks/study notes: no explicit `Exit $fail`; relies on command failures to fail test harness.

## `sources/base-system/coreutils/tests/cp/link-deref.sh`
- Purpose: comprehensive matrix for `cp --link` with `-L/-H/-P`, optional `-R`, and symlink types (to file/dir/dangling).
- Key symbols/config: runtime detect `can_hardlink_to_symlink`, structured expected vs actual records (`outformat`), exact error text checks.
- Dependencies: `stat`, `readlink`, and filesystem/linkat capabilities.
- Integration role: codifies dereference policy contract for hardlink-copy mode.
- Risks/study notes: highly portable-aware; conditional skips around platform link semantics.

## `sources/base-system/coreutils/tests/cp/link-heap.sh`
- Purpose: ensure `cp -al` with `--preserve=link` scales without excessive heap/VM growth.
- Key symbols/config: baseline `get_min_ulimit_v_`, large tree creation, constrained `ulimit -v` run.
- Dependencies: expensive test mode, `ulimit` support.
- Integration role: performance/memory regression guard for link-preservation bookkeeping.
- Risks/study notes: resource-sensitive and potentially flaky on constrained CI.

## `sources/base-system/coreutils/tests/cp/link-no-deref.sh`
- Purpose: ensure `cp --link --no-dereference` works on dangling symlink.
- Key symbols/config: `cp --link --no-dereference dangling-slink d2`.
- Dependencies: symlink and hardlink behavior.
- Integration role: regression for non-Linux historical misbehavior.
- Risks/study notes: minimal targeted case.

## `sources/base-system/coreutils/tests/cp/link-preserve.sh`
- Purpose: validate hardlink preservation across `-d`, `--preserve=links`, `-R -H/-L`, and explicit disable via `--no-preserve=links`; also checks `--no-preserve=mode`.
- Key symbols/config: repeated inode comparisons (`ls -i` extraction), multiple source topologies (hardlink/symlink).
- Dependencies: inode visibility and stable hardlink support.
- Integration role: broad invariants around link graph preservation vs expansion.
- Risks/study notes: many subcases; useful map of intended link semantics.

## `sources/base-system/coreutils/tests/cp/link-symlink.sh`
- Purpose: ensure `cp -al` path preserves symlink timestamps when hardlink-to-symlink emulation is used.
- Key symbols/config: `touch -m -h -d 2011-01-01 link`, `cp -al link link.cp`, check `stat %y`.
- Dependencies: ability to set symlink timestamps (`touch -h`).
- Integration role: metadata correctness for symlink-copy optimization path.
- Risks/study notes: skips on systems without symlink timestamp support.

## `sources/base-system/coreutils/tests/cp/link.sh`
- Purpose: basic `--link` and `--symbolic-link` overwrite behavior with existing destination and `-f`.
- Key symbols/config: `cp -f --link src dest`, `cp -f --symbolic-link src dest2`.
- Dependencies: standard link ops.
- Integration role: regression for old overwrite bug.
- Risks/study notes: only success-path checks; no inode/content assertions.

## `sources/base-system/coreutils/tests/cp/nfs-removal-race.sh`
- Purpose: simulate stale-stat NFS race where destination appears to exist but disappears before open.
- Key symbols/config: LD_PRELOAD shim intercepting `__xstat/stat/fstatat`, redirect `d` to `d2`, marker file `preloaded`.
- Dependencies: shared-library build (`require_gcc_shared_`), dynamic loader support.
- Integration role: robust open/create fallback regression for cross-client NFS races.
- Risks/study notes: preload interception portability is variable; script tolerates skip when ineffective.

## `sources/base-system/coreutils/tests/cp/no-ctx.sh`
- Purpose: ensure `cp -a` handles SELinux `ENODATA` (no context) gracefully and only hard-fails when context preservation is required.
- Key symbols/config: LD_PRELOAD stubs for `getfilecon/lgetfilecon` (+raw), explicit failure check for `--preserve=context`.
- Dependencies: SELinux headers/libs and shared preload capability.
- Integration role: prevents null-context crash regression (8.22).
- Risks/study notes: interception must work (`preloaded` marker) or test skips.

## `sources/base-system/coreutils/tests/cp/no-deref-link1.sh`
- Purpose: ensure `cp -d` detects same-file through destination symlink in directory target scenario.
- Key symbols/config: source `a/foo`, `b/foo -> ../a/foo`, expect exit 1, verify source unchanged.
- Dependencies: symlink resolution logic.
- Integration role: same-file safety regression.
- Risks/study notes: no stderr text assertion, only exit/data invariants.

## `sources/base-system/coreutils/tests/cp/no-deref-link2.sh`
- Purpose: same as above for single file `a` and destination dir symlink `b/a -> ../a`.
- Key symbols/config: `returns_ 1 cp -d a b`.
- Dependencies: symlink handling.
- Integration role: complementary same-file detection case.
- Risks/study notes: minimal and robust.

## `sources/base-system/coreutils/tests/cp/no-deref-link3.sh`
- Purpose: ensure `cp -d a b` fails when `b` is symlink to `a`.
- Key symbols/config: `ln -s a b`, expect nonzero and unchanged source content.
- Dependencies: symlink behavior.
- Integration role: direct same-file-through-symlink safety case.
- Risks/study notes: straightforward regression guard.

## `sources/base-system/coreutils/tests/cp/non-utf8-name.sh`
- Purpose: verify recursive `cp -r DIR/. target` handles non-UTF8 directory names across locales.
- Key symbols/config: `bad_unicode`, loop over `LC_ALL` values (`C`, `LOCALE_FR`, `LOCALE_FR_UTF8`), copy + cleanup checks.
- Dependencies: shell/filesystem support for raw bytes in names.
- Integration role: locale/encoding robustness for path handling.
- Risks/study notes: environment-dependent; skips if bad Unicode paths unsupported.

## `sources/base-system/coreutils/tests/cp/parent-perm-race.sh`
- Purpose: ensure `cp --preserve={mode|ownership} -R --parents` does not expose overly broad parent dir perms during copy.
- Key symbols/config: per-attr FIFO trick, background `cp`, pattern checks on `ls -ld` snapshot while running.
- Dependencies: local FS, FIFO, timing (`timeout`).
- Integration role: transient permission-hardening around parent dir creation.
- Risks/study notes: race-sensitive and pattern-based (not exact mode).

## `sources/base-system/coreutils/tests/cp/parent-perm.sh`
- Purpose: verify `cp -p --parents` updates permissions correctly even when destination parent dirs already exist with altered modes.
- Key symbols/config: modify `e/a` permissions, copy another path, compare `%A` between source/dest dirs with `sed s/s/x`.
- Dependencies: local FS, umask stability.
- Integration role: regression for permission propagation to preexisting parent dirs.
- Risks/study notes: handles inherited setgid oddity explicitly.

## `sources/base-system/coreutils/tests/cp/perm.sh`
- Purpose: exhaustive permission matrix across `mv`, `cp`, `cp -p`, force/no-force, existing/non-existing dest, varying umasks.
- Key symbols/config: nested loops on `u`, command, flags, and group/other perms; expected mode derivation logic.
- Dependencies: very expensive runtime, `stat` formatting.
- Integration role: broad correctness net for shared permission logic in copy/move paths.
- Risks/study notes: combinatorial stress test; strong oracle but high runtime.

## `sources/base-system/coreutils/tests/cp/preserve-2.sh`
- Purpose: parse/acceptance test for comma-separated preserve list.
- Key symbols/config: `cp --preserve=mode,links f g`.
- Dependencies: local FS (non-NFS via `require_local_dir_`).
- Integration role: option parser regression guard.
- Risks/study notes: intentionally minimal, only success-path.

## `sources/base-system/coreutils/tests/cp/preserve-gid.sh`
- Purpose: verify GID/UID preservation semantics for `cp` vs `cp -p`, as root and as nameless non-root identities.
- Key symbols/config: dynamic discovery of nameless IDs via Perl, helper funcs `create`, `t0`, `t1`, chroot execution with custom PATH.
- Dependencies: root, `perl`, `chroot --user/--groups`, writable `/tmp`.
- Integration role: deep ownership-preservation contract across privilege contexts.
- Risks/study notes: complex environment assumptions; strong coverage for fallback-to-primary-group behavior.

## `sources/base-system/coreutils/tests/cp/preserve-link.sh`
- Purpose: exercise bug 8419 fix for `cp -au` preserving hardlink topology when destination partially exists.
- Key symbols/config: `same_inode`, source/target tree builders, loop over whether `t/s/f` or `t/s/linkm` preexists.
- Dependencies: inode comparisons and timestamp manipulation.
- Integration role: ensures update mode does not accidentally copy instead of relinking.
- Risks/study notes: emphasizes nondeterministic traversal order and verifies both paths.

## `sources/base-system/coreutils/tests/cp/preserve-mode.sh`
- Purpose: validate mode outcomes under `--no-preserve=mode`, conflicting preserve/no-preserve flags, fifo copy, and ownership-only preserve.
- Key symbols/config: `get_mode` (`stat -c%f`), checks for regular file/dir/existing dest/fifo.
- Dependencies: fifo support optional.
- Integration role: option precedence and mode-default behavior regression suite.
- Risks/study notes: captures known regressions (8.20–8.29) for non-regular files.

## `sources/base-system/coreutils/tests/cp/preserve-slink-time.sh`
- Purpose: ensure `cp -Pp` preserves symlink timestamps, including on filesystems with coarse time resolution.
- Key symbols/config: requires `utimensat` or `lutimes`, helper `copy_timestamp_`, retry wrapper `retry_delay_`.
- Dependencies: symlink timestamp support.
- Integration role: metadata fidelity for symlink-preserving copy mode.
- Risks/study notes: timing-sensitive; retry logic reduces flakiness on GPFS-like systems.

## `sources/base-system/coreutils/tests/cp/proc-short-read.sh`
- Purpose: ensure `cp` correctly copies large `/proc` pseudo-files that can return short reads.
- Key symbols/config: source `/proc/cpuinfo`, compare normalized output against `cat`, skip on “replaced while being copied”.
- Dependencies: readable `/proc/cpuinfo`.
- Integration role: robustness against non-regular file read semantics.
- Risks/study notes: strips variable lines (`MHz`, `BogoMIPS`) before compare.

## `sources/base-system/coreutils/tests/cp/proc-zero-len.sh`
- Purpose: ensure files reporting `st_size==0` but containing data (e.g., `/proc/cpuinfo`) are copied non-empty.
- Key symbols/config: copy to `exp`, fallback to empty file if `/proc` unavailable, compare only emptiness status.
- Dependencies: `/proc` behavior or fallback.
- Integration role: guards against size-based premature zero-length copy logic.
- Risks/study notes: tolerates dynamic content differences and inode-race skip cases.

## `sources/base-system/coreutils/tests/cp/r-vs-symlink.sh`
- Purpose: verify `cp -r` behavior with symlinks (historically non-portable warning territory).
- Key symbols/config: copy dangling and valid symlinks with `-r`, check result type is symlink (`ls -l` mode starts `l`).
- Dependencies: symlink support.
- Integration role: compatibility regression around `-r` symlink semantics.
- Risks/study notes: stderr suppressed; behavior intentionally tracks legacy choice.

## `sources/base-system/coreutils/tests/cp/readonly-dir.sh`
- Purpose: test that `cp -r` and `cp -a` preserve readonly (`555`) directory permissions in copied trees.
- Key symbols/config: nested tree, `chmod -R -w`, mode checks via `stat --format=%a`.
- Dependencies: setgid skipped (`skip_if_setgid_`) to reduce mode noise.
- Integration role: new regression (2026) on directory mode preservation.
- Risks/study notes: strict numeric mode assertions could vary under unusual FS ACL defaults.

## `sources/base-system/coreutils/tests/cp/reflink-auto.sh`
- Purpose: verify `--reflink=auto` fallback semantics across filesystems and interaction with `--sparse` / overriding `--reflink=never`.
- Key symbols/config: cross-partition temp dir (`other-fs-tmpdir`), explicit failure with `--reflink` (always), success with auto.
- Dependencies: multi-filesystem temp helper.
- Integration role: confirms option fallback chain for copy strategy selection.
- Risks/study notes: assumes cross-partition reflink unsupported to force fallback path.

## `sources/base-system/coreutils/tests/cp/reflink-perm.sh`
- Purpose: ensure reflink copy preserves mode/timestamp under `--preserve`, and that `--attributes-only` disables reflink data copy.
- Key symbols/config: timestamp guard (`time_check`), `cp --reflink=auto --preserve`, attributes-only with both auto/always.
- Dependencies: reflink-capable or fallback behavior, `touch -d`.
- Integration role: metadata correctness and option precedence for reflink path.
- Risks/study notes: asserts destination not newer than source in time check.

## `sources/base-system/coreutils/tests/cp/same-file.sh`
- Purpose: large behavior matrix for copying when source/destination may resolve to same file via symlinks/hardlinks under many option combos.
- Key symbols/config: loops over args/options, normalized diagnostics, filesystem state snapshots, expected golden output with portability filters.
- Dependencies: nuanced platform behavior for hardlink-to-symlink; `ls -gG` format assumptions.
- Integration role: central regression oracle for same-file detection, backup/removal/link/symlink option interactions.
- Risks/study notes: very brittle by design; high-value for preventing subtle destructive regressions.

## `sources/base-system/coreutils/tests/cp/slink-2-slink.sh`
- Purpose: ensure `cp --update --no-dereference` works when both ends are symlinks (including dangling) to same target.
- Key symbols/config: `a/b -> file`, `c/d -> no-such-file`, two copy invocations.
- Dependencies: symlink support.
- Integration role: update-mode correctness for symlink metadata copy path.
- Risks/study notes: success-only test; no explicit content/type assertions after copy.

## `sources/base-system/coreutils/tests/cp/sparse-2.sh`
- Purpose: cover sparse-copy edge cases: trailing hole, sparse restoration, and debug behavior with sparse/reflink/copy-offload interactions.
- Key symbols/config: `seek_data_capable_`, `--sparse={always,never}`, debug output greps for sparse detection and offload avoidance.
- Dependencies: SEEK_DATA support.
- Integration role: validates sparse heuristics and strategy-selection diagnostics.
- Risks/study notes: combines functional (`cmp`) and debug-text checks.

## `sources/base-system/coreutils/tests/cp/sparse-extents-2.sh`
- Purpose: stress `--sparse=always` SEEK_DATA/extent copy path and compare extent maps.
- Key symbols/config: optional ext4 loop mount fallback, generated patterned data via Perl, `filefrag` map extraction and custom comparer.
- Dependencies: `perl`, `filefrag`, extent-capable filesystem; sometimes root for loopback path.
- Integration role: regression/perf correctness for extent-preserving sparse copying.
- Risks/study notes: partially tolerant (warns on extent-map differences) while still enforcing data integrity.

## `sources/base-system/coreutils/tests/cp/sparse-extents.sh`
- Purpose: test extent-related sparse handling, especially allocation beyond file size and sparse-mode permutations.
- Key symbols/config: `require_sparse_support_`, `seek_data_capable_`, `fallocate` checks, loop over `--sparse={always,auto,never}` and allocation patterns.
- Dependencies: `fallocate` utility and filesystem support.
- Integration role: guards correctness for sparse/unwritten extent boundary cases.
- Risks/study notes: has disabled block for unwritten-extent advanced tests (`if false`), indicating known future work.

## `sources/base-system/coreutils/tests/cp/sparse-perf.sh`
- Purpose: ensure default copy path for sparse/large files stays performance-oriented (no unnecessary feature avoidance).
- Key symbols/config: `cp --debug` on sparse/non-sparse-compressible files, grep for `: avoided` must be absent, 1TiB sparse copy with `--reflink=never`.
- Dependencies: other-partition temp helper, SEEK_DATA support, large sparse file capability.
- Integration role: performance-regression guard for strategy heuristics (offload/reflink/sparse detection interplay).
- Risks/study notes: environment-dependent; skips on platforms with known `EINVAL` anomalies.

## `sources/base-system/coreutils/tests/cp/sparse-to-pipe.sh`
- Purpose: exercise sparse-file copy to FIFO/pipe destination.
- Key symbols/config: background `cat pipe > copy`, `cp sparse pipe`, final `cmp`.
- Dependencies: sparse support and FIFO support.
- Integration role: covers seldom-used non-seekable destination path in copy engine.
- Risks/study notes: uses `timeout`; potential timing flakiness mitigated by wait.

## `sources/base-system/coreutils/tests/cp/sparse.sh`
- Purpose: baseline `--sparse=always` behavior, incompatibility with `--reflink`, and sparse/non-sparse transition patterns.
- Key symbols/config: helper `cp_no_reflink`, block-count comparison `%b`, generated alternating zero/nonzero chunks with `dd`.
- Dependencies: sparse support; standard `dd`, `tr`.
- Integration role: core sparse-copy functional suite and option conflict enforcement.
- Risks/study notes: substantial pattern sweep; includes debug-friendly `ls -lsh` output during iterations.

## `sources/base-system/coreutils/tests/cp/special-bits.sh`
- Purpose: ensure `cp -p` preserves setuid/setgid/sticky-like special mode bits when permitted.
- Key symbols/config: root-required, files `a/b/c` with special bits, final non-root copy in `chroot` to show expected inability to preserve fully.
- Dependencies: root, user-switch via `chroot`.
- Integration role: permission-bit preservation contract across privilege boundaries.
- Risks/study notes: intentionally expects mismatch for non-root case (`test $p1 = $p2 && fail=1`).

## `sources/base-system/coreutils/tests/cp/special-f.sh`
- Purpose: ensure recursive copy of special file with `-f` unlinks existing destination and retries.
- Key symbols/config: `mkfifo fifo`, `cp -R $force fifo e` for both forced/unforced loops.
- Dependencies: FIFO support.
- Integration role: regression for destination replacement path for special files.
- Risks/study notes: contains a likely typo `framework-failure` (hyphen) vs common `framework_failure_`; worth checking harness compatibility.

## `sources/base-system/coreutils/tests/cp/src-base-dot.sh`
- Purpose: verify copying `../x/.` into current `.` with backup/archives is silent no-op.
- Key symbols/config: `cp --verbose -ab ../x/. .`, expected empty combined output.
- Dependencies: none special.
- Integration role: path-normalization and self-copy no-op behavior regression.
- Risks/study notes: asserts no output even with `--verbose`, so behavior is intentionally strict.

## `sources/base-system/coreutils/tests/cp/symlink-slash.sh`
- Purpose: ensure trailing slash on symlink argument forces dereference under `-dR`.
- Key symbols/config: `cp -dR symlink/ s`, then `ls -l s` expected effectively empty dir listing (`total 0`).
- Dependencies: symlink to directory semantics.
- Integration role: path parsing + trailing-slash interpretation regression.
- Risks/study notes: protects against unconditional slash stripping.

## `sources/base-system/coreutils/tests/cp/thru-dangling.sh`
- Purpose: validate documented refusal to write through dangling symlinks by default, POSIXLY_CORRECT override, and `-f` loop-symlink replacement behavior.
- Key symbols/config: expected message `not writing through dangling symlink`, env `POSIXLY_CORRECT=1`, loop symlink case (`ln -s loop loop`).
- Dependencies: deterministic diagnostics and symlink semantics.
- Integration role: safety policy + compatibility switch coverage.
- Risks/study notes: checks both side effects and stderr text; important security/compatibility balance.

## `sources/base-system/coreutils/tests/cp/trailing-slash`
- Purpose: placeholder directing trailing-slash coverage to `../mv/trailing-slash`.
- Key symbols/config: no executable logic.
- Dependencies: none.
- Integration role: documents test-suite organization boundary between `cp` and `mv`.
- Risks/study notes: no direct coverage here; trailing-slash behavior for `cp` is tested by dedicated scripts above.

