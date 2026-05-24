# Research: sources/base-system/tar/tests/checkseekhole.c

Source group: `group-009197-261e9575cb0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/tar/tests/.gitignore`
- **Purpose:** Ignore generated Autotest artifacts, helper binaries/sources, fetched data, and temporary compressed test files.
- **Key items:** `atconfig`, `testsuite*`, `argcv.c/h`, `genfile*`, `download`, `compress-*.at`.
- **Integration / risks / study:** Keeps repo clean between `make check` runs; stale generated files can hide rebuild issues if not cleaned.

### `sources/base-system/tar/tests/Makefile.am`
- **Purpose:** Build and run GNU tar regression tests, generate `testsuite`, and compile helper test programs.
- **Key symbols/config:** `TESTSUITE_AT`, `AUTOTEST`, `check-local`, `check-full`, `installcheck-local`, `check_PROGRAMS`, `LDADD`, `AM_CPPFLAGS`.
- **Dependencies:** Automake/Autotest (`autom4te`), many `.at` files, helper C programs, libgnu and ACL/SELinux/i18n libs.
- **Integration / risks / study:** Central orchestration point; test list order/content defines coverage. Changes here can silently drop tests or alter portability.

### `sources/base-system/tar/tests/T-cd.at`
- **Purpose:** Verifies `-C` directives embedded in `-T` file lists during create.
- **Key symbols/config:** `AT_TAR_CHECK`, `AT_DATA(F1)`, `AT_SORT_PREREQ`, format limited to `ustar`.
- **Dependencies:** test harness + tar parser for file-list command semantics.
- **Integration / risks / study:** Guards path-context switching logic; regressions can archive wrong paths or skip entries.

### `sources/base-system/tar/tests/T-dir00.at`
- **Purpose:** Checks recursive extraction when directory member is listed via `--files-from`.
- **Key symbols/config:** list file contains `dir`; `tar xfTv archive list | sort`.
- **Dependencies:** `genfile`, `AT_SORT_PREREQ`.
- **Integration / risks / study:** Regression test for tar 1.27/1.28 bug; protects directory expansion behavior.

### `sources/base-system/tar/tests/T-dir01.at`
- **Purpose:** Ensures trailing slash in `--files-from` entry (`dir/`) is normalized.
- **Key symbols/config:** list contains `dir/`; expects extraction of full subtree.
- **Dependencies:** tar name normalization + extraction traversal.
- **Integration / risks / study:** Prevents mismatch between `dir` and `dir/` in file-list processing.

### `sources/base-system/tar/tests/T-empty.at`
- **Purpose:** Handles empty lines in list file without crash/coredump.
- **Key symbols/config:** `AT_DATA(file-list)` includes blank line; uses `cfvT`.
- **Dependencies:** list reader robustness.
- **Integration / risks / study:** Defensive parsing test; blank-line handling is common in generated lists.

### `sources/base-system/tar/tests/T-mult.at`
- **Purpose:** Validates multiple `-T` options are concatenated in order.
- **Key symbols/config:** `-T F1 -T F2`; expected ordered archive entries.
- **Dependencies:** argument processing state machine.
- **Integration / risks / study:** Prevents later `-T` overriding or dropping earlier lists.

### `sources/base-system/tar/tests/T-nest.at`
- **Purpose:** Tests nested file lists (`-T` directive inside list file).
- **Key symbols/config:** `F1` contains `-T F2`; verifies in-stream expansion order.
- **Dependencies:** recursive list parsing.
- **Integration / risks / study:** Covers list interpreter behavior and ordering semantics.

### `sources/base-system/tar/tests/T-nonl.at`
- **Purpose:** Ensures final non-newline-terminated list entries are still read correctly.
- **Key symbols/config:** empty list, single-line no-LF file, mixed file; two command permutations.
- **Dependencies:** low-level line reader.
- **Integration / risks / study:** Protects against truncation/merge bugs in list concatenation logic.

### `sources/base-system/tar/tests/T-null.at`
- **Purpose:** Behavior when NUL-separated list is passed *without* `--null`.
- **Key symbols/config:** `tr '\n' '\0'`; expects warning about NUL in name.
- **Dependencies:** list parser diagnostics.
- **Integration / risks / study:** Confirms graceful fallback + warning, not silent corruption.

### `sources/base-system/tar/tests/T-null2.at`
- **Purpose:** Confirms `--null` enables verbatim NUL-separated names (including option-like names).
- **Key symbols/config:** entries like `-b`, `--c d`, `:\\.jpg`; `--null -T -`.
- **Dependencies:** option parsing bypass for list entries.
- **Integration / risks / study:** Security-sensitive parsing boundary; prevents misinterpreting filenames as options.

### `sources/base-system/tar/tests/T-rec.at`
- **Purpose:** Detects recursive `-T` include loops and reports failure cleanly.
- **Key symbols/config:** `F1 -> F2 -> F1`; expects warning + exit failure while preserving processed files.
- **Dependencies:** cycle detection in file-list stack.
- **Integration / risks / study:** Prevents infinite recursion / hangs on malformed lists.

### `sources/base-system/tar/tests/T-recurse.at`
- **Purpose:** Tests `--recursion`/`--no-recursion` toggling via command line and `-T` content.
- **Key symbols/config:** two `AT_SETUP` blocks; mixed option locations.
- **Dependencies:** global option state transitions.
- **Integration / risks / study:** Guards subtle precedence rules between inline options and list-sourced options.

### `sources/base-system/tar/tests/T-zfile.at`
- **Purpose:** Empty `-T` file should be no-op regardless of position among valid lists.
- **Key symbols/config:** `-T empty -T valid` and reverse order.
- **Dependencies:** list iterator across empty sources.
- **Integration / risks / study:** Prevents state corruption when list source has zero records.

### `sources/base-system/tar/tests/acls01.at`
- **Purpose:** Basic ACL store/restore roundtrip with `--acls`.
- **Key symbols/config:** `setfacl`, `getfattr`, compare `before`/`after`.
- **Dependencies:** ACL and xattr toolchain prerequisites.
- **Integration / risks / study:** Platform-dependent; verifies metadata fidelity beyond file contents.

### `sources/base-system/tar/tests/acls02.at`
- **Purpose:** ACL roundtrip correctness when using `-C` on create/extract.
- **Key symbols/config:** archives `subdir` from inside `dir`; compares xattrs after restore.
- **Dependencies:** path remapping + ACL persistence.
- **Integration / risks / study:** Ensures directory-change context doesn’t break ACL naming/application.

### `sources/base-system/tar/tests/acls03.at`
- **Purpose:** Matrix test for default ACL interactions (archive with/without ACLs; extract with/without `--acls`; target dirs with/without defaults).
- **Key symbols/config:** `ACL_LISTDIR`, `ACL_ASSERT`, many extraction scenarios.
- **Dependencies:** ACL tools, sorted find/getfacl outputs.
- **Integration / risks / study:** High-value behavioral spec for ACL policy; brittle on systems with ACL output differences.

### `sources/base-system/tar/tests/add-file.at`
- **Purpose:** Regression coverage for `--add-file` behavior, including option-like names and use via `-T`.
- **Key symbols/config:** files `-File`, `foo`, `bar`; three invocation patterns.
- **Dependencies:** positional argument parser.
- **Integration / risks / study:** Protects against “empty archive” and positional-option mishandling regressions.

### `sources/base-system/tar/tests/append.at`
- **Purpose:** Basic append flow (`-r`) appends member and lists correctly.
- **Key symbols/config:** create with `file1`, append `file2`.
- **Dependencies:** archive rewrite/append path.
- **Integration / risks / study:** Baseline sanity test for append subsystem.

### `sources/base-system/tar/tests/append01.at`
- **Purpose:** Append with long names across formats; regression for oldgnu prefix corruption.
- **Key symbols/config:** huge `PREFIX`, formats `oldgnu/ustar/posix/gnu`.
- **Dependencies:** header encode/decode logic.
- **Integration / risks / study:** Critical for compatibility with long-path archives.

### `sources/base-system/tar/tests/append02.at`
- **Purpose:** `create` vs `append` command sequences should produce byte-identical archives.
- **Key symbols/config:** fixed `--mtime=@0`, PAX deterministic options, `cmp archive.1 archive.2`.
- **Dependencies:** deterministic metadata encoding.
- **Integration / risks / study:** Strong invariant for archive reproducibility and format consistency.

### `sources/base-system/tar/tests/append03.at`
- **Purpose:** Name transforms must apply during append too.
- **Key symbols/config:** `--transform 's/file/plik/'`, `--show-transformed-names`.
- **Dependencies:** transform pipeline in append mode.
- **Integration / risks / study:** Prevents mode-specific transform bypass.

### `sources/base-system/tar/tests/append04.at`
- **Purpose:** `--append` with `--verify` should truly append, not rewrite.
- **Key symbols/config:** `cpfW`, then `rpfW`.
- **Dependencies:** verify mode interaction with append code path.
- **Integration / risks / study:** Regression from tar 1.26; data-loss risk if rewrite happens.

### `sources/base-system/tar/tests/append05.at`
- **Purpose:** Appending with changed blocking factors must keep archive readable.
- **Key symbols/config:** create `-b1`, append `-b3`, append `-b5`.
- **Dependencies:** block alignment and EOF handling.
- **Integration / risks / study:** Protects mixed-parameter operational workflows.

### `sources/base-system/tar/tests/atlocal.in`
- **Purpose:** Shell helpers and runtime config injected into testsuite.
- **Key symbols/config:** `PATH` setup, `tarball_prereq`, `decho`, `mkexcltest`, download URLs.
- **Dependencies:** `wget`, `md5sum`, helper binaries.
- **Integration / risks / study:** Shared utility surface; networked full tests depend on this. Weakness: MD5 and external fetch availability.

### `sources/base-system/tar/tests/backup01.at`
- **Purpose:** `--backup` extraction should rename existing files safely.
- **Key symbols/config:** expects `Renaming 'dir1/file1' to 'dir1/file1~'`.
- **Dependencies:** backup/rename path in extractor.
- **Integration / risks / study:** Prevents overwrite races/regressions in backup mode.

### `sources/base-system/tar/tests/capabs_raw01.at`
- **Purpose:** Verify Linux file capabilities preserved through xattr archive/restore.
- **Key symbols/config:** `setcap`, `--xattrs --xattrs-include='*'`, normalized `getcap`.
- **Dependencies:** privileged environment + capabilities tools.
- **Integration / risks / study:** Security metadata fidelity; platform-specific and privilege-gated.

### `sources/base-system/tar/tests/checkseekhole.c`
- **Purpose:** Detect runtime support quality for `SEEK_DATA/SEEK_HOLE`.
- **Key symbols/config:** `check_seek_hole`, exit codes `EX_OK/EX_FAIL/EX_BAD`.
- **Dependencies:** filesystem semantics, `lseek`, sparse behavior.
- **Integration / risks / study:** Feature probe used by tests to conditionally trust sparse-hole logic.

### `sources/base-system/tar/tests/chtype.at`
- **Purpose:** Incremental restore correctness when path type changes (dir↔file).
- **Key symbols/config:** two incremental archives and sequential restore.
- **Dependencies:** listed-incremental delete/replace logic.
- **Integration / risks / study:** Prevents restore failures on real-world churn.

### `sources/base-system/tar/tests/ckmtime.c`
- **Purpose:** Checks whether filesystem mtime is within 1 second of system clock.
- **Key symbols/config:** compares `current_timespec()` vs `fstat` mtime.
- **Dependencies:** gnulib `timespec`/`stat-time` helpers.
- **Integration / risks / study:** Guards timestamp-sensitive tests from flaky FS clock behavior.

### `sources/base-system/tar/tests/comperr.at`
- **Purpose:** Failing compressor command must produce fatal tar failure.
- **Key symbols/config:** `--use-compress-program false`, expect exit `2`.
- **Dependencies:** subprocess error propagation.
- **Integration / risks / study:** Ensures archive integrity assumptions are conservative.

### `sources/base-system/tar/tests/comprec.at`
- **Purpose:** Auto-recognition/extraction of gzip-compressed archive.
- **Key symbols/config:** `cfz`, then extract and `cmp`.
- **Dependencies:** gzip availability.
- **Integration / risks / study:** Baseline compressed-format interoperability.

### `sources/base-system/tar/tests/compress.m4`
- **Purpose:** Macro generator for repeated compression tests across tools/suffixes.
- **Key symbols/config:** `TAR_CHECK_COMPRESS(TOOL,SUF[,SUF2...])`.
- **Dependencies:** Autotest m4 expansion + compressor tool.
- **Integration / risks / study:** DRY infrastructure; wrong macro semantics could invalidate many compression tests at once.

### `sources/base-system/tar/tests/delete01.at`
- **Purpose:** Deleting member after large file should preserve archive structure.
- **Key symbols/config:** stream-delete and file-delete compared with `cmp`.
- **Dependencies:** delete rewrite algorithm.
- **Integration / risks / study:** Protects against block compaction corruption.

### `sources/base-system/tar/tests/delete02.at`
- **Purpose:** Delete operation correctness for stdin-supplied archives.
- **Key symbols/config:** `cat archive | tar ... --delete`.
- **Dependencies:** non-seek input rewrite handling.
- **Integration / risks / study:** Ensures equivalent behavior across input modes.

### `sources/base-system/tar/tests/delete03.at`
- **Purpose:** Delete long-name member reliably.
- **Key symbols/config:** long prefix macro and deletion of specific index.
- **Dependencies:** long-name matching in delete path.
- **Integration / risks / study:** Prevents accidental wrong-member deletion with long names.

### `sources/base-system/tar/tests/delete04.at`
- **Purpose:** Deleting large last member must not damage earlier members.
- **Key symbols/config:** varied file sizes, delete `file10`.
- **Dependencies:** EOF/trailer rewrite.
- **Integration / risks / study:** Protects archive tail operations.

### `sources/base-system/tar/tests/delete05.at`
- **Purpose:** Deleting non-existent member should fail without truncating archive.
- **Key symbols/config:** expects “Not found in archive” and existing members intact.
- **Dependencies:** error path safety.
- **Integration / risks / study:** Important for operational safety on mistaken delete requests.

### `sources/base-system/tar/tests/delete06.at`
- **Purpose:** Truncated archive delete should detect EOF and fail (no infinite loop).
- **Key symbols/config:** format-specific truncation sizes; expects exit `2`.
- **Dependencies:** delete loop termination logic.
- **Integration / risks / study:** Stability/security regression guard (dead-loop avoidance).

### `sources/base-system/tar/tests/difflink.at`
- **Purpose:** `tar -d` detects hardlink-vs-symlink mismatch.
- **Key symbols/config:** archive has hardlink `a/z`; FS changed to symlink.
- **Dependencies:** diff/link-type comparison.
- **Integration / risks / study:** Verifies metadata diff precision, not just content diff.

### `sources/base-system/tar/tests/dirrem01.at`
- **Purpose:** Incremental create when nested directory disappears should exit with differs (`1`), not fatal (`2`), for non-explicit paths.
- **Key symbols/config:** checkpoint-triggered unlink, warning expectations.
- **Dependencies:** incremental scanner + exit-code policy.
- **Integration / risks / study:** Aligns directory disappearance semantics with file disappearance semantics.

### `sources/base-system/tar/tests/dirrem02.at`
- **Purpose:** Explicitly named disappearing directory remains fatal (`2`).
- **Key symbols/config:** includes `dir/sub` on command line.
- **Dependencies:** name-explicitness tracking.
- **Integration / risks / study:** Distinguishes benign races from hard user-request failures.

### `sources/base-system/tar/tests/exclude.at`
- **Purpose:** End-to-end matrix for `exclude-caches*` and `exclude-tag*` families.
- **Key symbols/config:** CACHEDIR.TAG semantics and tagfile behavior across three variants each.
- **Dependencies:** exclude engine + warning diagnostics.
- **Integration / risks / study:** Core behavioral contract for cache/tag exclusion semantics.

### `sources/base-system/tar/tests/exclude01.at`
- **Purpose:** Wildcard and `--(no-)wildcards` toggle behavior for exclude and member matching.
- **Key symbols/config:** literal `*` filenames plus pattern matching checks.
- **Dependencies:** fnmatch mode flags.
- **Integration / risks / study:** Prevents confusing wildcard/literal regressions.

### `sources/base-system/tar/tests/exclude02.at`
- **Purpose:** Tests anchored vs non-anchored matching for exclude/list operations.
- **Key symbols/config:** `--anchored`, `--no-anchored`, selective listing.
- **Dependencies:** name matching normalization.
- **Integration / risks / study:** Important for predictable scope of patterns.

### `sources/base-system/tar/tests/exclude03.at`
- **Purpose:** Validates `--wildcards-match-slash` toggles.
- **Key symbols/config:** cross-directory patterns like `testdir*f*1`.
- **Dependencies:** slash-sensitive wildcard engine.
- **Integration / risks / study:** Prevents over/under-exclusion across directory boundaries.

### `sources/base-system/tar/tests/exclude04.at`
- **Purpose:** Case-insensitive matching toggle for exclude and list operations.
- **Key symbols/config:** `--ignore-case` and `--no-ignore-case`.
- **Dependencies:** matcher casefold behavior.
- **Integration / risks / study:** Cross-platform consistency for case-sensitive filesystems.

### `sources/base-system/tar/tests/exclude05.at`
- **Purpose:** Performance/correctness with huge exclude-from list.
- **Key symbols/config:** million-scale generated patterns.
- **Dependencies:** exclude list data structure scalability.
- **Integration / risks / study:** Detects algorithmic slowdowns or memory/pathological behavior.

### `sources/base-system/tar/tests/exclude06.at`
- **Purpose:** Excluding long-path members from PAX archives.
- **Key symbols/config:** deep `test_base_dir`, `--exclude='*.txt'`.
- **Dependencies:** long name + pattern matching on extract.
- **Integration / risks / study:** Regression for >100-char path handling in exclusions.

### `sources/base-system/tar/tests/exclude07.at`
- **Purpose:** `--exclude-backups` should drop backup-style filenames.
- **Key symbols/config:** tests `file~`, `. #file`, `#file#`.
- **Dependencies:** built-in backup pattern set.
- **Integration / risks / study:** Ensures expected editor/backup noise suppression.

### `sources/base-system/tar/tests/exclude08.at`
- **Purpose:** Baseline `--exclude-tag` semantics without incremental mode.
- **Key symbols/config:** helper `mkexcltest`, keep dir+tag, exclude contents.
- **Dependencies:** shared helper from `atlocal`.
- **Integration / risks / study:** Reference case for exclude08–16 series.

### `sources/base-system/tar/tests/exclude09.at`
- **Purpose:** Same as exclude08 but with `--listed-incremental`.
- **Key symbols/config:** `--listed=snar`, includes “Directory is new” diagnostics.
- **Dependencies:** incremental + exclude-tag interaction.
- **Integration / risks / study:** Guards historical long-standing interaction bug.

### `sources/base-system/tar/tests/exclude10.at`
- **Purpose:** Incremental level-1 behavior when tag appears after level-0 (exclude-tag variant).
- **Key symbols/config:** `snar-0` → `snar-1`; level deltas.
- **Dependencies:** snapshot diff logic.
- **Integration / risks / study:** Ensures previously tracked files are dropped correctly.

### `sources/base-system/tar/tests/exclude11.at`
- **Purpose:** Baseline `--exclude-tag-under` semantics.
- **Key symbols/config:** keep dir, drop tag and subtree contents.
- **Dependencies:** tag handler mode selection.
- **Integration / risks / study:** Distinguishes `-tag` vs `-tag-under` behavior.

### `sources/base-system/tar/tests/exclude12.at`
- **Purpose:** `--exclude-tag-under` under listed-incremental mode.
- **Key symbols/config:** `--listed=snar` + expected diagnostics.
- **Dependencies:** incremental integration.
- **Integration / risks / study:** Protects consistency with non-incremental semantics.

### `sources/base-system/tar/tests/exclude13.at`
- **Purpose:** Level-1 incremental behavior for `--exclude-tag-under` when tag is newly added.
- **Key symbols/config:** level 0/1 archive comparison.
- **Dependencies:** snapshot filtering.
- **Integration / risks / study:** Ensures tag file itself is omitted in incremental pass.

### `sources/base-system/tar/tests/exclude14.at`
- **Purpose:** Baseline `--exclude-tag-all` semantics (drop whole tagged directory).
- **Key symbols/config:** expects only top-level unaffected content.
- **Dependencies:** directory-level exclusion action.
- **Integration / risks / study:** Strongest tag exclusion mode correctness.

### `sources/base-system/tar/tests/exclude15.at`
- **Purpose:** `--exclude-tag-all` with listed-incremental.
- **Key symbols/config:** `--listed=snar`; directory-new diagnostics.
- **Dependencies:** incremental + full-dir exclusion.
- **Integration / risks / study:** Prevents reintroduction of inconsistent behavior.

### `sources/base-system/tar/tests/exclude16.at`
- **Purpose:** Level-1 incremental update semantics for `--exclude-tag-all`.
- **Key symbols/config:** tag added post level-0; level-1 should include only parent.
- **Dependencies:** snapshot reconciliation.
- **Integration / risks / study:** Ensures prior subtree entries are effectively suppressed.

### `sources/base-system/tar/tests/exclude17.at`
- **Purpose:** Regression for memory allocation path in `--exclude-vcs-ignores`.
- **Key symbols/config:** `.cvsignore` with `*.o`.
- **Dependencies:** VCS ignore parser.
- **Integration / risks / study:** Small but important robustness test (likely crash/mem misuse history).

### `sources/base-system/tar/tests/exclude18.at`
- **Purpose:** `--exclude-vcs` should affect extract/list/diff consistently.
- **Key symbols/config:** `.git`, `.svn`, `.gitignore`, non-VCS files.
- **Dependencies:** VCS name classifier across subcommands.
- **Integration / risks / study:** Behavior consistency across operation modes.

### `sources/base-system/tar/tests/exclude19.at`
- **Purpose:** Tests `--exclude-ignore` (non-recursive ignore file semantics).
- **Key symbols/config:** ignorefile in `dir`; `*.ext`.
- **Dependencies:** ignore-file parsing scope.
- **Integration / risks / study:** Newer option coverage; protects expected directory-local behavior.

### `sources/base-system/tar/tests/exclude20.at`
- **Purpose:** Tests `--exclude-ignore-recursive`.
- **Key symbols/config:** same setup as exclude19; recursive propagation expected.
- **Dependencies:** recursive ignore inheritance.
- **Integration / risks / study:** Differentiates recursive vs non-recursive ignore policy.

### `sources/base-system/tar/tests/extrac01.at`
- **Purpose:** Extracting over existing directory should not emit failure diagnostics.
- **Key symbols/config:** create/extract same directory.
- **Dependencies:** directory overwrite handling.
- **Integration / risks / study:** Baseline extraction idempotency.

### `sources/base-system/tar/tests/extrac02.at`
- **Purpose:** Extracting symlink over existing file.
- **Key symbols/config:** fallback hardlink if symlink unavailable.
- **Dependencies:** symlink support on host.
- **Integration / risks / study:** Cross-platform nuances; ensures replacement behavior.

### `sources/base-system/tar/tests/extrac03.at`
- **Purpose:** Prevent extraction loops for `..` path components.
- **Key symbols/config:** `-P` with `directory/../directory`.
- **Dependencies:** pathname canonicalization and loop control.
- **Integration / risks / study:** Path traversal safety/stability.

### `sources/base-system/tar/tests/extrac04.at`
- **Purpose:** fnmatch + exclude behavior during listing.
- **Key symbols/config:** multiple exclude patterns with nested dirs.
- **Dependencies:** libc fnmatch behavior tolerance.
- **Integration / risks / study:** Historical libc-compat regression coverage.

### `sources/base-system/tar/tests/extrac05.at`
- **Purpose:** Selective extraction from PAX archive with sparse file present.
- **Key symbols/config:** list file selects subset.
- **Dependencies:** sparse/PAX header skipping logic.
- **Integration / risks / study:** Prevents misclassification of non-selected members as sparse stream fragments.

### `sources/base-system/tar/tests/extrac06.at`
- **Purpose:** Directory mode restore should respect umask and remain stable across repeated extracts.
- **Key symbols/config:** forced `umask 022`, `--no-same-permissions`.
- **Dependencies:** delayed dir metadata restore.
- **Integration / risks / study:** Protects against mode toggling bug.

### `sources/base-system/tar/tests/extrac07.at`
- **Purpose:** Extract symlink in read-only directory.
- **Key symbols/config:** unprivileged prereq, prepare/create/extract sequence.
- **Dependencies:** symlink extraction and permission handling.
- **Integration / risks / study:** Regression for tar 1.16 behavior.

### `sources/base-system/tar/tests/extrac08.at`
- **Purpose:** Restore permissions on existing directory during extract.
- **Key symbols/config:** change `dir` mode 755→700 then extract, expect 755.
- **Dependencies:** directory metadata application.
- **Integration / risks / study:** Complements backup-related extraction regressions.

### `sources/base-system/tar/tests/extrac09.at`
- **Purpose:** Extract should succeed even if `.`/`..` unreadable (xgetcwd edge case).
- **Key symbols/config:** temporary `chmod a-r . ..`.
- **Dependencies:** cwd resolution fallback paths.
- **Integration / risks / study:** Portability edge case; may AT_SKIP on platforms where repro differs.

### `sources/base-system/tar/tests/extrac10.at`
- **Purpose:** Delayed metadata restore must honor `-C` context active at extraction time.
- **Key symbols/config:** `-C x d -C y e`.
- **Dependencies:** deferred stat queue path bookkeeping.
- **Integration / risks / study:** Prevents metadata being applied to wrong target directory.

### `sources/base-system/tar/tests/extrac11.at`
- **Purpose:** Tar behavior under low file-descriptor limits.
- **Key symbols/config:** `ulimit -n` scenarios 100, 4, 10.
- **Dependencies:** descriptor lifecycle management.
- **Integration / risks / study:** Resource-starvation robustness and predictable failure threshold.

### `sources/base-system/tar/tests/extrac12.at`
- **Purpose:** Ensure extraction of `.` applies directory permissions last.
- **Key symbols/config:** archive includes `.` and files with `--no-recursion`.
- **Dependencies:** extraction ordering and delayed chmod.
- **Integration / risks / study:** Avoids premature permission tightening during extraction.

### `sources/base-system/tar/tests/extrac13.at`
- **Purpose:** Symlink overwrite semantics with/without `--overwrite` and `-h`.
- **Key symbols/config:** `dst1/dst2/dst3` cases.
- **Dependencies:** link-follow policy during extract.
- **Integration / risks / study:** Clarifies default safety model vs dereference behavior.

### `sources/base-system/tar/tests/extrac14.at`
- **Purpose:** `-C` destination may itself be symlink; extraction should follow it.
- **Key symbols/config:** `symlink -> dest`.
- **Dependencies:** `-C` path resolution.
- **Integration / risks / study:** Ensures expected Unix path semantics.

### `sources/base-system/tar/tests/extrac15.at`
- **Purpose:** Diagnostic quality when parent mkdir fails.
- **Key symbols/config:** non-writable `dest/a`; expects specific errors and failure.
- **Dependencies:** mkdir/open error propagation.
- **Integration / risks / study:** User-facing reliability of error messages.

### `sources/base-system/tar/tests/extrac16.at`
- **Purpose:** Extract empty directory hierarchy with `-C`.
- **Key symbols/config:** archive from `src/a`; extract to `dest`.
- **Dependencies:** directory creation order.
- **Integration / risks / study:** Basic regression coverage for empty dirs.

### `sources/base-system/tar/tests/extrac17.at`
- **Purpose:** Matching should run before transformation (`--strip-components` scenario).
- **Key symbols/config:** extract only `dir/subdir1/` with strip.
- **Dependencies:** name-match and transform pipeline order.
- **Integration / risks / study:** Prevents transformed-name matching regressions.

### `sources/base-system/tar/tests/extrac18.at`
- **Purpose:** `--keep-old-files` should error on existing files and exit 2.
- **Key symbols/config:** preserve old `a`, missing `b`; check status and contents.
- **Dependencies:** overwrite policy and status code contract.
- **Integration / risks / study:** Guards against silent skips in broken versions.

### `sources/base-system/tar/tests/extrac19.at`
- **Purpose:** `--skip-old-files` should skip existing entries without error.
- **Key symbols/config:** same setup as extrac18; expect status 0.
- **Dependencies:** old-file policy distinction.
- **Integration / risks / study:** Confirms non-fatal alternative semantics.

### `sources/base-system/tar/tests/extrac20.at`
- **Purpose:** Complex `--keep-directory-symlink` behavior matrix (normal vs `-C`, collisions).
- **Key symbols/config:** `prep/clean/file_spec` helpers, three archive rounds.
- **Dependencies:** symlink-to-dir conflict resolution.
- **Integration / risks / study:** High-value safety test for symlink overwrite vulnerabilities.

### `sources/base-system/tar/tests/extrac21.at`
- **Purpose:** `--delay-directory-restore` should not restore permissions too early before symlink placeholders resolve.
- **Key symbols/config:** read-only `a/b`, crafted member order.
- **Dependencies:** delayed stat ordering.
- **Integration / risks / study:** Prevents extraction failures in restrictive perms.

### `sources/base-system/tar/tests/extrac22.at`
- **Purpose:** Delayed directory restore with reversed member ordering.
- **Key symbols/config:** explicit filelist order; `--no-recursion`.
- **Dependencies:** placeholder unlink/replace sequence.
- **Integration / risks / study:** Regression for <=1.32 on non-standard archive ordering.

### `sources/base-system/tar/tests/extrac23.at`
- **Purpose:** `--no-overwrite-dir` should preserve metadata even for empty dirs.
- **Key symbols/config:** mode 755 archived, changed to 777 before extract, must stay 777.
- **Dependencies:** no-overwrite-dir metadata suppression logic.
- **Integration / risks / study:** Correctness for edge case where directory has no children.

### `sources/base-system/tar/tests/extrac24.at`
- **Purpose:** `--to-stdout` should extract only regular file content, not create directories/files.
- **Key symbols/config:** expects `TEXT` output and missing dir check failure path.
- **Dependencies:** extraction-to-stdout dispatch.
- **Integration / risks / study:** Prevents unintended filesystem writes in stream mode.

### `sources/base-system/tar/tests/extrac25.at`
- **Purpose:** Extraction over dangling symlink parent should fail with clear errors.
- **Key symbols/config:** `subdir -> does_not_exist`.
- **Dependencies:** parent path validation.
- **Integration / risks / study:** Important for path safety and predictable failure.

### `sources/base-system/tar/tests/extrac26.at`
- **Purpose:** Stress test large directory tree extraction with delayed restore and timeout.
- **Key symbols/config:** 90k dirs (`300x300`), `timeout 60`.
- **Dependencies:** performance/scalability of delayed metadata queue.
- **Integration / risks / study:** Detects pathological complexity or hangs.

### `sources/base-system/tar/tests/extrac27.at`
- **Purpose:** No spurious “Unexpected inconsistency…” with `--keep-newer-files` on `.` extraction.
- **Key symbols/config:** archive from `-C dir .`.
- **Dependencies:** current-directory member handling.
- **Integration / risks / study:** Recent regression guard (tar 1.35).

### `sources/base-system/tar/tests/extrac28.at`
- **Purpose:** `--skip-old-files` should still restore directory mode for intermediate-created dirs.
- **Key symbols/config:** inverted member ordering via append.
- **Dependencies:** skip-old-files + delayed dir restore interaction.
- **Integration / risks / study:** Prevents metadata loss in mixed member-order archives.

### `sources/base-system/tar/tests/extrac29.at`
- **Purpose:** Multiple requested members must all be tracked as matched.
- **Key symbols/config:** extract `dir dir/a1 dir/b1`.
- **Dependencies:** matched-name bookkeeping.
- **Integration / risks / study:** Avoids spurious “Not found in archive” diagnostics.

### `sources/base-system/tar/tests/extrac30.at`
- **Purpose:** `--no-overwrite-dir` must never relax unwritable directory permissions.
- **Key symbols/config:** dir mode 555; expect file extract failure, dir mode unchanged.
- **Dependencies:** temporary chmod avoidance.
- **Integration / risks / study:** Security-sensitive permission integrity check.

### `sources/base-system/tar/tests/extrac31.at`
- **Purpose:** Defend against untrusted incremental extraction escaping target via symlink tricks.
- **Key symbols/config:** crafted symlink graph; verify `victimdir` unchanged.
- **Dependencies:** cross-device/link safety checks.
- **Integration / risks / study:** High-security test for path traversal/link-follow hardening.

### `sources/base-system/tar/tests/extrac32.at`
- **Purpose:** File-injection regression test using embedded compressed archive payload.
- **Key symbols/config:** base64+xz decode, then list/extract expected benign entries.
- **Dependencies:** `base64`, `xz`.
- **Integration / risks / study:** Security-focused artifact-based repro; validates extraction guardrails.

### `sources/base-system/tar/tests/filerem01.at`
- **Purpose:** Vanishing non-explicit file during incremental create should exit `1` (differs), not `2`.
- **Key symbols/config:** checkpoint-triggered unlink.
- **Dependencies:** incremental race handling.
- **Integration / risks / study:** Defines exit-code semantics for transient read races.

### `sources/base-system/tar/tests/filerem02.at`
- **Purpose:** If explicitly named path disappears, incremental create remains fatal (`2`).
- **Key symbols/config:** explicit `dir2` removed mid-run.
- **Dependencies:** explicit name error policy.
- **Integration / risks / study:** Distinguishes user-request guarantee from best-effort traversal.

### `sources/base-system/tar/tests/filerem03.at`
- **Purpose:** `--ignore-failed-read` should convert disappearing-file case to exit `0`.
- **Key symbols/config:** same race as filerem01 with ignore option.
- **Dependencies:** warning downgrade path.
- **Integration / risks / study:** Confirms operator override semantics.

### `sources/base-system/tar/tests/grow.at`
- **Purpose:** Growing file during create should trigger differs exit (`1`).
- **Key symbols/config:** checkpoint append to `foo` during archiving.
- **Dependencies:** changed-file detection.
- **Integration / risks / study:** Protects integrity signaling for mutable files.

### `sources/base-system/tar/tests/gzip.at`
- **Purpose:** Tar must detect gzip child failure and fail.
- **Key symbols/config:** `tar xfvz /dev/null`.
- **Dependencies:** child status propagation.
- **Integration / risks / study:** Ensures decompressor failure not treated as success.

### `sources/base-system/tar/tests/ignfail.at`
- **Purpose:** Validates `--ignore-failed-read` for unreadable files/directories.
- **Key symbols/config:** chmod 000 permutations, expected status 2 vs 0.
- **Dependencies:** permission error classification.
- **Integration / risks / study:** Operational reliability when partial reads are acceptable.

### `sources/base-system/tar/tests/incr01.at`
- **Purpose:** Incremental restore with dangling symlink deletion handling.
- **Key symbols/config:** level 0/1 with removed symlink; expects deletion notice.
- **Dependencies:** listed incremental delete logic.
- **Integration / risks / study:** Ensures stale link cleanup correctness.

### `sources/base-system/tar/tests/incr02.at`
- **Purpose:** Restoring directory timestamp correctness in directory-first incremental ordering.
- **Key symbols/config:** capture `mtime`, restore, compare.
- **Dependencies:** delayed metadata application around child extraction.
- **Integration / risks / study:** Prevents timestamp clobber by later file extraction.

### `sources/base-system/tar/tests/incr03.at`
- **Purpose:** Renaming file in directory should not force full directory dump in incremental pass.
- **Key symbols/config:** `x->z`, compare archive contents and restore outcomes.
- **Dependencies:** directory content diffing algorithm.
- **Integration / risks / study:** Efficiency + correctness for rename-heavy workloads.

### `sources/base-system/tar/tests/incr04.at`
- **Purpose:** Stress incremental internal directory-content initialization (`icontents`) with many long filenames.
- **Key symbols/config:** 142 generated files + directory rename.
- **Dependencies:** in-memory incremental directory structures.
- **Integration / risks / study:** Regression for uninitialized-struct crash behavior.

### `sources/base-system/tar/tests/incr05.at`
- **Purpose:** Incremental dump behavior with `-C`.
- **Key symbols/config:** level 0 then add `file3` for level 1.
- **Dependencies:** snapshot path normalization under changed cwd.
- **Integration / risks / study:** Ensures incremental delta detection in shifted contexts.

### `sources/base-system/tar/tests/incr06.at`
- **Purpose:** Incremental dumps with nested dirs and varied argument order (`. sub` vs `sub .`).
- **Key symbols/config:** parallel snapshot dbs `db.1/db.2`.
- **Dependencies:** dedup/ordering in incremental traversal.
- **Integration / risks / study:** Guards against duplicate or missing entries from overlapping roots.

### `sources/base-system/tar/tests/incr07.at`
- **Purpose:** Incremental extraction with `-C` and purge logic correctness.
- **Key symbols/config:** multi-level create/extract, deletion of removed files/dirs.
- **Dependencies:** `try_purge_directory`, path handling after chdir.
- **Integration / risks / study:** Regression around cwd-insensitive savedir usage.

### `sources/base-system/tar/tests/incr08.at`
- **Purpose:** Filename normalization with mixed absolute and `-C` relative paths in listed-incremental mode.
- **Key symbols/config:** `AT_TAR_WITH_HOOK`, path redaction to `ABSPATH`.
- **Dependencies:** canonical-name hashing/comparison.
- **Integration / risks / study:** Prevents hash key collisions and directory confusion.

### `sources/base-system/tar/tests/incr09.at`
- **Purpose:** Alternating `-C` with absolute path in incremental create should canonicalize correctly.
- **Key symbols/config:** sequence `-C foo . -C $PWD middle -C bar .`.
- **Dependencies:** canonicalization state across option changes.
- **Integration / risks / study:** Guards subtle caname carry-over bugs.

### `sources/base-system/tar/tests/incr10.at`
- **Purpose:** Extracting concatenated incremental archives with deletions should avoid spurious metadata errors.
- **Key symbols/config:** `tar -A` concatenation then extract.
- **Dependencies:** concatenated incremental stream parser.
- **Integration / risks / study:** Real-world backup chain restore reliability.

### `sources/base-system/tar/tests/incr11.at`
- **Purpose:** Same concatenation scenario as incr10 but for directory renames.
- **Key symbols/config:** `dir -> dir2`, concat, extract, verify final tree.
- **Dependencies:** rename records across archive boundaries.
- **Integration / risks / study:** Ensures rename replay consistency.

### `sources/base-system/tar/tests/incremental.at`
- **Purpose:** Baseline listed-incremental behavior and timestamp race mitigation.
- **Key symbols/config:** sleeps and repeated backups, file update.
- **Dependencies:** filesystem timestamp resolution.
- **Integration / risks / study:** Foundational test for incremental semantics.

### `sources/base-system/tar/tests/indexfile.at`
- **Purpose:** `--index-file` should write listing there while archive data goes to stdout.
- **Key symbols/config:** `-f - --index-file=idx > archive`.
- **Dependencies:** output stream routing.
- **Integration / risks / study:** Prevents stream mix-ups in pipeline use.

### `sources/base-system/tar/tests/label01.at`
- **Purpose:** Single-volume label creation/listing.
- **Key symbols/config:** `--label=Test`; list includes label line.
- **Dependencies:** label header support across formats.
- **Integration / risks / study:** Baseline label metadata presence.

### `sources/base-system/tar/tests/label02.at`
- **Purpose:** Multi-volume label behavior.
- **Key symbols/config:** `-cM -L10` with multiple `-f`; expect `Test Volume 1`.
- **Dependencies:** multivolume label handling.
- **Integration / risks / study:** Ensures label continuity across tapes/files.

### `sources/base-system/tar/tests/label03.at`
- **Purpose:** `--test-label` behavior matrix (display, match, mismatch, verbose, wildcards).
- **Key symbols/config:** checks exit statuses and diagnostics.
- **Dependencies:** label matcher and command mode logic.
- **Integration / risks / study:** Defines CLI contract for label verification workflows.

### `sources/base-system/tar/tests/label04.at`
- **Purpose:** `--label` enforcement on non-create operations (update labeled archive).
- **Key symbols/config:** wrong label should hard-fail; right label should pass.
- **Dependencies:** label check on append path.
- **Integration / risks / study:** Prevents accidental writes to wrong media volume.

### `sources/base-system/tar/tests/label05.at`
- **Purpose:** Same as label04 for unlabeled archive.
- **Key symbols/config:** unlabeled archive + labeled update should fail.
- **Dependencies:** unlabeled/labeled mismatch detection.
- **Integration / risks / study:** Guards implicit labeling assumptions.

### `sources/base-system/tar/tests/link01.at`
- **Purpose:** Extraction resilience when same high-link-count file appears multiple times.
- **Key symbols/config:** archive same file twice, then extract.
- **Dependencies:** hardlink reconstruction logic.
- **Integration / risks / study:** Prevents self-link attempts and accidental deletion.

### `sources/base-system/tar/tests/link02.at`
- **Purpose:** Preserve hardlink relationships when using `--remove-files`.
- **Key symbols/config:** four hardlinks, verify links point to first.
- **Dependencies:** inode/link tracking during create+remove.
- **Integration / risks / study:** Data integrity with cleanup workflows.

### `sources/base-system/tar/tests/link03.at`
- **Purpose:** `-l` warning semantics with `--remove-files` and partial link set.
- **Key symbols/config:** expects “Missing links to 'file1'”.
- **Dependencies:** hardlink completeness checks.
- **Integration / risks / study:** Confirms warning behavior without breaking valid archive content.

### `sources/base-system/tar/tests/link04.at`
- **Purpose:** Multiple occurrences of same file when link count is 1 (direct and via symlink traversal).
- **Key symbols/config:** `tar cf archive dir dir`, `tar chf archive dir`.
- **Dependencies:** duplicate-member linkification rules.
- **Integration / risks / study:** Prevents incorrect dedup/link decisions.

### `sources/base-system/tar/tests/listed01.at`
- **Purpose:** Listed-incremental for wildcarded individual files.
- **Key symbols/config:** `directory/file*`, two archive levels.
- **Dependencies:** snapshot bookkeeping for non-directory roots.
- **Integration / risks / study:** Ensures file-level incremental behavior works.

### `sources/base-system/tar/tests/listed02.at`
- **Purpose:** Complex listed-incremental scenario with file deletions, moves, and dir rename.
- **Key symbols/config:** create base/incremental then restore both.
- **Dependencies:** rename detection and deletion replay.
- **Integration / risks / study:** High-fidelity real-world incremental lifecycle test.

### `sources/base-system/tar/tests/listed03.at`
- **Purpose:** Incremental dump from unreadable-parent cwd context.
- **Key symbols/config:** unprivileged prereq; handles platform-specific getcwd failure skip.
- **Dependencies:** cwd error tolerance in listed mode.
- **Integration / risks / study:** Robustness for restrictive permission environments.

### `sources/base-system/tar/tests/listed04.at`
- **Purpose:** `--listed-incremental` with `--one-file-system` should still archive members correctly.
- **Key symbols/config:** single run create + list.
- **Dependencies:** filesystem-boundary filter + incremental bookkeeping.
- **Integration / risks / study:** Prevents option interaction regressions.

### `sources/base-system/tar/tests/listed05.at`
- **Purpose:** Incremental handling when a previously normal directory becomes a mount point.
- **Key symbols/config:** Linux root-only remount workflow with `ramfs`.
- **Dependencies:** privileged mount operations.
- **Integration / risks / study:** FS boundary transitions are operationally common; high-risk if broken.

### `sources/base-system/tar/tests/long01.at`
- **Purpose:** Long GNU-format filename length divisible by 512 should not consume extra data block.
- **Key symbols/config:** constructed deep path + trailing `endfile`.
- **Dependencies:** long-name extension reader.
- **Integration / risks / study:** Guards block alignment parsing bug.

### `sources/base-system/tar/tests/longv7.at`
- **Purpose:** V7 format must reject names >99 chars.
- **Key symbols/config:** long dir/file names, expected warning/failure.
- **Dependencies:** V7 header constraints.
- **Integration / risks / study:** Compatibility/validation boundary test.

### `sources/base-system/tar/tests/lustar01.at`
- **Purpose:** USTAR unsplittable long filename should fail cleanly.
- **Key symbols/config:** `LONGNAME`, expected “cannot be split”.
- **Dependencies:** ustar name/prefix splitter.
- **Integration / risks / study:** Prevents malformed ustar output.

### `sources/base-system/tar/tests/lustar02.at`
- **Purpose:** USTAR unsplittable long path should fail.
- **Key symbols/config:** boundary-length prefix/path macros.
- **Dependencies:** path split constraints.
- **Integration / risks / study:** Similar to lustar01 but directory path case.

### `sources/base-system/tar/tests/lustar03.at`
- **Purpose:** USTAR should succeed when long path *is* splittable.
- **Key symbols/config:** `DIR_155/NAME`, list verification.
- **Dependencies:** splitter positive path.
- **Integration / risks / study:** Complements failure cases to define exact boundary behavior.

### `sources/base-system/tar/tests/map.at`
- **Purpose:** Verify `--owner-map`/`--group-map` and fallback owner/group overrides.
- **Key symbols/config:** regex-style map entries, numeric/non-numeric listing checks.
- **Dependencies:** uid/gid mapping parser + tar header owner fields.
- **Integration / risks / study:** Important for reproducible archives and ownership rewriting.

### `sources/base-system/tar/tests/multiv01.at`
- **Purpose:** Multi-volume create/extract where second volume is piped (`-f -`) during extraction.
- **Key symbols/config:** tune `TAPE_LENGTH`; compare extracted files.
- **Dependencies:** multivolume continuation + full-record reads.
- **Integration / risks / study:** Complex streaming scenario coverage.

### `sources/base-system/tar/tests/multiv02.at`
- **Purpose:** Skipping straddling member across volume boundary.
- **Key symbols/config:** large members split across A/B/C volumes.
- **Dependencies:** member continuation skip logic.
- **Integration / risks / study:** Prevents desync when selecting subset from MV archive.

### `sources/base-system/tar/tests/multiv03.at`
- **Purpose:** MV handling for very long filenames; warning + successful extraction.
- **Key symbols/config:** 100-char and 101-char names, expected diagnostics.
- **Dependencies:** continuation header name truncation/reconciliation.
- **Integration / risks / study:** Ensures degraded-but-safe behavior for boundary names.

### `sources/base-system/tar/tests/multiv04.at`
- **Purpose:** Directory member split across volume in incremental MV archive should still list/read.
- **Key symbols/config:** large generated filename set; `-L 16`.
- **Dependencies:** MV parser with incremental directory entries.
- **Integration / risks / study:** Rare but hard parser case.

### `sources/base-system/tar/tests/multiv05.at`
- **Purpose:** Recovery after out-of-sync volume ordering in extraction prompts.
- **Key symbols/config:** supply wrong then correct volume order; compare restored files.
- **Dependencies:** volume retry/reselection logic.
- **Integration / risks / study:** Operational recovery robustness.

### `sources/base-system/tar/tests/multiv06.at`
- **Purpose:** Volume size equals record size edge case.
- **Key symbols/config:** `-L10 -b20`; create and list.
- **Dependencies:** buffer swap/flush size accounting.
- **Integration / risks / study:** Regression for boundary arithmetic bug.

### `sources/base-system/tar/tests/multiv07.at`
- **Purpose:** Read MV archives where POSIX extended header and file header split across volumes.
- **Key symbols/config:** downloaded known tarballs via `AT_TARBALL_PREREQ`.
- **Dependencies:** external test data + MV/PAX parser.
- **Integration / risks / study:** Validates non-ideal but encountered archive structure.

### `sources/base-system/tar/tests/multiv08.at`
- **Purpose:** Ensure continuation headers are created (not silently skipped).
- **Key symbols/config:** crafted file sizes around half-block boundaries.
- **Dependencies:** MV writer header emission.
- **Integration / risks / study:** Prevents unreadable/ambiguous continuation streams.

### `sources/base-system/tar/tests/multiv09.at`
- **Purpose:** Prevent segfault on bad “next volume” during extract with 100-char names.
- **Key symbols/config:** scripted interactive response (`y`, `q`), expect failure not crash.
- **Dependencies:** volume prompt/error path.
- **Integration / risks / study:** Stability/security hardening under operator interruption.

### `sources/base-system/tar/tests/multiv10.at`
- **Purpose:** Correct GNUFileParts offset accounting when member starts at volume boundary in POSIX MV archives.
- **Key symbols/config:** multiple volumes, verbose output should hide GNUFileParts.
- **Dependencies:** bufmap calculations and header display filters.
- **Integration / risks / study:** Protects extraction correctness + UX cleanliness.

### `sources/base-system/tar/tests/numeric.at`
- **Purpose:** `--numeric-owner` behavior across create/list/diff/extract.
- **Key symbols/config:** `TESTOP` macro, uid/gid/user/group comparisons via `awk`.
- **Dependencies:** id command and ownership metadata.
- **Integration / risks / study:** Confirms option affects display/interpretation consistently.

### `sources/base-system/tar/tests/old.at`
- **Purpose:** Legacy `-o` archive behavior with directories.
- **Key symbols/config:** `tar cfvo archive directory`.
- **Dependencies:** old-option compatibility path.
- **Integration / risks / study:** Keeps backward-compatible CLI behavior tested.

### `sources/base-system/tar/tests/onetop01.at`
- **Purpose:** Basic `--one-top-level` extraction layout.
- **Key symbols/config:** archive with `a` and `c`; extraction under generated top dir.
- **Dependencies:** top-level wrapping logic.
- **Integration / risks / study:** Ensures safe unpack default namespace.

### `sources/base-system/tar/tests/onetop02.at`
- **Purpose:** `--one-top-level` with `--show-transformed` verbose output.
- **Key symbols/config:** verifies transformed names and resulting tree.
- **Dependencies:** transform display pipeline.
- **Integration / risks / study:** Confirms user-visible path reporting.

### `sources/base-system/tar/tests/onetop03.at`
- **Purpose:** `--one-top-level` interaction with explicit `--transform`.
- **Key symbols/config:** `s/c/d/` transformation.
- **Dependencies:** ordering of wrap + transform.
- **Integration / risks / study:** Prevents conflicting path-rewrite behaviors.

### `sources/base-system/tar/tests/onetop04.at`
- **Purpose:** Listing mode (`-t`) with one-top-level + transform + show-transformed.
- **Key symbols/config:** sorted listing expectation.
- **Dependencies:** list-time transformation semantics.
- **Integration / risks / study:** Ensures consistency between list and extract naming.

### `sources/base-system/tar/tests/onetop05.at`
- **Purpose:** `--one-top-level` must not apply archive `./` metadata to cwd/`-C` target directory.
- **Key symbols/config:** checks modes for CWD, destination dir, and generated top dir.
- **Dependencies:** delayed stat target resolution.
- **Integration / risks / study:** Important permission-safety regression test.

### `sources/base-system/tar/tests/opcomp01.at`
- **Purpose:** Reject incompatible `--occurrence` with create mode.
- **Key symbols/config:** expected CLI diagnostic and exit 2.
- **Dependencies:** option compatibility validator.
- **Integration / risks / study:** Prevents ambiguous option semantics.

### `sources/base-system/tar/tests/opcomp02.at`
- **Purpose:** Reject `--occurrence` without file list in list mode.
- **Key symbols/config:** “meaningless without a file list” diagnostic.
- **Dependencies:** argument requirement checks.
- **Integration / risks / study:** Enforces explicit API contract.

### `sources/base-system/tar/tests/opcomp03.at`
- **Purpose:** Reject incompatible `--verify` with list mode.
- **Key symbols/config:** `tar -tWf` expected failure.
- **Dependencies:** mode/option conflict detection.
- **Integration / risks / study:** Guards parser correctness and user error messaging.

---

**Cross-cutting study notes for this group**
- Most files are Autotest specs: `AT_SETUP`, `AT_KEYWORDS`, `AT_TAR_CHECK`, and m4 macros are the primary “API.”
- Strong focus areas in this slice: `--files-from`, extraction edge cases, incremental backups, exclude semantics, multivolume handling, metadata (ACL/xattr/mode/owner), and option compatibility.
- Recurrent risk theme: subtle state interactions (`-C`, delayed directory restore, incremental snapshots, file-list recursion, volume boundaries). These are high-regression zones when refactoring parser/buffer/path code.

