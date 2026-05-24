# Research: sources/base-system/coreutils/tests/cksum/cksum-base64-untagged.sh

Source group: `group-001177-ccf2ce16a5ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/tests/cksum/b2sum.sh`
- **Purpose:** Regression/compatibility tests for BLAKE2b via both `b2sum` and `cksum -a blake2b`.
- **Important symbols/config:** `for prog in 'b2sum' 'cksum -a blake2b'`; `-l` length checks (0,128 and invalid values); `--tag/--untagged`; `--strict -c`; `$UINTMAX_OFLOW` from `getlimits_`.
- **Dependencies:** `tests/init.sh` helpers (`returns_`, `compare`, `framework_failure_`), `sed`, `tr`, `tee`, `cut`.
- **Integration role:** Ensures output/check format interoperability (GNU tag style, OpenSSL-style tags, untagged mode), correctness of known digest, and CLI diagnostics.
- **Risks covered:** Historical segfault/read-overrun regressions, incorrect multi-`-l` handling, missing bounds checks for length > 512.
- **Study notes:** Good map of expected error text contracts; note intentional normalization for Cygwin `*` binary marker.

## FILE: `sources/base-system/coreutils/tests/cksum/cksum-a.sh`
- **Purpose:** Validates `cksum --algorithm` parity against legacy dedicated tools (`md5sum`, `sha*sum`, `sum`, `b2sum`).
- **Important symbols/config:** `input_options` matrix; loop over `-b/-t`; `--untagged`; SHA2 alias tests (`--algorithm=sha2 --length=$bits`); option-conflict checks.
- **Dependencies:** `tests/init.sh`, external hash tools in PATH, `compare`, `returns_`, `grep`.
- **Integration role:** Defines dispatch/translation behavior for `cksum` as umbrella frontend across checksum families.
- **Risks covered:** Algorithm abbreviation ambiguity, invalid option combos (`--text --tag`), binary-indicator state bugs across option order.
- **Study notes:** Distinguishes check-capable vs non-check-capable algorithms (e.g., BSD/SYSV/CRC legacy formats).

## FILE: `sources/base-system/coreutils/tests/cksum/cksum-base64-untagged.sh`
- **Purpose:** Confirms `cksum --check` can infer digest length from **base64 untagged** checksums.
- **Important symbols/config:** Iterates `sha2`/`sha3` lengths 224/256/384/512; BLAKE2b variable lengths; malformed/truncated base64 negative test.
- **Dependencies:** `tests/init.sh`, `sed`, `compare`, `returns_`.
- **Integration role:** Guards parser logic for length inference when tag metadata is absent.
- **Risks covered:** Accepting invalid base64 length shapes; failure to infer valid lengths.
- **Study notes:** Error contract is strict: “no properly formatted checksum lines found”.

## FILE: `sources/base-system/coreutils/tests/cksum/cksum-base64.pl`
- **Purpose:** Broad Perl test matrix for `cksum --base64` generation/checking across many algorithms.
- **Important symbols/config:** `@pairs` expected base64 vectors; `fmt()` normalizes naming quirks (`BLAKE2b`, `SHA3-512`, `SHA512`); tests for stripped `=` padding and NUL-input robustness.
- **Dependencies:** Perl `run_tests` harness, locale forced to `C`, shell backtick call `cksum --help`.
- **Integration role:** Canonical compatibility suite for base64 mode and algorithm-name presentation.
- **Risks covered:** Parser acceptance of malformed padded digests, past read-buffer overrun scenario, help-output drift vs tested algorithms.
- **Study notes:** Includes self-consistency assertion: algorithms listed in `--help` must match `@pairs`.

## FILE: `sources/base-system/coreutils/tests/cksum/cksum-c.sh`
- **Purpose:** Deep validation of `cksum --check` behavior (formats, errors, warnings, status modes, missing files, I/O faults).
- **Important symbols/config:** Builds mixed `CHECKSUMS`; exercises `--strict`, `--warn`, `--status`, `--ignore-missing`, multi-file checking, signed-file preamble handling, strace fault injection.
- **Dependencies:** `tests/init.sh`, `shuf`, `awk`, `sed`, `grep`, optional `strace` (`uses_strace_`).
- **Integration role:** Defines user-visible verification semantics and diagnostics for real-world checksum files.
- **Risks covered:** Prior version regressions (invalid SHA2 lengths, base64/tag parsing gap), incorrect warning counts, incorrect status suppression, unreadable-file handling.
- **Study notes:** This is the primary contract test for check-mode UX and error text stability.

## FILE: `sources/base-system/coreutils/tests/cksum/cksum-raw.sh`
- **Purpose:** Verifies `cksum --raw` binary digest output and conversion equivalence to textual output.
- **Important symbols/config:** `digest_types` table mapping algo to `od` format (`u2`,`u4`,`x1`) and supported lengths; converts raw bytes with big-endian `od`.
- **Dependencies:** `tests/init.sh`, `od`, `tr`, `cut`, `date`.
- **Integration role:** Ensures machine-readable raw mode is correct for all supported digests/lengths.
- **Risks covered:** Endianness/output-width mismatches, unsupported option combinations (`--base64 --raw`), multi-file raw misuse.
- **Study notes:** BSD checksum requires left-zero padding in comparison path.

## FILE: `sources/base-system/coreutils/tests/cksum/cksum-sha3.sh`
- **Purpose:** SHA-3 focused coverage for `cksum -a sha3` generation, checking, and length validation.
- **Important symbols/config:** Length set restricted to 224/256/384/512; tag+OpenSSL style check parsing; invalid lengths loop includes `$UINTMAX_OFLOW`.
- **Dependencies:** `tests/init.sh`, `getlimits_`, `sed`, `tee`, `tr`.
- **Integration role:** Encodes SHA-3-specific policy distinct from BLAKE2b’s flexible length model.
- **Risks covered:** Unsupported truncation acceptance, broken length validation in check mode, regression around last-specified `-l`.
- **Study notes:** Explicitly checks that `--check` still validates `--length` argument constraints.

## FILE: `sources/base-system/coreutils/tests/cksum/cksum.sh`
- **Purpose:** Core CRC/CRC32b correctness and hardware-path invariance tests for `cksum`.
- **Important symbols/config:** `GLIBC_TUNABLES` toggles CPU features (`AVX512F/AVX2/AVX/PMULL`) and verifies identical outputs; `crc_check()` helper.
- **Dependencies:** `tests/init.sh`, `stat`, `seq`, `printf`, glibc hwcaps tunables.
- **Integration role:** Protects scalar/SIMD implementation parity and `--debug` hardware-report behavior.
- **Risks covered:** CPU-dispatch-dependent wrong checksums, boundary bugs around 32B/128B/65K buffers.
- **Study notes:** Includes crafted file sizes to force different folding and buffer-transition paths.

## FILE: `sources/base-system/coreutils/tests/cksum/md5sum-bsd.sh`
- **Purpose:** MD5 BSD format coverage: alternate (`md5 -r`) and traditional tagged BSD formats.
- **Important symbols/config:** transforms GNU output to BSD alternate (`sed 's/  / /'`); strict checking on both formats; option exclusivity checks (`--tag` with `--check`/`--text`).
- **Dependencies:** `tests/init.sh`, `sed`, `tail`, `touch`, `compare`.
- **Integration role:** Compatibility bridge with BSD/OpenSSL-style checksum files and escaped filename extensions.
- **Risks covered:** Ambiguous format auto-detection, malformed header misclassification, escaping regressions for special filenames.
- **Study notes:** Documents caveat: per-run only single checksum format is supported.

## FILE: `sources/base-system/coreutils/tests/cksum/md5sum-newline.pl`
- **Purpose:** Tests newline-containing filenames for `md5sum` text and `--zero` output modes.
- **Important symbols/config:** Uses `touch "a\nb"` via `system`; expected escaped output in text mode and NUL-terminated output with `--zero`.
- **Dependencies:** Perl harness, `CuSkip`, `run_tests`.
- **Integration role:** Verifies pathname escaping/serialization correctness for unsafe filename characters.
- **Risks covered:** Incorrect newline escaping, wrong record delimiter behavior.
- **Study notes:** Skips gracefully if platform cannot create newline-containing filenames.

## FILE: `sources/base-system/coreutils/tests/cksum/md5sum-parallel.sh`
- **Purpose:** Ensures md5 output lines are emitted atomically under parallel execution.
- **Important symbols/config:** `xargs -P2` parallel runs; validates every line matches checksum pattern and stderr is empty.
- **Dependencies:** `tests/init.sh`, `find`, `xargs`, `sed`, `grep`.
- **Integration role:** Concurrency robustness check for CLI output buffering/writes.
- **Risks covered:** Interleaved/garbled lines from concurrent processes.
- **Study notes:** Uses tripled file list (`find tmp tmp tmp`) to increase concurrent output volume.

## FILE: `sources/base-system/coreutils/tests/cksum/md5sum.pl`
- **Purpose:** Comprehensive md5 functional and check-mode behavior matrix.
- **Important symbols/config:** `@Tests` includes known vectors, strict/warn/quiet/status modes, BSD/OpenSSL-format acceptance, `--ignore-missing`, malformed lines, NUL-in-checksum regression.
- **Dependencies:** Perl harness `run_tests`, C locale, shared sum-driver behavior.
- **Integration role:** Main contract suite for md5sum CLI semantics and diagnostics.
- **Risks covered:** State-tracking bugs across mixed pass/fail lines, parser ambiguities, incorrect warning summaries, historical regressions.
- **Study notes:** Inserts `--text` automatically for non-check cases, making expectations explicit.

## FILE: `sources/base-system/coreutils/tests/cksum/sha1sum-vec.pl`
- **Purpose:** Large SHA-1 vector verification using compressed bit-pattern descriptions.
- **Important symbols/config:** Massive `@Tests`; `binary_expand()` parses run-length bit toggles (`n b counts ... ^`) and packs bits via `pack("B*")`.
- **Dependencies:** Perl harness, `run_tests`, C locale.
- **Integration role:** High-coverage correctness oracle beyond simple textual vectors.
- **Risks covered:** Bitstream parsing mistakes, SHA-1 core computation errors across many structured inputs.
- **Study notes:** This file is both data-heavy and logic-bearing; `binary_expand` input validation (`^`, count checks) is critical.

## FILE: `sources/base-system/coreutils/tests/cksum/sha1sum.pl`
- **Purpose:** Standard SHA-1 vectors + format/check compatibility tests.
- **Important symbols/config:** RFC-style vectors including million-`a`; escape-path tests; BSD/OpenSSL check-format acceptance/rejection matrix.
- **Dependencies:** Perl harness, C locale.
- **Integration role:** Baseline SHA-1 CLI behavior suite parallel to md5 tests.
- **Risks covered:** Cross-driver parser bleed (accepting wrong BSD type), malformed BSD line handling.
- **Study notes:** Explicitly asserts sha1sum should not accept MD5-formatted checksums.

## FILE: `sources/base-system/coreutils/tests/cksum/sha224sum.pl`
- **Purpose:** SHA-224 known-answer tests.
- **Important symbols/config:** Three canonical vectors (`abc`, long test string, million `a`); auto `--text` insertion.
- **Dependencies:** Perl harness.
- **Integration role:** Minimal correctness gate for SHA-224 driver.
- **Risks covered:** Digest core mismatch.
- **Study notes:** Focused KAT-only suite, no check-mode format permutations.

## FILE: `sources/base-system/coreutils/tests/cksum/sha256sum.pl`
- **Purpose:** SHA-256 known-answer tests including empty input baseline.
- **Important symbols/config:** `sha_degenerate` empty digest; vectors for `a`, `abc`, long string, million `a`.
- **Dependencies:** Perl harness.
- **Integration role:** Baseline correctness for sha256sum driver.
- **Risks covered:** Core digest algorithm regressions.
- **Study notes:** Mirrors structure of other SHA* KAT suites for consistency.

## FILE: `sources/base-system/coreutils/tests/cksum/sha384sum.pl`
- **Purpose:** SHA-384 known-answer test set.
- **Important symbols/config:** Empty digest + standard NIST vectors including long multi-block string and million `a`.
- **Dependencies:** Perl harness.
- **Integration role:** Correctness gate for sha384sum.
- **Risks covered:** SHA-384 implementation drift.
- **Study notes:** Same harness pattern as sha256/sha512 simplifies maintenance.

## FILE: `sources/base-system/coreutils/tests/cksum/sha512sum.pl`
- **Purpose:** SHA-512 known-answer test set.
- **Important symbols/config:** Empty digest + standard short/long/million-`a` vectors.
- **Dependencies:** Perl harness.
- **Integration role:** Correctness gate for sha512sum.
- **Risks covered:** SHA-512 core computation regressions.
- **Study notes:** Uses classic NIST vectors, making external cross-check straightforward.

## FILE: `sources/base-system/coreutils/tests/cksum/sm3sum.pl`
- **Purpose:** Tests SM3 via `cksum -a sm3` (not separate `sm3sum` binary).
- **Important symbols/config:** Inserts `--untagged --text -a sm3` for all tests; includes empty/short/long/million-`a` vectors.
- **Dependencies:** Perl harness, `cksum` algorithm dispatch.
- **Integration role:** Validates SM3 integration inside generic `cksum` frontend.
- **Risks covered:** Algorithm dispatch or SM3 implementation mismatch.
- **Study notes:** Naming (`$sha_degenerate`) is legacy variable style; functionally SM3-specific.

## FILE: `sources/base-system/coreutils/tests/cksum/sum-sysv.sh`
- **Purpose:** Verifies `sum -s` behavior when byte-sum exceeds 32-bit range.
- **Important symbols/config:** Forces `LC_ALL=C`; Perl-generated large `0xFF` streams around `2^32/255` threshold.
- **Dependencies:** `tests/init.sh`, required Perl (`require_perl_`), `sum`.
- **Integration role:** Overflow/wraparound correctness for SysV sum mode.
- **Risks covered:** 32-bit overflow mis-handling in accumulator logic.
- **Study notes:** Two adjacent-size cases validate wrap boundary exactly.

## FILE: `sources/base-system/coreutils/tests/cksum/sum.pl`
- **Purpose:** Functional tests for `sum` in both default (`-r` BSD) and SysV (`-s`) modes.
- **Important symbols/config:** `@Tests` includes classic textual vectors and 1K/2K repeated-char cases for block count differences.
- **Dependencies:** Perl harness, C locale.
- **Integration role:** Baseline behavior/format verification for `sum` utility.
- **Risks covered:** Wrong checksum formula selection, incorrect block count/report formatting.
- **Study notes:** Good quick reference for expected output schemas between `-r` and `-s`.

