# Research: sources/base-system/curl/scripts/extract-unit-protos

Source group: `group-001367-7510651fb6ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/scripts/.checksrc`
- **Purpose:** Local `checksrc.pl` policy override.
- **Key config:** `allowfunc printf` removes `printf` from banned-function checks in this subtree.
- **Integration role:** Fine-grained lint tuning without changing global `checksrc.pl` defaults.
- **Risks/study notes:** Local relaxations can hide style/security drift if overused; track why each override exists.

## FILE: `sources/base-system/curl/scripts/CMakeLists.txt`
- **Purpose:** CMake-side generation/install of curl shell completion scripts.
- **Key config/symbols:** `CURL_COMPLETION_FISH`, `CURL_COMPLETION_ZSH`, `Perl_FOUND`, `CURL_DISABLE_INSTALL`, `CURL_COMPLETION_*_DIR`; custom targets `curl-completion-fish` and `curl-completion-zsh`.
- **Dependencies:** Perl + `completion.pl`; optional `PkgConfig` lookup for fish completion dir.
- **Integration role:** Keeps completion artifacts aligned with docs/cmdline options in CMake builds.
- **Risks/study notes:** Silent no-install if target dir unresolved; cross-compiling/install-prefix detection can change path behavior.

## FILE: `sources/base-system/curl/scripts/Makefile.am`
- **Purpose:** Autotools counterpart for scripts packaging, completion generation, and installation.
- **Key config:** `EXTRA_DIST`, `dist_bin_SCRIPTS = wcurl`, conditional `USE_ZSH_COMPLETION` / `USE_FISH_COMPLETION`, `CLEANFILES`.
- **Dependencies:** Perl for `completion.pl`; Automake substitution vars `@ZSH_FUNCTIONS_DIR@`, `@FISH_FUNCTIONS_DIR@`.
- **Integration role:** Ensures script distribution and completion generation in autotools workflow.
- **Risks/study notes:** Parallel maintenance with CMake logic can drift (feature/path mismatches).

## FILE: `sources/base-system/curl/scripts/badwords`
- **Purpose:** Style/language lint for bad terms across docs and selected source files.
- **Key symbols/config:** `srcline()` state machine strips code/comments context; regex sets `re_ci`, `re_cs`, `re_wl`; whitelist scopes by dir/file.
- **Dependencies:** Perl core + `git ls-files`.
- **Integration role:** Enforces wording consistency via `badwords.txt` mappings and allowlists.
- **Risks/study notes:** Regex heuristics can miss/false-positive edge cases; only checks first match per line block pattern.

## FILE: `sources/base-system/curl/scripts/badwords-all`
- **Purpose:** Wrapper entrypoint to run `badwords` with project-standard file masks.
- **Key config:** Changes to repo root, executes `scripts/badwords scripts/badwords.txt ...`.
- **Dependencies:** `badwords` script + git-aware file selection within it.
- **Integration role:** Stable CI/local command for wording policy checks.
- **Risks/study notes:** Coverage limited to provided masks; adding new doc/source areas requires mask updates.

## FILE: `sources/base-system/curl/scripts/badwords.txt`
- **Purpose:** Canonical bad-term replacement and whitelist policy file.
- **Key config:** `bad:correct` (case-insensitive), `bad=correct` (case-sensitive), `---word` and `---:path:word` whitelists.
- **Integration role:** Data source consumed by `badwords`; centralizes editorial guidance.
- **Risks/study notes:** Some entries are subjective (“rewrite somehow”) and can produce noisy guidance.

## FILE: `sources/base-system/curl/scripts/cd2cd`
- **Purpose:** Normalize/upgrade curldown metadata/body formatting (optionally in-place).
- **Key behavior:** Validates required header fields (`Title`, `Section`, `See-also`, copyright/SPDX), sorts `See-also`, trims excess blank lines.
- **Dependencies:** Perl + POSIX `strftime`, `SOURCE_DATE_EPOCH` support.
- **Integration role:** Pre-clean step for doc consistency before further transforms.
- **Risks/study notes:** In-place mode ignores per-file errors in multi-file runs; unrecognized header lines are warning-only.

## FILE: `sources/base-system/curl/scripts/cd2nroff`
- **Purpose:** Convert curldown docs to nroff/manpage format with validation.
- **Key symbols/config:** Header validation (`Title/Section/Source/Added-in/Protocol/TLS-backend`), `%PROTOCOLS%` and `%AVAILABILITY%` generated sections.
- **Dependencies:** Perl, known protocol/TLS allowlists embedded in script.
- **Integration role:** Core generator for curl/libcurl man pages.
- **Risks/study notes:** Strict parser exits on many formatting issues; markdown edge cases and escaping rules are easy to break.

## FILE: `sources/base-system/curl/scripts/cdall`
- **Purpose:** Batch runner to convert all `.md` files in given dirs using `cd2nroff`.
- **Dependencies:** Perl + `scripts/cd2nroff`.
- **Integration role:** Convenience automation for bulk manpage generation.
- **Risks/study notes:** Minimal error handling; assumes `scripts/cd2nroff` relative path and current working layout.

## FILE: `sources/base-system/curl/scripts/checksrc-all.pl`
- **Purpose:** Run `checksrc.pl` over all C/H sources grouped by directory.
- **Key behavior:** Uses git index when available; excludes generated/test-data patterns; per-dir invocation.
- **Dependencies:** Perl modules `File::Find`, `Cwd`, git.
- **Integration role:** Project-wide style gate entrypoint.
- **Risks/study notes:** Directory-level batching can hide global context; custom exclusions must stay in sync with tree changes.

## FILE: `sources/base-system/curl/scripts/checksrc.pl`
- **Purpose:** Main C style/static-policy linter with extensive rules and banlists.
- **Key symbols/config:** `banfunc` table, warning catalog (`%warnings`, extended warnings), inline `!checksrc!` enable/disable scopes, `.checksrc`/`checksrc.skip` support.
- **Dependencies:** Perl; optional git for copyright-year logic.
- **Integration role:** Enforces codebase-specific style, API safety conventions, and banned patterns.
- **Risks/study notes:** Regex-heavy parser is heuristic (not AST); rule interactions and suppressions can be subtle, so false positives/negatives are expected.

## FILE: `sources/base-system/curl/scripts/cmakelint.sh`
- **Purpose:** Run `cmake-lint` across CMake files with curl-specific naming/style thresholds.
- **Key config:** Extensive `--*-pattern` rules, metrics caps (`--max-branches`, `--max-statements`, etc.), disabled code `C0113`.
- **Dependencies:** `cmake-lint` (cmakelang), git/find/xargs.
- **Integration role:** CMake hygiene gate consistent with project conventions.
- **Risks/study notes:** `xargs` path-space caveat acknowledged; rule set can become stale with CMake style evolution.

## FILE: `sources/base-system/curl/scripts/completion.pl`
- **Purpose:** Generate fish or zsh completion definitions from option docs.
- **Key behavior:** Parses curldown headers in `docs/cmdline-opts/*.md` (`Short/Long/Arg/Help`), shell-specific rendering and escaping.
- **Dependencies:** Perl `Getopt::Long`, `Pod::Usage`.
- **Integration role:** Single source-of-truth completion generation from documentation metadata.
- **Risks/study notes:** Tight coupling to doc header format; malformed option docs hard-fail generation.

## FILE: `sources/base-system/curl/scripts/contributors.sh`
- **Purpose:** Produce contributor line(s) for release notes from git history plus existing notes.
- **Key behavior:** Merges logs from curl and optional `curl-www`, normalizes names, filters via `docs/THANKS-filter`, wraps for `RELEASE-NOTES` format.
- **Dependencies:** git, grep/sed/awk/sort.
- **Integration role:** Release process support for contributor attribution.
- **Risks/study notes:** Name normalization is heuristic; duplicate/alias handling depends on mailmap and filters.

## FILE: `sources/base-system/curl/scripts/contrithanks.sh`
- **Purpose:** Update `docs/THANKS` from git history and release notes.
- **Key behavior:** Supports `stdout` mode; composes header + sorted unique names; uses `THANKS-filter`.
- **Dependencies:** git + POSIX shell tools.
- **Integration role:** Maintains long-term contributor registry.
- **Risks/study notes:** Rewrites full file; temp-file logic and text parsing are simple, so malformed inputs can propagate.

## FILE: `sources/base-system/curl/scripts/coverage.sh`
- **Purpose:** Build curl with coverage flags, run selected tests, produce lcov/genhtml report tarball.
- **Dependencies:** autotools toolchain, `lcov`, `genhtml`.
- **Integration role:** Quick local coverage pipeline.
- **Risks/study notes:** Not hermetic (environment/tool versions affect output); torture tests are commented out, so coverage scope is partial.

## FILE: `sources/base-system/curl/scripts/delta`
- **Purpose:** Compute release delta statistics since a tag (commits, contributors, options, diff stats, etc.).
- **Key symbols:** `cmd()` helper (`open3`), parses `RELEASE-NOTES`, `docs/THANKS`, headers, tag dates.
- **Dependencies:** git, Perl `POSIX`, `IPC::Open3`, `Time::Piece`.
- **Integration role:** Release-note metric generation aid.
- **Risks/study notes:** Sensitive to output formats and repo state (`origin/<branch>` assumptions); many shell-command parses are brittle.

## FILE: `sources/base-system/curl/scripts/dmaketgz`
- **Purpose:** Dockerized wrapper to build deterministic-ish release tarballs via `scripts/maketgz`.
- **Key behavior:** Builds local `curl/curl` image with UID/GID and `SOURCE_DATE_EPOCH`, runs configure/make/maketgz in container.
- **Dependencies:** Docker, autotools inside image.
- **Integration role:** Reproducibility helper decoupled from host environment.
- **Risks/study notes:** `--no-cache` build cost; reproducibility still depends on Dockerfile/base image consistency.

## FILE: `sources/base-system/curl/scripts/extract-unit-protos`
- **Purpose:** Generate a header with UNITTEST function prototypes and contextual includes.
- **Key behavior:** Scans for `@unittest` and `UNITTEST ... func(`, warns on `Curl_` prefix or missing nearby unittest tag.
- **Dependencies:** Perl.
- **Integration role:** Supports unit-test linkage/introspection.
- **Risks/study notes:** Pattern matching is strict and line-distance based; nonstandard formatting can trigger false warnings/failures.

## FILE: `sources/base-system/curl/scripts/firefox-db2pem.sh`
- **Purpose:** Export CA certs from local Firefox NSS DB into PEM bundle.
- **Dependencies:** `certutil` (NSS tools), shell utils.
- **Integration role:** Alternative local trust-bundle generation path.
- **Risks/study notes:** Profile discovery is platform-fragile; depends on local Firefox DB state and certutil output format.

## FILE: `sources/base-system/curl/scripts/installcheck.sh`
- **Purpose:** Verify installed man3/libcurl headers match source tree expectations.
- **Dependencies:** bash process substitution, `find`, `diff`.
- **Integration role:** Post-install QA check for packaging/build validation.
- **Risks/study notes:** Uses filename-only comparison (not content); GNU `find -printf` portability limits.

## FILE: `sources/base-system/curl/scripts/maketgz`
- **Purpose:** Main release archive builder (tar.gz/bz2/xz/zip) with version stamping and reproducibility steps.
- **Key symbols/config:** edits `curlver.h`/`tool_version.h`, `SOURCE_DATE_EPOCH`, `release-tools.sh`, optional `only`/`commit` modes.
- **Dependencies:** autotools, make, git, tar/gzip/bzip2/xz/zip, sed, sha256sum.
- **Integration role:** Central release-packaging script.
- **Risks/study notes:** Complex and stateful (modifies files, reruns config/build); failures mid-run can leave partial artifacts.

## FILE: `sources/base-system/curl/scripts/managen`
- **Purpose:** Primary manpage/helptext generator from command option curldown sources.
- **Key behavior:** Parses option metadata, validates categories/examples/protocols, renders nroff or ASCII, generates `tool_listhelp.c` and category macros.
- **Dependencies:** Perl + `docs/cmdline-opts` structure + headers (`tool_help.h`, `curlver.h`).
- **Integration role:** Documentation-to-runtime help bridge; high-leverage generator in build/release path.
- **Risks/study notes:** Large parser/generator with strict formatting assumptions; many failure paths on metadata drift.

## FILE: `sources/base-system/curl/scripts/mdlinkcheck`
- **Purpose:** Validate markdown/raw URLs and relative file links in tracked docs/code.
- **Key config:** hardcoded URL whitelist, `--dry-run`, git-based file discovery.
- **Dependencies:** git + curl for HTTP probes.
- **Integration role:** Documentation integrity check.
- **Risks/study notes:** Network-dependent flakiness/timeouts; whitelist maintenance burden; regex extraction may miss complex markdown forms.

## FILE: `sources/base-system/curl/scripts/mk-ca-bundle.pl`
- **Purpose:** Build `ca-bundle.crt` from Mozilla `certdata.txt` with trust filtering and optional text output.
- **Key symbols/config:** source channel `-d` (`release/beta/autoland`), trust filters `-p`, signature list `-s`, secure-download control `-k`, SHA256 tracking.
- **Dependencies:** Perl modules (`Encode`, `MIME::Base64`, `Getopt::Std`, optional `LWP`, SHA modules) + `openssl` + optionally `curl`.
- **Integration role:** Official curl CA bundle generation workflow.
- **Risks/study notes:** Security-sensitive path; fallback HTTP is explicitly insecure; parser tightly coupled to Mozilla format.

## FILE: `sources/base-system/curl/scripts/mk-unity.pl`
- **Purpose:** Generate unity/umbrella C files for tests or concatenated builds.
- **Key behavior:** modes `--concat`, `--test`, `--include`; emits includes or inlined file contents with `#line`.
- **Dependencies:** Perl; referenced source availability.
- **Integration role:** Build/test optimization and aggregation helper.
- **Risks/study notes:** Inclusion order is critical; concat mode can change macro/ODR behavior and diagnostics.

## FILE: `sources/base-system/curl/scripts/nroff2cd`
- **Purpose:** Reverse converter from nroff man sources to curldown format.
- **Key behavior:** parses `.TH/.SH/.IP/.BR/.nf/.fi`, converts emphasis markers, emits header + `See-also`.
- **Dependencies:** Perl.
- **Integration role:** Migration/roundtrip aid for documentation maintenance.
- **Risks/study notes:** Not lossless; code-vs-quote ambiguity in `.nf` sections is explicitly acknowledged.

## FILE: `sources/base-system/curl/scripts/perlcheck.sh`
- **Purpose:** Syntax-check Perl scripts/modules in parallel (`perl -c`).
- **Dependencies:** perl, git/find/xargs, optional `nproc`.
- **Integration role:** Fast Perl lint gate for `scripts/` and other Perl entrypoints.
- **Risks/study notes:** `xargs` filename-space caveat; syntax-only (not semantic/runtime) validation.

## FILE: `sources/base-system/curl/scripts/pythonlint.sh`
- **Purpose:** Run `ruff` with selected stable + preview rules.
- **Key config:** large explicit `--extend-select`; separate preview invocation for E30x/E502.
- **Dependencies:** `ruff`.
- **Integration role:** Python style/quality check for project Python tooling.
- **Risks/study notes:** Rule churn in ruff may require periodic curation; no file discovery logic here (delegated to caller args).

## FILE: `sources/base-system/curl/scripts/randdisable`
- **Purpose:** Stress-build loop by randomly applying `./configure --disable-*` combinations and TLS backends.
- **Key behavior:** infinite loop, random subset selection, rebuild and run `src/curl -V`.
- **Dependencies:** Perl `List::Util::shuffle`, configure/make toolchain, installed TLS libs.
- **Integration role:** Feature-matrix robustness fuzzing.
- **Risks/study notes:** Non-deterministic and potentially long-running; environment-specific backend paths (e.g., wolfSSL path) are hardcoded.

## FILE: `sources/base-system/curl/scripts/release-notes.pl`
- **Purpose:** Populate/cleanup `RELEASE-NOTES` from git commits and issue references.
- **Key behavior:** parses `Fixes/Closes/Bug` lines, deduplicates bullets, allocates reference numbers, cleanup sort mode.
- **Dependencies:** git + local `RELEASE-NOTES`.
- **Integration role:** Semi-automates release-note bookkeeping.
- **Risks/study notes:** Heuristic commit parsing; incorrect phrasing in commits can miss links or create weak references.

## FILE: `sources/base-system/curl/scripts/release-tools.sh`
- **Purpose:** Emit `docs/RELEASE-TOOLS.md` describing tool versions and reproduction steps.
- **Dependencies:** Debian `dpkg` database.
- **Integration role:** Documents release provenance/repro instructions (used by `maketgz`).
- **Risks/study notes:** Debian-specific; fails on non-dpkg systems unless adapted.

## FILE: `sources/base-system/curl/scripts/schemetable.c`
- **Purpose:** Utility C program to compute a compact hash/mod table for URL scheme handler lookup.
- **Key symbols:** `scheme[]`, `calc()`, `showtable()`, brute-force search over `add/shift/try`.
- **Dependencies:** C compiler; includes `<curl/curl.h>` but mainly standalone generator.
- **Integration role:** Developer aid to regenerate static dispatch table logic used in core URL handling.
- **Risks/study notes:** Brute-force tuning assumptions tied to current scheme set; must rerun when protocols change.

## FILE: `sources/base-system/curl/scripts/singleuse.pl`
- **Purpose:** Detect globally exported symbols in built archive that appear unused across source tree.
- **Key behavior:** parses `nm` output, whitelist/API allowlists, optional `--unit` scope extension, git grep double-check.
- **Dependencies:** `nm`, git.
- **Integration role:** Dead-code/API-surface hygiene tool.
- **Risks/study notes:** Symbol parsing differs by platform/object format; false flags possible with indirect/dynamic use.

## FILE: `sources/base-system/curl/scripts/spacecheck.pl`
- **Purpose:** Repository-wide whitespace/text hygiene checker (EOL, tabs, long lines, ASCII, naming, etc.).
- **Key config:** pattern allowlists for tabs/CRLF/non-ASCII/double-empty-lines/long-line exceptions; path/name length limits.
- **Dependencies:** git.
- **Integration role:** Broad textual quality gate complementing language-specific linters.
- **Risks/study notes:** Policy-heavy and strict; exception lists require constant maintenance as repo evolves.

## FILE: `sources/base-system/curl/scripts/top-complexity`
- **Purpose:** Report highest cyclomatic complexity functions via `pmccabe`, enforce cutoff.
- **Key config:** `cutoff=60`, default top `25`, optional whitelist.
- **Dependencies:** `pmccabe`, git.
- **Integration role:** Structural complexity monitoring for `lib/` and `src/`.
- **Risks/study notes:** Metric-only signal; no trend/history persistence built in.

## FILE: `sources/base-system/curl/scripts/top-length`
- **Purpose:** Report longest functions (line count) via `pmccabe`, enforce cutoff.
- **Key config:** `cutoff=500`, top `25`, function whitelist.
- **Dependencies:** `pmccabe`, git.
- **Integration role:** Maintainability guardrail on function size.
- **Risks/study notes:** Length alone is coarse; whitelists can normalize large legacy functions if not revisited.

## FILE: `sources/base-system/curl/scripts/verify-release`
- **Purpose:** Rebuild a provided release tarball and verify bit-for-bit match by checksum.
- **Key behavior:** extracts source, reads version/timestamp from contents, invokes `scripts/dmaketgz`, compares SHA256.
- **Dependencies:** tar, sha256sum, configure toolchain, docker path via `dmaketgz`.
- **Integration role:** Reproducible-release verification.
- **Risks/study notes:** Requires clean workspace and expected tooling; relies on metadata in `RELEASE-TOOLS.md`.

## FILE: `sources/base-system/curl/scripts/wcurl`
- **Purpose:** End-user wrapper around curl for wget-like easy downloads with safer defaults.
- **Key symbols/config:** `PER_URL_PARAMETERS` (`--fail --globoff --location --proto-default https --retry 5 ...`), filename decode logic, `--curl-options`, `--dry-run`.
- **Dependencies:** POSIX shell + curl; behavior gates on curl version for `--parallel`, `--parallel-max-host`, `--no-clobber`.
- **Integration role:** Distributed utility script (`dist_bin_SCRIPTS`) providing ergonomic download UX.
- **Risks/study notes:** String-based argument handling in POSIX shell is delicate; URL/filename parsing has edge-case limits despite safety checks (`UNSAFE_PERCENT_ENCODE`).

