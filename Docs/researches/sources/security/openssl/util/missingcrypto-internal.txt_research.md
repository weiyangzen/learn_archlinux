# Research: sources/security/openssl/util/missingcrypto-internal.txt

Source group: `group-027226-002b4ca27a79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/util/add-depends.pl`
- **Purpose:** Rebuilds dependency sections in the configured build file when `.d` files are newer than the build file or stale vs `configdata.pm`.
- **Important symbols/config:** Uses `%config`, `%target`, `%unified_info`; `dep_extension`; producer-specific parsers (`gcc`, `makedepend`, `VMS C`, `VC`, `embarcadero`); `# DO NOT DELETE THIS LINE` sentinel.
- **Dependencies/integration:** Consumes compiler-generated `.d` files, normalizes paths (including generated headers cache), rewrites `$config{build_file}` atomically via temp file.
- **Risks/study notes:** Parsing is compiler-output-format fragile; path canonicalization and case-folding assumptions can mis-handle unusual filesystems; silent skips unless debug is enabled.

### `sources/security/openssl/util/analyze-contention-log.sh`
- **Purpose:** Aggregates lock contention stack traces (from `REPORT_RWLOCK_CONTENTION`) by hashed stack and total latency.
- **Important symbols/config:** Temp workspace; associative arrays `total_latency`, `latency_counts`, `filenames`; SHA1 of normalized stack traces; `dc` for arithmetic.
- **Dependencies/integration:** Uses `awk`, `sed`, `sha1sum`, `dc`; prints ranked contention groups for profiling triage.
- **Risks/study notes:** Heavy use of `ls|for` and unquoted expansions; relies on specific log field positions; SHA1 collisions are unlikely but possible.

### `sources/security/openssl/util/build.info`
- **Purpose:** Build metadata for generating utility scripts.
- **Important symbols/config:** Conditionally generates `shlib_wrap.sh` for Unix build schemes; always generates `wrap.pl`; declares dependency on `../configdata.pm`.
- **Dependencies/integration:** Consumed by OpenSSL unified build system to generate no-install helper scripts.
- **Risks/study notes:** Small but central for script generation correctness across build targets.

### `sources/security/openssl/util/c-compress-test.pl`
- **Purpose:** Regression test harness for `lang-compress.pl` in C mode.
- **Important symbols/config:** Hardcoded input/expected pairs; spawns compressor via `IPC::Open2`; diffs with `Text::Diff`.
- **Dependencies/integration:** Validates comment/whitespace stripping behavior used by checksum/compliance flows.
- **Risks/study notes:** Limited fixture coverage; no explicit nonzero exit on mismatch (prints only), so CI wiring must inspect output.

### `sources/security/openssl/util/cavs-to-evptest.pl`
- **Purpose:** Converts CCM CAVS vectors to OpenSSL `evp_test` format.
- **Important symbols/config:** Parses metadata (`Keylen`, `Alen`, `Plen`, `Tlen`), per-test fields (`Key`, `Nonce`, `Adata`, `CT`, `Payload`, `Result`), emits `Cipher = alg-keylen-mode`.
- **Dependencies/integration:** Pipeline converter for validation test corpus migration.
- **Risks/study notes:** Input regex expects CR at end of key/value lines; malformed/variant CAVS formatting can silently drop fields.

### `sources/security/openssl/util/check-malloc-errs`
- **Purpose:** Heuristic grep check for allocation-without-error-handling patterns.
- **Important symbols/config:** Two `pcregrep -rnM` expressions over `crypto ssl`; exits nonzero when matches exist.
- **Dependencies/integration:** Lightweight static check for code review/CI.
- **Risks/study notes:** Regex heuristics can produce false positives/negatives; relies on `pcregrep` availability.

### `sources/security/openssl/util/check-news-changes.sh`
- **Purpose:** Scans merged PRs in a commit range for likely missing `NEWS.md`/`CHANGES.md` updates.
- **Important symbols/config:** `BASE_REF`, `HEAD_REF`; PR extraction from `git log` “Merged from”; heuristic triggers: `CVE-`, `include/openssl`, `Configure`.
- **Dependencies/integration:** Release-prep audit aid.
- **Risks/study notes:** Depends on merge-message conventions; only reports likely misses, not authoritative policy enforcement.

### `sources/security/openssl/util/checkplatformsyms.pl`
- **Purpose:** Ensures imported undefined symbols in object files are on an allowed platform-symbol list.
- **Important symbols/config:** OS-specific backend: Windows `dumpbin /imports`; others `objdump -t | awk`; compares against expected symbols file.
- **Dependencies/integration:** Platform hygiene gate to avoid accidental external symbol dependencies.
- **Risks/study notes:** Text parsing of tool output is brittle; command injection risk if arguments are untrusted; exit logic is nuanced and easy to misread.

### `sources/security/openssl/util/ck_errf.pl`
- **Purpose:** Validates `XXXerr(...)` macro usage against enclosing function names and known error libraries.
- **Important symbols/config:** Options `-conf`, `-internal`, `-strict`; loads library list from `.ec` file (`L` records); checks `LIB_F_FUNC` naming consistency.
- **Dependencies/integration:** Error API hygiene checker, complementary to `mkerr.pl`.
- **Risks/study notes:** Heuristic function signature detection can miss complex declarations/macros.

### `sources/security/openssl/util/copy.pl`
- **Purpose:** Portable copy utility (not preserving timestamps), with optional CR stripping and exclude regexes.
- **Important symbols/config:** `-stripcr`, `-exclude_re=...`; binary-safe `sysread/syswrite`.
- **Dependencies/integration:** Used by build/install flows where deterministic mtimes and transformations matter.
- **Risks/study notes:** Uses shell `glob` and regex excludes; no explicit error checks on partial writes.

### `sources/security/openssl/util/ctags.sh`
- **Purpose:** Two-pass Universal Ctags wrapper to expand macro definitions during tagging.
- **Important symbols/config:** `CTAGS`, `READTAGS`; generates `.ctags.d/openssl-stage2/50macro-definitons.ctags`; requires `.ctags.d` project config.
- **Dependencies/integration:** Developer tooling quality improvement for navigation/indexing.
- **Risks/study notes:** Falls back when unsupported ctags/readtags; typo in generated filename (“definitons”) is intentional but easy to propagate.

### `sources/security/openssl/util/dofile.pl`
- **Purpose:** Template renderer for generated files via `OpenSSL::Template`.
- **Important symbols/config:** Requires `-Mconfigdata`; options `-o` originator, `-i` in-place suffix behavior; injects `config/target/disabled/withargs/unified_info`.
- **Dependencies/integration:** Core codegen utility in build pipeline.
- **Risks/study notes:** Optional `-s` path `eval`s Perl content (powerful but risky); template errors are callback-driven.

### `sources/security/openssl/util/echo.pl`
- **Purpose:** Minimal `echo` replacement with `-n` support.
- **Important symbols/config:** `Getopt::Std` `-n`; prints joined argv.
- **Dependencies/integration:** Portable command helper for make/build scripts.
- **Risks/study notes:** Intentionally simple; little risk.

### `sources/security/openssl/util/err-to-raise`
- **Purpose:** Source rewrite helper converting `XXXerr(...,` calls to `ERR_raise(ERR_LIB_XXX,`.
- **Important symbols/config:** Single regex substitution for in-place perl editing.
- **Dependencies/integration:** Mechanical migration aid toward modern error API.
- **Risks/study notes:** Pattern is intentionally narrow; requires pre-normalization (`merge-err-lines`) and manual review.

### `sources/security/openssl/util/find-doc-nits`
- **Purpose:** Comprehensive documentation lint/audit tool for POD manuals, links, symbols, options, history, and env-var coverage.
- **Important symbols/config:** Many modes (`-a/-c/-l/-n/-u/-v/-i` etc.); loads `configdata`, `.num/.syms`, `missing*.txt`; validates NAME/SYNOPSIS/OPTIONS/HISTORY/link structure and policy wording.
- **Dependencies/integration:** Central docs quality and API-doc completeness checker.
- **Risks/study notes:** Large heuristic surface can yield edge-case false positives; runtime depends on repo scale and git availability.

### `sources/security/openssl/util/find-unused-errs`
- **Purpose:** Finds likely unused `_F_` / `_R_` error defines and removes matching lines from files.
- **Important symbols/config:** Modes `-f`, `-e/-r`, default both; uses temporary files and `git grep`.
- **Dependencies/integration:** Cleanup utility for stale error codes.
- **Risks/study notes:** Destructive line-based edits, no line-wrap awareness, manual cleanup expected.

### `sources/security/openssl/util/fips-checksums.sh`
- **Purpose:** Computes canonicalized SHA-256 checksums for FIPS-relevant source inputs.
- **Important symbols/config:** Language-sensitive normalization via `lang-compress.pl`; `unifdef -DFIPS_MODULE=1` for C; `openssl sha256 -r` output adjusted to filename format.
- **Dependencies/integration:** Supports FIPS integrity material generation.
- **Risks/study notes:** Requires external tools (`unifdef`, `openssl`); normalization choices directly affect reproducibility.

### `sources/security/openssl/util/fix-deprecation`
- **Purpose:** Rewrites `DEPRECATEDIN_x_y[_z](...)` declarations into `OSSL_DEPRECATEDIN_*` forms with grouped CPP guards.
- **Important symbols/config:** Recursive-paren regex engine; guard management per version (`OPENSSL_NO_DEPRECATED_<ver>`); preserves preprocessor indentation.
- **Dependencies/integration:** One-off migration/refactoring tool for headers.
- **Risks/study notes:** Regex-heavy source transformation; should be run with diff review.

### `sources/security/openssl/util/fix-includes`
- **Purpose:** Bulk-applies include/path naming migrations across source/docs.
- **Important symbols/config:** `find ... -exec sed -f util/fix-includes.sed`.
- **Dependencies/integration:** Mass rename helper during include layout refactors.
- **Risks/study notes:** Broad file targeting includes docs/config; review needed to catch unintended textual replacements.

### `sources/security/openssl/util/fix-includes.sed`
- **Purpose:** Sed rule set for include/header path migration.
- **Important symbols/config:** Rewrites `internal/*_int.h` and `*_locl.h` patterns, `openssl/ossl_typ.h -> openssl/types.h`, specific internal header mappings.
- **Dependencies/integration:** Consumed by `fix-includes`.
- **Risks/study notes:** Contains hardcoded pattern list (including odd placeholder like `foobar`), so drift is likely over time.

### `sources/security/openssl/util/help.pl`
- **Purpose:** Parses `make` files for `##` help annotations and prints colorized target help.
- **Important symbols/config:** Regex split on `:.*##`; section headings via `##@`.
- **Dependencies/integration:** Developer UX helper for make targets.
- **Risks/study notes:** Assumes annotation convention; ANSI escapes may be undesirable in some terminals.

### `sources/security/openssl/util/indent.pro`
- **Purpose:** Canonical GNU `indent` configuration, including extensive `-T` type-name list.
- **Important symbols/config:** Formatting flags (`-br`, `-i4`, `-l80`, etc.) and huge custom type vocabulary to avoid mis-indentation.
- **Dependencies/integration:** Style normalization for legacy formatting workflows.
- **Risks/study notes:** Stale type list can reduce formatting quality; modern projects may prefer clang-format.

### `sources/security/openssl/util/lang-compress.pl`
- **Purpose:** Language-aware source “compression” (strip comments/empty lines/extra spaces while preserving semantic strings) for `C`, `S`, and `perl`.
- **Important symbols/config:** Mode switch on first arg; recursive regexes for preserved literals/heredocs; debug tracing via `DEBUG`.
- **Dependencies/integration:** Used by FIPS checksum pipeline and tests.
- **Risks/study notes:** Regex parser is heuristic, not full grammar; edge syntax can break preservation guarantees.

### `sources/security/openssl/util/libssl.num`
- **Purpose:** Ordinal/symbol manifest for libssl exports.
- **Important symbols/config:** Format: `<symbol> <ordinal> <version> <attributes>`; feature tags like `QUIC`, `ECH`, `DEPRECATEDIN_*`, `PSK`, etc.
- **Dependencies/integration:** Source of truth for export generation/checking (`mkdef.pl`, `mknum.pl`, doc audits).
- **Risks/study notes:** Ordinal stability is ABI-critical; accidental renumbering or feature tag mistakes can break compatibility.

### `sources/security/openssl/util/lock-contention-graph.sh`
- **Purpose:** Generates per-thread step-function contention timeline and plots via gnuplot.
- **Important symbols/config:** Parses “lock blocked” logs; computes block/unblock points; optional labels; emits gnuplot script.
- **Dependencies/integration:** Runtime contention visualization aid.
- **Risks/study notes:** Assumes fixed log field positions; several unquoted expansions; hardcoded plot ranges/yrange may hide data.

### `sources/security/openssl/util/markdownlint.rb`
- **Purpose:** Repository markdownlint policy configuration.
- **Important symbols/config:** Enables all rules then customizes/excludes many IDs (MD007, MD013, MD004, etc.); enforces header/code-block styles.
- **Dependencies/integration:** Used by markdown linting workflows.
- **Risks/study notes:** Large exclude list implies style policy is selective and partly workaround-driven.

### `sources/security/openssl/util/merge-err-lines`
- **Purpose:** Merges split `XXXerr(` call lines to prep for automated migrations.
- **Important symbols/config:** Detects unfinished `err(` line, concatenates with next line.
- **Dependencies/integration:** Pre-step for `err-to-raise`.
- **Risks/study notes:** Narrow heuristic; only handles simple 2-line splits.

### `sources/security/openssl/util/missingcrypto-internal.txt`
- **Purpose:** Allowlist of internal crypto symbols intentionally missing docs.
- **Important symbols/config:** Section-3 symbol names (e.g., `WPACKET*`, `asn1_d2i_read_bio`).
- **Dependencies/integration:** Loaded by `find-doc-nits` (`loadmissing`) to suppress expected gaps.
- **Risks/study notes:** Must be curated to avoid masking real documentation regressions.

### `sources/security/openssl/util/missingcrypto.txt`
- **Purpose:** Large allowlist of public libcrypto names currently undocumented.
- **Important symbols/config:** Thousands of `(3)/(7)` entries across subsystems (ASN1, BIO, BN, CMS, EVP, X509, etc.).
- **Dependencies/integration:** Baseline suppression for `find-doc-nits -u/-v`.
- **Risks/study notes:** High volume indicates doc debt; stale entries can hide progress/regressions.

### `sources/security/openssl/util/missingmacro.txt`
- **Purpose:** Allowlist of macro-style APIs missing docs, used for “new undocumented” checks.
- **Important symbols/config:** Includes legacy/deprecated/internal-ish macros and helper macros (stack/lhash/SSL compat macros).
- **Dependencies/integration:** Used by `find-doc-nits` macro/history checks.
- **Risks/study notes:** Commit-era snapshot note suggests periodic refresh is needed.

### `sources/security/openssl/util/missingssl-internal.txt`
- **Purpose:** Placeholder allowlist for internal libssl undocumented symbols.
- **Important symbols/config:** Currently empty.
- **Dependencies/integration:** Still loaded by doc-nit tooling for symmetry with other missing lists.
- **Risks/study notes:** Empty file is intentional; if internal APIs expand, this may need updates.

### `sources/security/openssl/util/missingssl.txt`
- **Purpose:** Allowlist of public libssl symbols missing docs (snapshot from 2019).
- **Important symbols/config:** Entries include SRP, compression, callbacks, legacy helpers.
- **Dependencies/integration:** Suppression input to `find-doc-nits`.
- **Risks/study notes:** Old timestamp in comment suggests potential drift with current API state.

### `sources/security/openssl/util/mk-fipsmodule-cnf.pl`
- **Purpose:** Generates FIPS provider config section including module HMAC and strict policy toggles.
- **Important symbols/config:** CLI `--key`, `--module`, `--section_name`; computes `module-mac` via `hmac_sha256_hex`; emits many `*-check` controls.
- **Dependencies/integration:** Produces install-time FIPS module config fragments.
- **Risks/study notes:** Sensitive to correct key/module input; typoed variable `drgb_no_trunc_dgst` maps to output key `drbg-no-trunc-md` (works but worth noting).

### `sources/security/openssl/util/mkbuildinf.pl`
- **Purpose:** Emits C source defining build metadata (`PLATFORM`, `DATE`, `compiler_flags`).
- **Important symbols/config:** Reproducible date via `SOURCE_DATE_EPOCH`; compiler flags encoded as char array to avoid long C90 string literal limits.
- **Dependencies/integration:** Compiled into binaries for `OpenSSL_version` build info reporting.
- **Risks/study notes:** Correct escaping is critical; metadata changes can affect reproducibility.

### `sources/security/openssl/util/mkdef.pl`
- **Purpose:** Generates platform-specific export definition/version scripts from ordinals data.
- **Important symbols/config:** Key args `--name --ordinals --OS --type`; feature/platform filtering; writers for Linux/Solaris/AIX/VMS/Windows/NonStop; supports shlib variant symbol namespace.
- **Dependencies/integration:** Core ABI/export build step for shared libs/modules.
- **Risks/study notes:** High impact on linker behavior and ABI; OS-specific writers are complex and easy to regress.

### `sources/security/openssl/util/mkdir-p.pl`
- **Purpose:** Portable recursive directory creation (`mkdir -p` behavior).
- **Important symbols/config:** Recursive `do_mkdir_p`; strips trailing slashes; race-tolerant check after mkdir failure.
- **Dependencies/integration:** Used where shell `mkdir -p` portability is uncertain.
- **Risks/study notes:** Simple and robust; limited to basic UNIX-like path handling.

### `sources/security/openssl/util/mkerr.pl`
- **Purpose:** Scans sources for reason codes and regenerates error headers/C tables/state files.
- **Important symbols/config:** Modes `-internal`, `-module`, `-rebuild`, `-reindex`, `-unref`; parses `.ec` config (`L/R/S` records); updates reason-code allocations.
- **Dependencies/integration:** Central error-code generation pipeline for libcrypto/libssl/providers.
- **Risks/study notes:** Generates authoritative headers/sources; misconfiguration can renumber/break error mappings; includes destructive rewrites.

### `sources/security/openssl/util/mkinstallvars.pl`
- **Purpose:** Emits Perl module `OpenSSL::safe::installdata` from install path variables.
- **Important symbols/config:** Normalizes absolute/subdir variables (`PREFIX`, `LIBDIR`, `BINDIR`, etc.); emits both absolute and relative forms (`*_REL_*`).
- **Dependencies/integration:** Used by install-time tooling needing canonical path metadata.
- **Risks/study notes:** Relies on correct variable injection from Makefile/environment; unknown/missing vars only warn.

### `sources/security/openssl/util/mknum.pl`
- **Purpose:** Updates/checks ordinal files by parsing headers/symhacks and reconciling symbol set.
- **Important symbols/config:** `--ordinals`, `--symhacks`, `--version`, `--exist`, `--renumber`; uses `OpenSSL::Ordinals` + `OpenSSL::ParseC`.
- **Dependencies/integration:** Maintains `.num` export manifests and ordinal assignment lifecycle.
- **Risks/study notes:** `--renumber` is potentially ABI-disruptive; parsing conditions/macros can miss unusual declarations.

### `sources/security/openssl/util/mkpod2html.pl`
- **Purpose:** Converts POD docs to HTML with OpenSSL-specific link rewriting.
- **Important symbols/config:** Requires `-i -o -t -r`; uses `Pod::Html`; rewrites man.he.net links to local relative HTML.
- **Dependencies/integration:** Documentation build step.
- **Risks/study notes:** Post-processing assumes specific external link format.

### `sources/security/openssl/util/mkrc.pl`
- **Purpose:** Generates Windows `.rc` VERSIONINFO resource content.
- **Important symbols/config:** Reads `configdata` version fields; maps filename heuristic to app vs dll metadata; reproducible year via `SOURCE_DATE_EPOCH`.
- **Dependencies/integration:** Windows build metadata embedding.
- **Risks/study notes:** Filename-based app/dll detection is heuristic.

### `sources/security/openssl/util/mktar.sh`
- **Purpose:** Creates release tarball from git using version data.
- **Important symbols/config:** Sources `VERSION.dat`; supports `--name` and `--tarfile`; uses `git archive --worktree-attributes`.
- **Dependencies/integration:** Release packaging helper.
- **Risks/study notes:** Depends on `.gitattributes` correctness and git metadata.

### `sources/security/openssl/util/opensslwrap.sh`
- **Purpose:** Wrapper to run built `openssl` binary with appropriate module/path environment.
- **Important symbols/config:** Sets `OPENSSL_MODULES` when providers dir exists; Windows `.exe` path handling; optional `shlib_wrap.sh`.
- **Dependencies/integration:** Test/dev runtime launcher in build trees.
- **Risks/study notes:** Environment/path behavior varies by platform; historical compatibility logic is nontrivial.

### `sources/security/openssl/util/other-internal.syms`
- **Purpose:** Internal symbol declaration file for non-public exports and metadata.
- **Important symbols/config:** Symbol + kind records (`datatype`, `define`, `internal`), e.g., `DEFINE_SPARSE_ARRAY_OF`, `asn1_d2i_read_bio`.
- **Dependencies/integration:** Consumed by ordinal/doc tooling (`mknum`, `find-doc-nits` state loading).
- **Risks/study notes:** Classification accuracy matters for export/docs checks; small file but semantically important.

