# Research: sources/base-system/tar/tests/positional03.at

Source group: `group-009198-d1d37ea34342`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/tar/tests/opcomp04.at`
- **Purpose & integration:** Verifies compatibility guard: appending (`r`) to gzip-compressed archive (`rzf`) must fail; protects CLI semantics for compressed archive mutability.
- **Key symbols/config & deps:** `AT_GZIP_PREREQ`, `genfile`, `tar czf`, `tar rzf`; expects exit `2` and fixed diagnostic text.
- **Risks & study notes:** Message text is strict (locale/wording sensitive). Good reference for “compressed archives are not updatable” behavior.

### `sources/base-system/tar/tests/opcomp05.at`
- **Purpose & integration:** Ensures `--pax-option` is rejected when archive format is GNU (`-Hgnu`), i.e., option is POSIX-only.
- **Key symbols/config & deps:** `AT_CHECK`, `tar -Hgnu -cf ... --pax-option`; expects exit `2` and specific stderr.
- **Risks & study notes:** Tests parser/format validation path; can fail if diagnostics change.

### `sources/base-system/tar/tests/opcomp06.at`
- **Purpose & integration:** Confirms `--acls` is rejected on non-POSIX (`-Hgnu`) archives.
- **Key symbols/config & deps:** `AT_ACLS_PREREQ`, `genfile`, `tar -cf ... --acls -Hgnu`; expects exit `2`.
- **Risks & study notes:** Depends on ACL support/probes; validates format-specific option gating.

### `sources/base-system/tar/tests/options.at`
- **Purpose & integration:** Checks `TAR_OPTIONS` cooperates with old-style option syntax (`chof`).
- **Key symbols/config & deps:** `unset TAR_OPTIONS`, then `TAR_OPTIONS=--numeric-owner tar chof ...`; validates listing output.
- **Risks & study notes:** Catches env-option parsing regressions; minimal functional coverage beyond presence in archive.

### `sources/base-system/tar/tests/options02.at`
- **Purpose & integration:** Verifies interspersed non-option/option parsing (`tar c file1 -f archive`).
- **Key symbols/config & deps:** `AT_CHECK`, `tar c ... -f ...`, `tar tf`.
- **Risks & study notes:** Historical parser bug guard; sensitive to argument ordering logic in getopt compatibility layer.

### `sources/base-system/tar/tests/options03.at`
- **Purpose & integration:** Regression test for string-valued `TAR_OPTIONS` (`--exclude-from=...`) surviving environment parsing.
- **Key symbols/config & deps:** file list setup, `TAR_OPTIONS=--exclude-from=exclude.list tar cf ...`.
- **Risks & study notes:** Specifically protects against lifetime/freeing bug in 1.29-era code.

### `sources/base-system/tar/tests/owner.at`
- **Purpose & integration:** Validates `--owner`/`--group` name+numeric mapping in archive metadata and listing modes.
- **Key symbols/config & deps:** `AT_TAR_CHECK`, fixed `TZ=UTC0`, `--mtime='@0'`, `--mode=...`, regular and `--numeric-owner` listings.
- **Risks & study notes:** Output-format strictness (spacing/time) can be platform-sensitive; format limited to `[gnu]`.

### `sources/base-system/tar/tests/pipe.at`
- **Purpose & integration:** Ensures extraction from stdin pipe works (historical regression after compression auto-detection changes).
- **Key symbols/config & deps:** `AT_SORT_PREREQ`, `cat archive | tar xfv -`, `cmp` file integrity checks.
- **Risks & study notes:** Relies on shell piping behavior and sorted verbose output; good for stream-path stability.

### `sources/base-system/tar/tests/positional01.at`
- **Purpose & integration:** Confirms positional semantics of `--exclude`: before file args works; after file args warns and has no effect.
- **Key symbols/config & deps:** two `tar -cf` invocations with different option order; checks exit `0` then `2`.
- **Risks & study notes:** Strong stderr text coupling; documents user-facing positional-option diagnostics.

### `sources/base-system/tar/tests/positional02.at`
- **Purpose & integration:** Tests positional behavior of `-C`; post-operand `-C` should fail with warning.
- **Key symbols/config & deps:** successful `tar -cf ... -C dir .`; failing `tar -cf ... . -C dir`.
- **Risks & study notes:** Includes self-archive warning noise; verifies parser and “no effect” warnings together.

### `sources/base-system/tar/tests/positional03.at`
- **Purpose & integration:** Multi-option positional test combining `--exclude`, `-C`, and later `--exclude`.
- **Key symbols/config & deps:** `tar -vcf ... --exclude '*.b' . -C dir --exclude '*.c'`.
- **Risks & study notes:** Ensures tar still archives valid subset while flagging ineffective trailing positional options.

### `sources/base-system/tar/tests/recurs02.at`
- **Purpose & integration:** Validates toggling between `--no-recursion` and `--recursion` within one command and listing filters.
- **Key symbols/config & deps:** create and list paths with alternating recursion flags.
- **Risks & study notes:** Guards state-machine bug fixed after 1.27.1; useful for option-scoping internals.

### `sources/base-system/tar/tests/recurse.at`
- **Purpose & integration:** Baseline `--no-recursion` behavior: directory entry archived without contained files.
- **Key symbols/config & deps:** simple create/list with `--no-recursion`.
- **Risks & study notes:** Minimal sanity guard for recursion defaults and explicit override.

### `sources/base-system/tar/tests/remfiles01.at`
- **Purpose & integration:** Ensures `--remove-files` does not delete inputs when compressed create fails (permission/SIGPIPE scenario).
- **Key symbols/config & deps:** `AT_UNPRIVILEGED_PREREQ`, `AT_GZIP_PREREQ`, `AT_SIGPIPE_PREREQ`, controlled stderr filtering.
- **Risks & study notes:** Timing/shell SIGPIPE variability handled via normalization; checks safety-critical deletion behavior.

### `sources/base-system/tar/tests/remfiles02.at`
- **Purpose & integration:** Same safety objective as remfiles01, with directory-as-archive target (“grand-child” error path).
- **Key symbols/config & deps:** archive file path is a directory (`mkdir a`), `tar -c -f a -z --remove-files ...`.
- **Risks & study notes:** Validates non-deletion on child compressor startup failure.

### `sources/base-system/tar/tests/remfiles03.at`
- **Purpose & integration:** Confirms `--remove-files` removes directories containing symlinks correctly.
- **Key symbols/config & deps:** create `a/b` and symlink `a/c -> b`, archive with `--remove-files`, then `genfile --stat a` must fail.
- **Risks & study notes:** Symlink handling in directory cleanup is subtle; this protects traversal/removal logic.

### `sources/base-system/tar/tests/remfiles04a.at`
- **Purpose & integration:** Checks `--remove-files` honors relative `-C` in non-incremental create mode.
- **Key symbols/config & deps:** `tar -cf foo.tar --remove-files -C foo bar`; verifies only `foo/bar` removed, top-level `bar` untouched.
- **Risks & study notes:** Path-resolution bug guard for deletion phase.

### `sources/base-system/tar/tests/remfiles04b.at`
- **Purpose & integration:** Same as 04a but in `--incremental` mode.
- **Key symbols/config & deps:** `--incremental --remove-files -C foo bar`.
- **Risks & study notes:** Historically broken in 1.26; ensures create/removal phases share `-C` context.

### `sources/base-system/tar/tests/remfiles04c.at`
- **Purpose & integration:** Same `-C`/remove-files correctness in append (`-r`) mode.
- **Key symbols/config & deps:** seed archive then `tar -rf ... --remove-files -C foo bar`.
- **Risks & study notes:** Append path has separate code paths; protects against regression there.

### `sources/base-system/tar/tests/remfiles05a.at`
- **Purpose & integration:** Validates two relative `-C` hops with `--remove-files` in non-incremental create.
- **Key symbols/config & deps:** `-C foo file -C ../bar file`; expects both archived and removed from subdirs only.
- **Risks & study notes:** Exercises cwd stack transitions; historical `tar_getcwd`/`chdir` interaction issue.

### `sources/base-system/tar/tests/remfiles05b.at`
- **Purpose & integration:** Same two-relative-`-C` scenario in incremental mode.
- **Key symbols/config & deps:** adds `--incremental`.
- **Risks & study notes:** Confirms incremental path shares fixed cwd-resolution behavior.

### `sources/base-system/tar/tests/remfiles05c.at`
- **Purpose & integration:** Two relative `-C` options with `--remove-files` in append mode.
- **Key symbols/config & deps:** initial archive then append+remove across both subdirs.
- **Risks & study notes:** Good cross-check of append member collection plus post-archive deletion.

### `sources/base-system/tar/tests/remfiles06a.at`
- **Purpose & integration:** Tests mixed `-C` (relative then absolute) in non-incremental create with `--remove-files`.
- **Key symbols/config & deps:** captures `DIR=$(pwd)` and uses `-C foo ... -C $DIR/bar ...`.
- **Risks & study notes:** Validates canonicalization across absolute transitions.

### `sources/base-system/tar/tests/remfiles06b.at`
- **Purpose & integration:** Same mixed rel/abs `-C` behavior in incremental mode.
- **Key symbols/config & deps:** `--incremental` variant of 06a.
- **Risks & study notes:** Protects incremental-specific path handling.

### `sources/base-system/tar/tests/remfiles06c.at`
- **Purpose & integration:** Mixed rel/abs `-C` under append mode with `--remove-files`.
- **Key symbols/config & deps:** seed then append/remove.
- **Risks & study notes:** Append path + absolute path transitions are regression-prone.

### `sources/base-system/tar/tests/remfiles07a.at`
- **Purpose & integration:** Tests reverse order mixed `-C` (absolute then relative) in non-incremental create.
- **Key symbols/config & deps:** `-C $DIR/foo ... -C ../bar ...`.
- **Risks & study notes:** Ensures relative rebasing after absolute `-C` is correct.

### `sources/base-system/tar/tests/remfiles07b.at`
- **Purpose & integration:** Same abs-then-rel `-C` sequence in incremental mode.
- **Key symbols/config & deps:** includes `--incremental`.
- **Risks & study notes:** Regression coverage for incremental cwd lineage.

### `sources/base-system/tar/tests/remfiles07c.at`
- **Purpose & integration:** abs-then-rel `-C` correctness in append mode with removal.
- **Key symbols/config & deps:** initial create plus append/remove.
- **Risks & study notes:** Ensures post-append deletion targets remain correct.

### `sources/base-system/tar/tests/remfiles08a.at`
- **Purpose & integration:** Ensures removing two subdirs (second path relative to first) succeeds in non-incremental create.
- **Key symbols/config & deps:** `-C foo . -C ../bar .` with `--remove-files`.
- **Risks & study notes:** Prevents stale-relative-path bug after first directory deletion.

### `sources/base-system/tar/tests/remfiles08b.at`
- **Purpose & integration:** Same two-subdir deletion in incremental mode.
- **Key symbols/config & deps:** `--incremental --remove-files`; expected incremental diagnostics (`Directory is new`).
- **Risks & study notes:** Notes historical tar 1.27 broader incremental removal issue.

### `sources/base-system/tar/tests/remfiles08c.at`
- **Purpose & integration:** Two-subdir deletion scenario for append mode.
- **Key symbols/config & deps:** initial archive then `-r --remove-files -C foo . -C ../bar .`.
- **Risks & study notes:** Confirms append removal handles directory trees across multiple `-C`s.

### `sources/base-system/tar/tests/remfiles09a.at`
- **Purpose & integration:** Checks `--remove-files` for full directory tree in non-incremental create.
- **Key symbols/config & deps:** archive `foo/` then expect only `foo.tar` remains.
- **Risks & study notes:** Base tree-removal behavior benchmark.

### `sources/base-system/tar/tests/remfiles09b.at`
- **Purpose & integration:** Full directory tree removal in incremental mode.
- **Key symbols/config & deps:** uses `--incremental --remove-files foo`; expects success with “Directory is new” note.
- **Risks & study notes:** Documents historical 1.27 failure mode; important compatibility signal.

### `sources/base-system/tar/tests/remfiles09c.at`
- **Purpose & integration:** Full directory tree removal in append mode.
- **Key symbols/config & deps:** create then append+remove `foo`.
- **Risks & study notes:** Ensures append path removes archived tree after successful write.

### `sources/base-system/tar/tests/remfiles10.at`
- **Purpose & integration:** Tests `--remove-files .` behavior from inside directory; should fail to remove CWD and exit nonzero.
- **Key symbols/config & deps:** subshell `(cd foo && tar ... --remove-files .)`, postprocessed stderr with `sed`.
- **Risks & study notes:** Error text normalization strips errno suffix for portability.

### `sources/base-system/tar/tests/rename01.at`
- **Purpose & integration:** Incremental archive restore correctness after simple directory rename (`bar`→`baz`).
- **Key symbols/config & deps:** `-g incr` snapshots, extract base then incremental, sorted `find`.
- **Risks & study notes:** Verifies rename metadata emission and replay sequencing.

### `sources/base-system/tar/tests/rename02.at`
- **Purpose & integration:** Incremental handling of moving a directory between hierarchies.
- **Key symbols/config & deps:** `sleep 1` for mtime separation, `--warning=no-timestamp`.
- **Risks & study notes:** Tests rename detection across parent changes, not just sibling rename.

### `sources/base-system/tar/tests/rename03.at`
- **Purpose & integration:** Cyclic rename handling in incrementals (`a→b→c→a` rotation).
- **Key symbols/config & deps:** staged moves via temporary `$$`, extract and verify file-to-dir mapping changed as expected.
- **Risks & study notes:** High-value state-machine test for rename graph resolution.

### `sources/base-system/tar/tests/rename04.at`
- **Purpose & integration:** Regression for bug where renamed dir caused subdirs incorrectly flagged renamed.
- **Key symbols/config & deps:** base archive+snar, rename parent dir, incremental archive, two-stage restore.
- **Risks & study notes:** Confirms subdirectory metadata stability under parent rename.

### `sources/base-system/tar/tests/rename05.at`
- **Purpose & integration:** Extends rename04 with subdirectory rename before parent rename.
- **Key symbols/config & deps:** `subdir`→`subdir.0`, then `directory`→`dir`; incremental restore checks final tree.
- **Risks & study notes:** Protects nested rename propagation logic.

### `sources/base-system/tar/tests/rename06.at`
- **Purpose & integration:** Validates chained renames in incremental creation (`d1→d3`, `d2→d1`) are encoded and replayed.
- **Key symbols/config & deps:** `0.snar`/`1.snar`, verbose second dump, dual extraction into `test1`.
- **Risks & study notes:** Regression for 1.32.90; ensures multiple rename records coexist correctly.

### `sources/base-system/tar/tests/same-order01.at`
- **Purpose & integration:** Ensures `--same-order` works with single `-C` during extraction.
- **Key symbols/config & deps:** create archive, extract with `--same-order -C directory`, list sorted.
- **Risks & study notes:** Parser/order interactions between extraction selection and cwd changes.

### `sources/base-system/tar/tests/same-order02.at`
- **Purpose & integration:** Confirms multi-`-C` extraction with `--same-order` remains correct.
- **Key symbols/config & deps:** absolute `HERE`-based `-C` for separate targets.
- **Risks & study notes:** Guards against regressions introduced while fixing single-`-C` case.

### `sources/base-system/tar/tests/selacl01.at`
- **Purpose & integration:** Combined SELinux + ACL preservation on special files (FIFO, char device).
- **Key symbols/config & deps:** privileged + xattr/selinux/acl prereqs, `restorecon`, `chcon`, `setfacl`, `getfacl/getfattr`, `diff`.
- **Risks & study notes:** Environment-heavy; can be flaky outside SELinux-enabled privileged setups.

### `sources/base-system/tar/tests/selnx01.at`
- **Purpose & integration:** SELinux store/restore semantics with and without `--selinux` on create/extract.
- **Key symbols/config & deps:** `getfattr`, `restorecon`, `chcon`, multiple archive/extract passes and diffs.
- **Risks & study notes:** Multi-phase logic checks both positive and negative controls; requires SELinux tooling and behavior consistency.

### `sources/base-system/tar/tests/shortfile.at`
- **Purpose & integration:** Invalid short (<512-byte) input should be rejected as non-tar.
- **Key symbols/config & deps:** `genfile --length 511`, `tar tf foo`, expected exit `2` + diagnostic.
- **Risks & study notes:** Strict diagnostic match; protects archive validation front-end.

### `sources/base-system/tar/tests/shortrec.at`
- **Purpose & integration:** Reading short records due to blocksize mismatch should not error.
- **Key symbols/config & deps:** archive with `-b 1`, stream through pipes and files, silent list operations.
- **Risks & study notes:** Broad smoke test for record reader tolerance.

### `sources/base-system/tar/tests/shortupd.at`
- **Purpose & integration:** Updating non-existing archive should not fail after “short file” fix (regression from 1.19).
- **Key symbols/config & deps:** `touch foo; tar uf archive foo`.
- **Risks & study notes:** Minimal but important update-mode edge case.

### `sources/base-system/tar/tests/sigpipe.at`
- **Purpose & integration:** Tar should handle SIGPIPE cleanly when output consumer closes early.
- **Key symbols/config & deps:** `AT_SIGPIPE_PREREQ`, pipeline `(tar tf archive | :)`.
- **Risks & study notes:** Shell-dependent broken-pipe noise is suppressed; validates no spurious failures.

### `sources/base-system/tar/tests/skipdir.at`
- **Purpose & integration:** Ensures member-type handling is consistent when listing/extracting/skipping directory members.
- **Key symbols/config & deps:** embedded base64+xz archive fixture, requires `base64` and `xz`; tests `tar tf`, `tar vxf`, and extraction with `--exclude`.
- **Risks & study notes:** Fixture-driven regression for 1.35 behavior mismatch (skip path vs extract path).

### `sources/base-system/tar/tests/sparse01.at`
- **Purpose & integration:** Basic sparse create/list/extract integrity with surrounding normal files.
- **Key symbols/config & deps:** `genfile --sparse`, `--sparse` create, `tar tfv`, `cmp`, `RE_CHECK` regex on listing.
- **Risks & study notes:** Timestamp/owner formatting normalized via regex; checks logical size correctness.

### `sources/base-system/tar/tests/sparse02.at`
- **Purpose & integration:** Sparse extraction to stdout/pipe should preserve data.
- **Key symbols/config & deps:** `--hole-detection=raw`, `tar xfO ... | cat > sparsecopy`, `cmp`.
- **Risks & study notes:** Stream extraction path for sparse members historically fragile.

### `sources/base-system/tar/tests/sparse03.at`
- **Purpose & integration:** Sparse files >8G should store/list/extract with correct size.
- **Key symbols/config & deps:** `AT_SKIP_LARGE_FILES`, sparse at `8G`, `RE_CHECK` for expected large size.
- **Risks & study notes:** Large-file support + POSIX sparse metadata correctness.

### `sources/base-system/tar/tests/sparse04.at`
- **Purpose & integration:** Long sparse filename in POSIX mode should preserve real filename in PAX headers.
- **Key symbols/config & deps:** `m4_pushdef(NAME_111)`, `--sparse --posix`, stream list.
- **Risks & study notes:** Targets subtle header field mix-up between pax path and sparse header naming.

### `sources/base-system/tar/tests/sparse05.at`
- **Purpose & integration:** Listing sparse member with huge real size (>2^33) should report correct value.
- **Key symbols/config & deps:** generated sparse map via `AT_DATA` + `m4_for`, `awk` output size check.
- **Risks & study notes:** Arithmetic/overflow regression guard in listing path.

### `sources/base-system/tar/tests/sparse06.at`
- **Purpose & integration:** Sparse detection via seek-hole method should round-trip varied sparse patterns.
- **Key symbols/config & deps:** `AT_SEEKHOLE_PREREQ`, `TAR_OPTIONS ... --hole-detection=seek`, helper macro `check_pattern`.
- **Risks & study notes:** Platform FS support dependent; broad pattern matrix increases confidence.

### `sources/base-system/tar/tests/sparse07.at`
- **Purpose & integration:** Sparse files with UTF-8 filename should archive/list correctly.
- **Key symbols/config & deps:** filename `žluť`, sparse create, expected escaped bytes in output.
- **Risks & study notes:** Locale/encoding interactions; ensures name handling in sparse path.

### `sources/base-system/tar/tests/sparsemv.at`
- **Purpose & integration:** Sparse files across GNU multi-volume archives should split/verify correctly in two boundary scenarios.
- **Key symbols/config & deps:** `-M -L6 -f arc.1 -f arc.2`, `--record-size=512`, compare via `tar -d`.
- **Risks & study notes:** Multi-volume+sparse boundary logic is complex; good regression net.

### `sources/base-system/tar/tests/sparsemvp.at`
- **Purpose & integration:** Defines reusable macro `TAR_MVP_TEST` for sparse PAX multi-volume scenarios.
- **Key symbols/config & deps:** macro parameters: sparse format version and two maps; runs create/list/diff over 3 volumes.
- **Risks & study notes:** Infrastructure file, not standalone test; central for `spmvp*.at`.

### `sources/base-system/tar/tests/spmvp00.at`
- **Purpose & integration:** Instantiates `TAR_MVP_TEST` for sparse format `0.0`.
- **Key symbols/config & deps:** depends on macro from `sparsemvp.at`; keyword tags for sparse multivolume.
- **Risks & study notes:** Coverage slice for one sparse PAX dialect.

### `sources/base-system/tar/tests/spmvp01.at`
- **Purpose & integration:** Instantiates `TAR_MVP_TEST` for sparse format `0.1`.
- **Key symbols/config & deps:** version-specific sparse maps.
- **Risks & study notes:** Ensures backward format-specific serializer/deserializer behavior.

### `sources/base-system/tar/tests/spmvp10.at`
- **Purpose & integration:** Instantiates `TAR_MVP_TEST` for sparse format `1.0`.
- **Key symbols/config & deps:** version `1.0` map variants.
- **Risks & study notes:** Latest PAX sparse format coverage in multivolume context.

### `sources/base-system/tar/tests/sptrcreat.at`
- **Purpose & integration:** CVE-2018-20482 regression: sparse file truncated during create must not loop forever; should error cleanly.
- **Key symbols/config & deps:** `genfile --run --checkpoint ... --truncate`, `tar --sparse -vcf`, post-fix comparison.
- **Risks & study notes:** Security-relevant DOS path; verifies both termination and archive consistency semantics.

### `sources/base-system/tar/tests/sptrdiff00.at`
- **Purpose & integration:** Truncation during `tar -d` in sparse region should be handled, reporting size difference.
- **Key symbols/config & deps:** checkpoint-driven truncate while running `tar --sparse -vdf`.
- **Risks & study notes:** Companion to CVE fix; covers `check_sparse_region` short-read path.

### `sources/base-system/tar/tests/sptrdiff01.at`
- **Purpose & integration:** Same class as sptrdiff00 but truncation hits data region (`check_data_region`).
- **Key symbols/config & deps:** different checkpoint/length to shift truncation boundary.
- **Risks & study notes:** Ensures both sparse and data comparison routines are hardened.

### `sources/base-system/tar/tests/testsuite.at`
- **Purpose & integration:** Master Autotest driver; defines helper macros/prereqs and includes all test files by feature banners.
- **Key symbols/config & deps:** core macros: `AT_TAR_CHECK`, `AT_TAR_WITH_HOOK`, `RE_CHECK`, many `AT_*_PREREQ`; format loop defaults `[v7,oldgnu,ustar,posix,gnu]`; m4 includes and section banners.
- **Risks & study notes:** This is the orchestration backbone. Changes here can alter every test’s environment/format matrix and skip behavior; study macro semantics before interpreting failures.

### `sources/base-system/tar/tests/time01.at`
- **Purpose & integration:** Stress-tests extreme/edge timestamps and fractional seconds for archive round-trip compare.
- **Key symbols/config & deps:** `TZ=UTC0`, large set of boundary dates plus `@INT64` styles, `touch -d`, `tar -d`.
- **Risks & study notes:** Platform time-range dependent; intentionally skips unsupported stamps to remain portable.

### `sources/base-system/tar/tests/time02.at`
- **Purpose & integration:** Validates `--clamp-mtime` behavior with chosen cutoff date.
- **Key symbols/config & deps:** creates files across date range, archives with `--mtime ... --clamp-mtime`, then `tar -d | sort`.
- **Risks & study notes:** Expected diffs only for newer files; good for reproducible-build timestamp clamping logic.

### `sources/base-system/tar/tests/truncate.at`
- **Purpose & integration:** If file shrinks during archiving, tar pads and exits with status 1 (file changed), archive remains comparable.
- **Key symbols/config & deps:** checkpoint truncate during `tar -vcf`, later `tar dvf` with mtime diff filtered.
- **Risks & study notes:** Similar pattern to sparse truncation tests; validates non-sparse shrink handling.

### `sources/base-system/tar/tests/update.at`
- **Purpose & integration:** `--update` must not re-add unchanged directories.
- **Key symbols/config & deps:** create archive, run `tar uf archive directory`, list sorted.
- **Risks & study notes:** Protects duplication logic for directory entries.

### `sources/base-system/tar/tests/update01.at`
- **Purpose & integration:** Updating directory with new file should add only changed file, not directory header.
- **Key symbols/config & deps:** `sleep 2` for mtime change, `tar ufv arc a`.
- **Risks & study notes:** Timestamp granularity dependence mitigated by sleep.

### `sources/base-system/tar/tests/update02.at`
- **Purpose & integration:** Updating after touching existing file should append updated file entry.
- **Key symbols/config & deps:** similar to update01 but `touch a/b`; output expects duplicate `a/b` entries.
- **Risks & study notes:** Confirms update semantics for modified files in existing directory.

### `sources/base-system/tar/tests/update03.at`
- **Purpose & integration:** `-u` with multiple `-C` paths should chdir correctly while updating.
- **Key symbols/config & deps:** create from two trees, add new files, then `-vuf` with same `-C` sequence.
- **Risks & study notes:** Regression for <=1.29 chdir failure in update mode.

### `sources/base-system/tar/tests/update04.at`
- **Purpose & integration:** Update with `--wildcards` should include changed matches; non-matching pattern yields failure status.
- **Key symbols/config & deps:** `tar ufv ... --wildcards './file.*'`, second no-op update, then failing pattern `./foo.*`.
- **Risks & study notes:** Clarifies error semantics when one wildcard doesn’t match archive members.

### `sources/base-system/tar/tests/verbose.at`
- **Purpose & integration:** Verbose output must go to stderr, not archive stream, when writing archive to stdout.
- **Key symbols/config & deps:** `tar cvf - file > archive` then list archive.
- **Risks & study notes:** Guards stream contamination bug affecting pipe/script use.

### `sources/base-system/tar/tests/verify.at`
- **Purpose & integration:** Basic `--verify` path smoke test.
- **Key symbols/config & deps:** `tar -cvf ... --verify foo` expects “Verify foo”.
- **Risks & study notes:** Minimal coverage; checks verify mode wiring and output.

### `sources/base-system/tar/tests/version.at`
- **Purpose & integration:** Confirms tested `tar --version` matches package macros; otherwise writes `XFAILFILE` warning for suite.
- **Key symbols/config & deps:** `AT_PACKAGE_*` macros, side-effect file `$XFAILFILE`.
- **Risks & study notes:** Important meta-test: mismatched system tar can invalidate suite conclusions.

### `sources/base-system/tar/tests/volsize.at`
- **Purpose & integration:** Regression for crafted volume header size inconsistencies between listing/extracting.
- **Key symbols/config & deps:** `AT_TARBALL_PREREQ` fetch/checksum fixture `abc.tar`, short/verbose listing then extract.
- **Risks & study notes:** External fixture dependency (`TEST_DATA_DIR/URL`); security-relevant hidden-file scenario.

### `sources/base-system/tar/tests/volume.at`
- **Purpose & integration:** Volume label matching on read uses fnmatch patterns; mismatches must fail.
- **Key symbols/config & deps:** create with `-V label`, extract with exact and wildcard labels, then intentional mismatches.
- **Risks & study notes:** Validates UX and safety for multi-volume label checks.

### `sources/base-system/tar/tests/xattr01.at`
- **Purpose & integration:** Basic xattr store/restore for dir and file.
- **Key symbols/config & deps:** `AT_XATTRS_PREREQ`, `setfattr/getfattr`, archive/extract with `--xattrs`.
- **Risks & study notes:** Foundation test for xattr feature presence and round-trip.

### `sources/base-system/tar/tests/xattr02.at`
- **Purpose & integration:** Verifies xattrs preserved when archiving with multiple `-C` transitions.
- **Key symbols/config & deps:** nested dirs, attrs on files/dir, `tar --xattrs -cf ... -C ...`.
- **Risks & study notes:** Path rebasing plus metadata persistence check.

### `sources/base-system/tar/tests/xattr03.at`
- **Purpose & integration:** Tests `trusted.*` xattr domain handling (privileged context).
- **Key symbols/config & deps:** `AT_PRIVILEGED_PREREQ`, `--xattrs-include=trusted*` on extraction.
- **Risks & study notes:** Root-only and FS-policy dependent; validates include-filter behavior for privileged namespace.

### `sources/base-system/tar/tests/xattr04.at`
- **Purpose & integration:** Regression for open→openat conversion affecting xattr extraction with `-C`.
- **Key symbols/config & deps:** archive from `-C dir .`, extract to `-C output`, verify attr on `output/file`.
- **Risks & study notes:** Covers directory-relative syscalls and metadata restoration coupling.

### `sources/base-system/tar/tests/xattr05.at`
- **Purpose & integration:** Ensures xattr names containing `=` and `%` round-trip correctly.
- **Key symbols/config & deps:** set attr `user.=NAME%3D=`, capture before/after via `getfattr`, `diff`.
- **Risks & study notes:** Escaping/encoding bug guard in PAX keyword processing.

### `sources/base-system/tar/tests/xattr06.at`
- **Purpose & integration:** Tests xattr include/exclude filters on create and extract.
- **Key symbols/config & deps:** multiple attrs; create with include+exclude patterns; extract with narrower filters; compare filtered/full outputs.
- **Risks & study notes:** Pattern semantics can be subtle; this asserts exclusion precedence and selection logic.

### `sources/base-system/tar/tests/xattr07.at`
- **Purpose & integration:** `--skip-old-files`/`--keep-old-files` should not overwrite xattrs on existing files.
- **Key symbols/config & deps:** set initial attrs, archive, mutate attrs, extract with skip/keep, inspect final attrs and expected warnings.
- **Risks & study notes:** Ensures metadata is also protected by “don’t overwrite existing file” semantics.

### `sources/base-system/tar/tests/xattr08.at`
- **Purpose & integration:** Read-only file extraction with `--xattrs` should succeed.
- **Key symbols/config & deps:** `chmod a-w`, archive/extract with `--xattrs`.
- **Risks & study notes:** Permission edge case for post-create metadata application path.

### `sources/base-system/tar/tests/xform-h.at`
- **Purpose & integration:** Tests `--transform` scope controls for hard link targets on create.
- **Key symbols/config & deps:** macro `xformtest`, scope flags default/`h`/`H`, parse `tar tvf` link target.
- **Risks & study notes:** Important for predictable renaming in archives with hardlinks.

### `sources/base-system/tar/tests/xform01.at`
- **Purpose & integration:** Transform rules must not alter GNU volume labels.
- **Key symbols/config & deps:** create with `-V /label/`, list archive expecting label unchanged plus file.
- **Risks & study notes:** Protects namespace separation between member paths and metadata labels.

### `sources/base-system/tar/tests/xform02.at`
- **Purpose & integration:** Verifies escaped delimiter handling in transform regex replacement.
- **Key symbols/config & deps:** `--transform='s/file/other\/name/' --show-transformed-name`.
- **Risks & study notes:** Parser/regex escaping correctness in user-facing transform expressions.

### `sources/base-system/tar/tests/xform03.at`
- **Purpose & integration:** Ensures transformed hard link targets extract correctly; suppresses benign “Removing leading /” warning via hook.
- **Key symbols/config & deps:** `AT_TAR_WITH_HOOK`, path transformation using absolute path prefix, extract and `find`.
- **Risks & study notes:** Combines warning filtering with link-target transform semantics; sensitive to path normalization behavior.

### `sources/base-system/tar/tests/xform04.at`
- **Purpose & integration:** Tests multibyte case conversion in transforms (`\L`, `\U`) where byte length changes.
- **Key symbols/config & deps:** UTF-8 locale probing, `expr` printable check, filename `Aa.Ⱥⱥ`, transform `s/.*/\L&-\U&/`.
- **Risks & study notes:** Locale-dependent; important for Unicode-safe transform implementation.

