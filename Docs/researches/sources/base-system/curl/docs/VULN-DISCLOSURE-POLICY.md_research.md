# Research: sources/base-system/curl/docs/VULN-DISCLOSURE-POLICY.md

Source group: `group-001315-0bd6fbb10a1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/TODO.md`
- **Purpose**: Backlog of potential enhancements and unresolved design/work items across libcurl core, multi API, protocol handlers, TLS backends, CLI, build/test tooling, and docs. It is explicitly aspirational, not a committed roadmap.
- **Important symbols/config**: Repeated references to `CURLOPT_*`, `CURLINFO_*`, share locks (`CURL_LOCK_DATA_*`), multi APIs (`curl_multi_remove_handle`, `curl_multi_wait`, `curl_ws_send`), and protocol-specific capabilities (DoH, HSTS, alt-svc, HTTP/2, TLS options).
- **Dependencies**: External resolver behavior (`res_init()`), c-ares, TLS backends (OpenSSL/Schannel/etc), platform APIs (Windows SSPI, Solaris `lifreq`), and protocol libraries (libssh2/libssh).
- **Integration role**: Acts as a cross-cutting coordination artifact linking issues/PRs to architectural pressure points; useful for prioritization and understanding known limitations.
- **Risks**: Items mix speculative ideas and long-standing pain points; implementing blindly can break ABI expectations, thread safety assumptions, or protocol semantics.
- **Study notes**: Good entry points are repeated themes: thread-safe sharing, non-blocking multi behavior, TLS backend feature parity, and retry/redirect correctness.

## `sources/base-system/curl/docs/TheArtOfHttpScripting.md`
- **Purpose**: Practical tutorial for scripting HTTP/HTTPS workflows with curl (methods, forms, auth, cookies, redirects, debugging).
- **Important symbols/config**: Operational flags like `--verbose`, `--trace(-ascii)`, `--trace-time`, `--trace-ids`, `--data`, `--form`, `--location`, `--cookie/-jar`, `--user`, `--header`, `--request`.
- **Dependencies**: Relies on HTTP semantics, HTML form encoding, cookie behavior, TLS certificate trust chain, and shell scripting around curl.
- **Integration role**: User-facing guidance that maps curl options to real browser-like workflows; bridges command syntax with protocol behavior.
- **Risks**: Some examples use insecure or sensitive patterns (credentials in URL/CLI, `--insecure`, spoofed headers) and require careful operational hygiene.
- **Study notes**: Pair this with manpage option docs to distinguish transport behavior vs method token overrides (`-X` does not fully change internal behavior).

## `sources/base-system/curl/docs/URL-SYNTAX.md`
- **Purpose**: Defines curl’s URL parsing model (“RFC 3986 plus”), including intentional deviations and scheme-specific behavior.
- **Important symbols/config**: Scheme lists (transfer vs proxy), parser allowances (1–3 slashes, scheme-less guessing), `--globoff`, localhost hardcoding behavior, IDNA mode differences.
- **Dependencies**: RFC 3986, WHATWG URL divergence, IDN backends (`libidn2` vs WinIDN), OS-specific FILE path handling (especially Windows SMB side-effects).
- **Integration role**: Normative parser contract for both CLI and libcurl URL API consumers; critical for security filtering and interoperability.
- **Risks**: Parser mismatch across components can create security bugs (validation in one parser, execution in another); FILE URL handling on Windows has non-obvious network implications.
- **Study notes**: Treat this as canonical when implementing URL validation, especially around localhost, non-ASCII, globbing chars, and scheme inference.

## `sources/base-system/curl/docs/VERIFY.md`
- **Purpose**: Supply-chain trust model for curl releases and source integrity verification.
- **Important symbols/config**: Signed tarballs (GPG key fingerprint), reproducible release verification via `./scripts/verify-release`, and CI/code-quality controls (sanitizers, valgrind, fuzzing, style/function bans).
- **Dependencies**: GPG, Dockerized release environment, CI infrastructure, static analysis tools, and project governance policies.
- **Integration role**: Security posture document connecting release artifacts, source controls, and process-level assurances.
- **Risks**: Trust is procedural; users must still verify signatures/scripts locally (“verify the verify”). CI breadth does not imply exhaustive configuration coverage.
- **Study notes**: Useful baseline for threat modeling dependency intake and evaluating curl’s defense-in-depth process maturity.

## `sources/base-system/curl/docs/VERSIONS.md`
- **Purpose**: Defines versioning policy for curl/libcurl and provides full release chronology.
- **Important symbols/config**: Semantic triplet `X.Y.Z`, bump/reset rules, `LIBCURL_VERSION_NUM` (`0xXXYYZZ`), and component macros (`_MAJOR/_MINOR/_PATCH`).
- **Dependencies**: Build-time consumers checking feature availability via preprocessor comparisons.
- **Integration role**: Compatibility contract for downstreams gating APIs by compile-time version constants.
- **Risks**: Historic list includes pending entries; consumers should avoid assuming future releases and should compare numeric macros, not strings.
- **Study notes**: Essential for writing portable code paths and backport-aware feature guards.

## `sources/base-system/curl/docs/VULN-DISCLOSURE-POLICY.md`
- **Purpose**: Official vulnerability intake, embargo, fix, advisory, and publication process, including major incident procedure.
- **Important symbols/config**: Primary intake via HackerOne, severity taxonomy (Low/Medium/High/Critical), CVE issuance as CNA, embargo timing constraints (distros, merge/release windows).
- **Dependencies**: Security team workflow, mailing lists, advisory publication in `curl-www`, and coordinated disclosure partners.
- **Integration role**: Governance backbone for security response and external communication discipline.
- **Risks**: Misclassification (what is/isn’t security) can be contentious; private-branch handling and timing are operationally sensitive.
- **Study notes**: The “Not security issues” section is key for triage expectations and for avoiding false-positive escalation.

## `sources/base-system/curl/docs/curl-config.md`
- **Purpose**: Manpage for `curl-config`, used by developers/build systems to discover libcurl compile/link metadata.
- **Important symbols/config**: `--cflags`, `--libs`, `--static-libs`, `--protocols`, `--feature`, `--ssl-backends`, `--checkfor`, `--vernum`.
- **Dependencies**: Installed libcurl metadata and build configuration details.
- **Integration role**: Lightweight pkg-config-like interface for integrating C applications with libcurl.
- **Risks**: Output differs by install/build; scripts that assume fixed ordering/content can be brittle.
- **Study notes**: Prefer numeric/version checks (`--vernum`/`--checkfor`) for automation rather than parsing human-readable strings.

## `sources/base-system/curl/docs/mk-ca-bundle.md`
- **Purpose**: Manpage for generating a PEM CA bundle from Mozilla `certdata.txt`.
- **Important symbols/config**: Trust filtering via `-p purposes:levels`, HTTPS fetch controls (`-k`, `-n`, `-f`), metadata/text output toggles (`-m`, `-t`, `-s`), output control (`-b`, `-u`).
- **Dependencies**: Network access to Mozilla source tree, OpenSSL CLI for processing, documented trust-store file format.
- **Integration role**: Toolchain support for CA bundle provisioning used by curl/OpenSSL-style consumers.
- **Risks**: `-k` permits MITM risk; trust-purpose filtering mistakes can produce under/over-trusting bundles.
- **Study notes**: For reproducible security posture, pin source tree/channel and document selected trust filters.

## `sources/base-system/curl/docs/options-in-versions`
- **Purpose**: Machine-readable-ish historical index mapping curl CLI long options to first supporting version.
- **Important symbols/config**: Canonical `--long-option` + optional short alias + introduction version.
- **Dependencies**: Maintainer discipline to keep entries synchronized with real CLI behavior.
- **Integration role**: Crucial reference for cross-version script portability and conditional option use.
- **Risks**: Staleness or omissions can break compatibility logic in wrappers/tools.
- **Study notes**: Best used alongside runtime `curl --version` parsing to implement adaptive flag selection.

## `sources/base-system/curl/docs/runtests.md`
- **Purpose**: Manpage for `runtests.pl`, curl’s primary regression/torture test runner.
- **Important symbols/config**: Test selectors (`N`, ranges, keywords, `feat:*`, negation, ignore `~`), parallelism (`-j`), torture mode (`-t`, `--shallow`), randomization (`-R`, `--seed`), retries, debug integrations (`-g`, `-gl`).
- **Dependencies**: Perl runtime/modules, curl test server ecosystem, debug-enabled builds for some flags, optional valgrind/gdb/lldb.
- **Integration role**: Core validation harness invoked by `make test`; supports CI and targeted local diagnostics.
- **Risks**: Parallel/debug verbosity can obscure causality; feature-detection gaps may require manual exclusions.
- **Study notes**: Understand output check flags (`s/r/p/d/u/P/o/e/m/v/E`) to quickly locate failure dimensions.

## `sources/base-system/curl/docs/testcurl.md`
- **Purpose**: Manpage for `testcurl.pl`, cron-friendly distributed autobuild and test orchestration script.
- **Important symbols/config**: Build pipeline controls (`--configure`, `--nobuildconf`, `--nogitpull`, `--runtestopts`, `--target`, `--crosscompile`), identity/reporting fields (`--name`, `--email`, `--desc`).
- **Dependencies**: Git/snapshot source, autotools toolchain (unless bypassed), test infrastructure, optional mail workflow for autobuild reporting.
- **Integration role**: Legacy/operational wrapper for recurring build+test reporting to curl autobuild ecosystem.
- **Risks**: Shared source trees with concurrent autoreconf can race; stale network/source state affects reproducibility.
- **Study notes**: Prefer explicit CLI options over deprecated `--setup` for deterministic automation.

## `sources/base-system/curl/docs/wcurl.md`
- **Purpose**: Manpage for `wcurl`, a convenience wrapper around curl focused on easy file downloads.
- **Important symbols/config**: Wrapper defaults (URL whitespace encoding, redirects, parallel downloads, `--no-clobber`, retries, remote timestamp, scheme defaulting, globbing off, filename decode), pass-through via `--curl-options`, `--dry-run`.
- **Dependencies**: Underlying curl version gates behavior (`>=7.66.0`, `>=7.83.0`, `>=8.16.0`), optional `trurl` mention in related tools.
- **Integration role**: User-experience layer for common download tasks; not a replacement for full curl scripting.
- **Risks**: Wrapper abstraction can hide curl semantics; passing complex/resume options requires strict ordering and may surprise users.
- **Study notes**: Good candidate for onboarding/non-expert usage; advanced automation should usually call curl directly for explicit control.

