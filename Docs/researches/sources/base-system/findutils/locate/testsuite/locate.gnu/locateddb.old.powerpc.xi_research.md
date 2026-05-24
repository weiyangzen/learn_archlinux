# Research: sources/base-system/findutils/locate/testsuite/locate.gnu/locateddb.old.powerpc.xi

Source group: `group-002090-2e639950d6d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/bigendian.exp`
- **Purpose:** Verifies `locate` can read an old-format **big-endian** database.
- **Important symbols/config:** `locate_from_db p "-r ." "locateddb.old.powerpc.xi"`; `p` implies pass expected.
- **Dependencies:** Test harness proc `locate_from_db`; fixture file `locateddb.old.powerpc.xi`; regex mode `-r`.
- **Integration role:** Backward-compatibility gate for legacy DB parsing across endianness.
- **Risks:** If this fails, old PowerPC-generated DBs become unreadable.
- **Study notes:** Paired with `bigendian.xo` expected output and little-endian counterpart test.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/bigendian.xo`
- **Purpose:** Expected output for `bigendian.exp`.
- **Important symbols/config:** Canonical path list under `/tmp/findtest/...`, including long-underscore filenames.
- **Dependencies:** Consumed by harness comparison logic.
- **Integration role:** Golden file asserting decoded record sequence/content from big-endian fixture.
- **Risks:** Path ordering/content drift can create false regressions.
- **Study notes:** Long names likely stress prefix-compression decoding correctness.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/bigprefix1.exp`
- **Purpose:** Tests roundtrip encoding/decoding with very long common prefixes.
- **Important symbols/config:** `locate_roundtrip 0 "/foo\n"` baseline; large `text` blob with repeated long prefix and suffix variants; `locate_roundtrip 1 $text`.
- **Dependencies:** Harness proc `locate_roundtrip`.
- **Integration role:** Validates front-compression logic in DB writer/reader for long shared prefixes.
- **Risks:** Off-by-one or prefix-length truncation bugs can corrupt neighboring entries.
- **Study notes:** Includes duplicate lines and short line (`abcd`) to test prefix reset behavior.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/exceedshort.exp`
- **Purpose:** Ensures encoding handles shared-prefix lengths beyond 16-bit boundary.
- **Important symbols/config:** Generates lines with 32768 and 32769 zeros; searches with `-i 00`.
- **Dependencies:** Tcl `format`; harness `locate_textonly`.
- **Integration role:** Regression for prefix-length overflow in `frcode`-style encoding.
- **Risks:** Integer width/sign issues may truncate or misencode large common prefixes.
- **Study notes:** Explicitly targets `> 2^16` common-character case.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/exists1.exp`
- **Purpose:** Validates `locate -e` prints a match when file still exists.
- **Important symbols/config:** Builds `tmp/subdir/fred`; `locate_start p ... "--database=$tmp/locatedb -e fred"`.
- **Dependencies:** Filesystem setup via `exec`; harness `locate_start`.
- **Integration role:** Confirms existence filter integration against live filesystem.
- **Risks:** Timing/FS permission issues can cause flaky behavior.
- **Study notes:** Uses updatedb-like generation with `--localpaths`.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/exists1.xo`
- **Purpose:** Expected stdout for `exists1.exp`.
- **Important symbols/config:** Single line `tmp/subdir/fred`.
- **Dependencies:** Harness output diff.
- **Integration role:** Golden proof for positive `-e` behavior.
- **Risks:** Relative path formatting differences could fail test.
- **Study notes:** Confirms no extra matches/noise.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/exists2.exp`
- **Purpose:** `-e` should suppress entries deleted after DB creation.
- **Important symbols/config:** Creates `fred1`,`fred2`; post-build hook removes `fred2`.
- **Dependencies:** `locate_start` with cleanup hook argument.
- **Integration role:** Tests runtime existence recheck per candidate.
- **Risks:** Hook ordering mistakes could invalidate scenario.
- **Study notes:** Search term `fred` matches both DB entries, then filter leaves one.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/exists2.xo`
- **Purpose:** Expected output after removing `fred2`.
- **Important symbols/config:** Only `tmp/subdir/fred1`.
- **Dependencies:** Paired with `exists2.exp`.
- **Integration role:** Verifies negative filtering branch of `-e`.
- **Risks:** If stale-cache behavior exists, deleted entry might leak.
- **Study notes:** Symmetric with `exists3` variant.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/exists3.exp`
- **Purpose:** Same as `exists2`, but removes the other file (`fred1`).
- **Important symbols/config:** Post-build hook `exec rm "tmp/subdir/fred1"`.
- **Dependencies:** `locate_start`.
- **Integration role:** Ensures filter logic is entry-specific, not position-specific.
- **Risks:** Iterator/state bugs could always drop first/last candidate incorrectly.
- **Study notes:** A/B pair with `exists2` improves confidence.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/exists3.xo`
- **Purpose:** Expected output for `exists3.exp`.
- **Important symbols/config:** `tmp/subdir/fred2`.
- **Dependencies:** Harness golden comparison.
- **Integration role:** Completes `-e` deletion permutations.
- **Risks:** Same path-normalization sensitivity as other `.xo`.
- **Study notes:** Confirms remaining file survives filter.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/ignore_case1.exp`
- **Purpose:** Confirms `-i` enables case-insensitive matching.
- **Important symbols/config:** Query `-i FRed` against file `fred`.
- **Dependencies:** FS setup + `locate_start`.
- **Integration role:** Basic case-fold behavior test for locate query matching.
- **Risks:** Locale/casefold implementation changes could regress.
- **Study notes:** ASCII-only baseline, no locale complexity here.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/ignore_case1.xo`
- **Purpose:** Expected output for case-insensitive hit.
- **Important symbols/config:** `tmp/subdir/fred`.
- **Dependencies:** Paired `.exp`.
- **Integration role:** Golden file for positive `-i` path.
- **Risks:** None beyond normal output formatting mismatches.
- **Study notes:** Minimal single-result assertion.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/ignore_case2.exp`
- **Purpose:** Ensures case-sensitive default (without `-i`) does not match mismatched case.
- **Important symbols/config:** `locate_start f ... FRed`; `f` implies expected failure/nonzero.
- **Dependencies:** Harness semantics for expected failure + empty output file.
- **Integration role:** Negative control complementing `ignore_case1`.
- **Risks:** If default matching becomes accidentally case-insensitive, this catches it.
- **Study notes:** Strong contrast test: same data/query as case-insensitive case minus `-i`.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/ignore_case2.xo`
- **Purpose:** Expected empty output for `ignore_case2.exp`.
- **Important symbols/config:** Empty file.
- **Dependencies:** Harness compares stdout and status.
- **Integration role:** Encodes “no match” oracle.
- **Risks:** Must align with harness behavior for whitespace/newline handling.
- **Study notes:** Important as explicit empty golden, not implicit omission.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/ignore_case3.exp`
- **Purpose:** Confirms normal case-sensitive exact-case query still works.
- **Important symbols/config:** Query `fred` (same case) without `-i`; includes commented manual commands.
- **Dependencies:** `locate_start`.
- **Integration role:** Sanity check that default matching remains functional while testing case options.
- **Risks:** Commented lines may mislead but do not execute.
- **Study notes:** Forms triad with `ignore_case1/2` (positive `-i`, negative no `-i`, positive exact-case).

### `sources/base-system/findutils/locate/testsuite/locate.gnu/ignore_case3.xo`
- **Purpose:** Expected output for exact-case match.
- **Important symbols/config:** `tmp/subdir/fred`.
- **Dependencies:** Paired `.exp`.
- **Integration role:** Golden for default exact-case behavior.
- **Risks:** Low.
- **Study notes:** Confirms no regression from case-fold code paths.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/littleendian.exp`
- **Purpose:** Verifies reading old-format **little-endian** DB.
- **Important symbols/config:** `locate_from_db p "-r ." "locateddb.old.x86.xi"`.
- **Dependencies:** Fixture `locateddb.old.x86.xi`; harness proc.
- **Integration role:** Complements big-endian test; ensures portable legacy DB support.
- **Risks:** Decoder may only work on host-endian unless explicitly handled.
- **Study notes:** Same expected output as big-endian case.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/littleendian.xo`
- **Purpose:** Expected output for `littleendian.exp`.
- **Important symbols/config:** Same `/tmp/findtest/...` list as big-endian.
- **Dependencies:** Harness diff.
- **Integration role:** Confirms endian-independent semantic decode result.
- **Risks:** Duplicate expected file content across tests may hide fixture-specific nuance, but validates consistency.
- **Study notes:** Useful for comparing cross-endian decode equivalence.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/locateddb.old.powerpc.xi`
- **Purpose:** Binary fixture representing old-format locate DB generated on big-endian platform.
- **Important symbols/config:** Non-text serialized data with encoded path records and compression markers.
- **Dependencies:** Consumed by `bigendian.exp`.
- **Integration role:** Regression corpus for parser compatibility.
- **Risks:** Binary corruption (line-ending conversion, encoding mishandling) will break tests.
- **Study notes:** Treat as opaque test asset; inspect with hex tools if debugging parser failures.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/locateddb.old.x86.xi`
- **Purpose:** Binary fixture for old-format little-endian DB.
- **Important symbols/config:** Opaque serialized locate database bytes.
- **Dependencies:** Consumed by `littleendian.exp`.
- **Integration role:** Validates legacy x86-produced DB ingestion.
- **Risks:** Same binary-file handling risks as powerpc fixture.
- **Study notes:** Compare against powerpc fixture when diagnosing endian decode bugs.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/notexists1.exp`
- **Purpose:** Tests `-E` (print only non-existing paths): existing file should not print.
- **Important symbols/config:** `locate_start f ... "-E fred"`; expects nonzero because no matches.
- **Dependencies:** FS setup and harness failure expectation.
- **Integration role:** Negative branch for inverse existence filter.
- **Risks:** Exit-status semantics are part of contract; behavior change may break scripts.
- **Study notes:** Mirrors `exists1` but inverse predicate.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/notexists1.xo`
- **Purpose:** Expected empty output for `notexists1.exp`.
- **Important symbols/config:** Empty content.
- **Dependencies:** Harness golden.
- **Integration role:** Encodes no-result behavior with `-E`.
- **Risks:** Must align with status expectation in `.exp`.
- **Study notes:** Paired status+stdout assertion matters here.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/notexists2.exp`
- **Purpose:** With `-E`, deleted entry should be printed.
- **Important symbols/config:** Create `fred1`,`fred2`; delete `fred2`; query `-E fred`.
- **Dependencies:** `locate_start` with post-build removal hook.
- **Integration role:** Positive case for inverse existence filter.
- **Risks:** Race with deletion hook or filesystem state can affect determinism.
- **Study notes:** Complement to `exists2` with opposite filter logic.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/notexists2.xo`
- **Purpose:** Expected output listing deleted file.
- **Important symbols/config:** `tmp/subdir/fred2`.
- **Dependencies:** Paired `.exp`.
- **Integration role:** Golden for `-E` positive match.
- **Risks:** Path rendering differences.
- **Study notes:** Confirms only missing entry is returned.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/notexists3.exp`
- **Purpose:** Same as `notexists2`, deleting alternate file.
- **Important symbols/config:** Removes `fred1` instead.
- **Dependencies:** `locate_start`.
- **Integration role:** Guards against positional bias in missing-file selection.
- **Risks:** Iterator/filter bugs may prefer first/last entry incorrectly.
- **Study notes:** Symmetry test increases confidence in per-entry checks.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/notexists3.xo`
- **Purpose:** Expected output for `notexists3.exp`.
- **Important symbols/config:** `tmp/subdir/fred1`.
- **Dependencies:** Harness comparison.
- **Integration role:** Completes `-E` two-entry permutation coverage.
- **Risks:** Low.
- **Study notes:** Direct mirror of `notexists2.xo`.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/regex1.exp`
- **Purpose:** Exercises regex mode behavior and edge patterns.
- **Important symbols/config:** Multiple `locate_textonly` cases for `-r`, `-i -r`, anchors (`$`), bracket expressions, and default query behavior (`?`).
- **Dependencies:** Harness `locate_textonly`; regex engine semantics.
- **Integration role:** Core matcher correctness suite for regex and case-insensitive regex.
- **Risks:** Regex dialect changes or escaping differences can invalidate expectations.
- **Study notes:** Cases 6/7 are especially about bracket-class handling and escaping in Tcl string context.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/slocate.exp`
- **Purpose:** Validates slocate DB handling where one path (`subdia`) is not a prefix of another (`subdir`).
- **Important symbols/config:** `--dbformat=slocate`; wildcard localpaths `tmp/subdi*`; query `-e subdi`.
- **Dependencies:** Slocate-format writer/reader paths + harness.
- **Integration role:** Regression for prefix boundary handling in slocate format.
- **Risks:** Prefix-compression bugs can merge/split nearby lexical prefixes incorrectly.
- **Study notes:** Includes stderr redirection `2>/dev/null`, implying expected benign diagnostics are ignored.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/slocate.xo`
- **Purpose:** Expected result set for slocate prefix-edge test.
- **Important symbols/config:** `tmp/subdia`, `tmp/subdir`, `tmp/subdir/fred`.
- **Dependencies:** Paired `.exp`.
- **Integration role:** Ensures both sibling and descendant paths survive decoding/matching.
- **Risks:** Ordering sensitivity if matcher/sorter changes.
- **Study notes:** Confirms no accidental truncation to one prefix branch.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/space1st.exp`
- **Purpose:** Checks handling of entries beginning with a space character.
- **Important symbols/config:** Input `" fred\n"`; query `-i fred`; expected same line.
- **Dependencies:** `locate_textonly`.
- **Integration role:** Edge-case parser/matcher robustness for leading whitespace in path text.
- **Risks:** Tokenization or trim logic might incorrectly strip leading spaces.
- **Study notes:** Small but important for exact byte-preserving path handling.

### `sources/base-system/findutils/locate/testsuite/locate.gnu/sv-bug-14535.exp`
- **Purpose:** Regression test for case-folding behavior (including UTF-8 locales), likely tied to bug 14535.
- **Important symbols/config:** Procs `selectlocale`, `select_any_locale`; locale preference list; ASCII tests (`a`-`d`); conditional UTF-8 tests (`0`-`3`) for `é/É`.
- **Dependencies:** System `locale -a`; environment mutation `env(LC_ALL)`; harness `locate_textonly`; `warning` proc.
- **Integration role:** Validates locale-aware case-insensitive matching and graceful skip when UTF-8 locale unavailable.
- **Risks:** Host-dependent locale availability makes part of suite conditional; potential nondeterminism across CI images.
- **Study notes:** Test explicitly separates ASCII-only guarantees from locale-dependent Unicode behavior, which is good design for portability.

