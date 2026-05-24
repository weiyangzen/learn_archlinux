# Research: sources/base-system/tar/tests/star/ustar-big-2g.at

Source group: `group-009200-a6e6f278fa7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/tar/tests/star/README`
- **Purpose**: Documents the optional `star`-archive regression test suite for GNU tar, focused on historically problematic but standards-compliant archives and large-file edge cases.
- **Important symbols/config**: `STAR_TESTSCRIPTS` (location of downloaded fixtures), `TESTS_ENVIRONMENT`, `make check-full`, manual `quicktest.sh` invocation, optional `TARTEST` path override.
- **Dependencies**: External archive bundle (from star testscripts), `wget`, GNU `md5sum` for automated fetch/verify, `tartest` for `quicktest.sh`, root privileges for quicktest.
- **Integration role**: Explains why these tests are disabled by default and how they plug into autotest-driven `make check` flows versus manual compliance testing.
- **Risks**: External FTP dependency and manual setup reduce reproducibility; root-required quicktest is safety-sensitive (explicitly advises inspecting archive before running).
- **Study notes**: Treat this directory as “extended compatibility tests,” not baseline CI tests; map each `.at` file to its required fixture before debugging failures.

## `sources/base-system/tar/tests/star/gtarfail.at`
- **Purpose**: Verifies GNU tar can list contents of `gtarfail.tar`, a POSIX-compliant archive that older tar versions rejected.
- **Important symbols/config**: `AT_SETUP`, `AT_KEYWORDS`, `AT_CHECK`, `AT_STAR_PREREQ([file],[md5])`, `unset TAR_OPTIONS`, `tar --utc -tvf`.
- **Dependencies**: Autotest framework/macros, `STAR_TESTSCRIPTS/gtarfail.tar`, tar binary with `--utc`.
- **Integration role**: Regression guard for parser/reader acceptance behavior and deterministic listing output (including metadata/timestamps).
- **Risks**: Golden output is strict; tar output format drift (locale/format changes) can break test despite functional correctness.
- **Study notes**: `AT_STAR_PREREQ` checksum gate is key to avoid false negatives from wrong fixture versions.

## `sources/base-system/tar/tests/star/gtarfail2.at`
- **Purpose**: Same regression pattern as `gtarfail.at`, but for a second problematic archive containing mixed entry types.
- **Important symbols/config**: Same macro structure; expected output includes executable files, symlinks, directories, and nested paths.
- **Dependencies**: `STAR_TESTSCRIPTS/gtarfail2.tar` with MD5 validation.
- **Integration role**: Broadens compatibility coverage across entry-type handling and metadata rendering.
- **Risks**: Symlink and mode-string formatting is platform-sensitive; strict expected text can be brittle.
- **Study notes**: Useful for diagnosing regressions in listing formatter vs archive parser, since it exercises multiple header/entry kinds.

## `sources/base-system/tar/tests/star/multi-fail.at`
- **Purpose**: Tests reading a historical multi-volume archive pair that older tar versions refused (or needed `-B`).
- **Important symbols/config**: `tar --utc -tvM -f vol1 -f vol2 <&-`; `-M` multi-volume mode; stdin is closed to avoid prompts/interactive behavior.
- **Dependencies**: Two fixtures with separate checksum prerequisites.
- **Integration role**: Regression coverage for multi-volume stream continuity and volume header processing.
- **Risks**: Multi-volume behavior can be sensitive to I/O assumptions; very long golden listing increases maintenance burden.
- **Study notes**: `<&-` is a notable robustness detail to keep test non-interactive in automation.

## `sources/base-system/tar/tests/star/pax-big-10g.at`
- **Purpose**: Validates handling/listing of a pax archive containing a 10 GiB file.
- **Important symbols/config**: `AT_SKIP_LARGE_FILES`, `AT_GZIP_PREREQ([bzip2])`, `tar --utc -tvjf`, `RE_CHECK` against stderr record-size line.
- **Dependencies**: `bzip2`, large compressed fixture, large-file-capable runtime.
- **Integration role**: Ensures large-size metadata decoding for pax format and expected informational stderr behavior.
- **Risks**: Resource/time-heavy; skipped in constrained environments; stderr text regex may still vary across tar versions.
- **Study notes**: Distinguish “skip due to environment” from true failure when triaging CI.

## `sources/base-system/tar/tests/star/quicktest.sh`
- **Purpose**: Manual POSIX.1-1990 ustar compliance check by round-tripping an archive and comparing `tartest` verbose interpretations.
- **Important symbols/config**: Functions `quicktest`, `test_access`, `check_environ`, `getargs`; env vars `STAR_TESTSCRIPTS`, `TARTEST`; root gate via `[ -w / ]`; exit code `77` for skip-like conditions.
- **Dependencies**: `tar`, `tartest`, fixture files `ustar-all-quicktest.tar` and `quicktest.filelist`, writable working dir.
- **Integration role**: Out-of-band deep compatibility verifier, intentionally not run in `make check`.
- **Risks**: Requires root, uses predictable temp dir `quicktest.$$`, minimal quoting/robustness, potential safety concerns when unpacking test archive.
- **Study notes**: It compares semantic output (`tartest -v`) of original vs recreated archive, so failures can indicate subtle header normalization differences.

## `sources/base-system/tar/tests/star/ustar-big-2g.at`
- **Purpose**: Tests upper-bound historic tar file size handling (~2 GiB minus 1) in ustar archive.
- **Important symbols/config**: Same large-file test pattern as pax case (`AT_SKIP_LARGE_FILES`, `AT_GZIP_PREREQ`, `AT_STAR_PREREQ`, `RE_CHECK` stderr).
- **Dependencies**: `bzip2`, fixture `ustar-big-2g.tar.bz2`.
- **Integration role**: Regression coverage for boundary-size parsing in legacy ustar constraints.
- **Risks**: Environment-dependent skipping and strict output matching.
- **Study notes**: Good anchor test for signed/unsigned size boundary bugs.

## `sources/base-system/tar/tests/star/ustar-big-8g.at`
- **Purpose**: Tests max-size handling in ustar context (~8 GiB minus 1) with expected listing.
- **Important symbols/config**: Identical structure to `ustar-big-2g.at`; fixture-specific checksum.
- **Dependencies**: `bzip2`, fixture `ustar-big-8g.tar.bz2`.
- **Integration role**: Complements 2 GiB case by exercising higher ustar limit behavior.
- **Risks**: Same large-file execution constraints; potential brittleness in stderr/list formatting expectations.
- **Study notes**: Pair with `pax-big-10g.at` to study format-limit transitions (ustar upper bound vs pax extended size support).

