# Research: sources/base-system/curl/docs/CODE_OF_CONDUCT.md

Source group: `group-001313-c62ae804f8ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/.gitignore`
- **Purpose:** Ignore generated docs artifacts in `docs/` from being committed.
- **Important symbols/config:** `*.1`, `*.3`, `RELEASE-TOOLS.md.dist`.
- **Dependencies:** Git ignore mechanics; tied to manpage/doc generation workflows.
- **Integration role:** Keeps generated manpages and dist helper output out of source control noise.
- **Risks:** Overbroad globbing could hide unintended files if naming collides.
- **Study notes:** Indicates docs build emits section 1/3 man outputs in this tree.

## `sources/base-system/curl/docs/ALTSVC.md`
- **Purpose:** Define curl Alt-Svc feature and cache file format.
- **Important symbols/config:** Build flag `--enable-alt-svc` (default on since 7.73.0); 9-field cache line schema.
- **Dependencies:** RFC 7838; ALPN naming; host/port and GMT expiry parsing.
- **Integration role:** Reference for tool/lib behavior and persistent Alt-Svc cache interoperability.
- **Risks:** Misformatted cache entries (field order/time format/bracketed IPv6) can break upgrades/routing.
- **Study notes:** Priority field exists but is currently unused.

## `sources/base-system/curl/docs/BINDINGS.md`
- **Purpose:** Catalog known third-party libcurl language bindings.
- **Important symbols/config:** No code symbols; curated link list by language/ecosystem.
- **Dependencies:** External projects and archives (many web/archive links).
- **Integration role:** Discovery map for users choosing non-C integrations.
- **Risks:** Link rot/staleness; list is informational, not quality/safety endorsement.
- **Study notes:** Explicitly says bindings are outside curl distribution and separately installed.

## `sources/base-system/curl/docs/BUG-BOUNTY.md`
- **Purpose:** State curl has no bug bounty program.
- **Important symbols/config:** Policy-only document.
- **Dependencies:** Security-reporting culture/process docs elsewhere.
- **Integration role:** Sets contributor/researcher expectations to reduce abuse incentives.
- **Risks:** Can discourage some reports; mitigated by explicit appreciation of valid reports.
- **Study notes:** Also declines helping researchers seek rewards from third parties.

## `sources/base-system/curl/docs/BUGS.md`
- **Purpose:** Full bug reporting and triage process guide.
- **Important symbols/config:** Security reports private via curl security process; references `KNOWN_BUGS`, `TODO`, issue labels/closure behavior.
- **Dependencies:** GitHub issues, mailing lists, debug tools (`-v`, `--trace`, stack traces).
- **Integration role:** Operational playbook for report quality, reproduction, and lifecycle.
- **Risks:** Outdated-report handling can frustrate users; intentional to preserve maintainer bandwidth.
- **Study notes:** Strong emphasis on testing latest versions and providing minimal repro code for libcurl issues.

## `sources/base-system/curl/docs/CIPHERS-TLS12.md`
- **Purpose:** Exhaustive TLS<=1.2 cipher suite mapping table.
- **Important symbols/config:** Columns: hex ID, IANA name, OpenSSL name, RFC references.
- **Dependencies:** TLS RFC corpus and backend naming conventions.
- **Integration role:** Ground-truth lookup used by `CIPHERS.md` and user configuration discussions.
- **Risks:** Includes obsolete/weak/NULL/EXPORT suites; readers may misinterpret as recommendations.
- **Study notes:** Useful for translating between IANA and OpenSSL cipher naming.

## `sources/base-system/curl/docs/CIPHERS.md`
- **Purpose:** Explain cipher/TLS option behavior across SSL backends.
- **Important symbols/config:** `--ciphers`, `--tls13-ciphers`, `CURLOPT_SSL_CIPHER_LIST`, `CURLOPT_TLS13_CIPHERS`, `CURLOPT_SSLVERSION`.
- **Dependencies:** Backend-specific behavior (OpenSSL-family, GnuTLS priority strings, Schannel algorithm IDs).
- **Integration role:** User-facing contract for cipher selection semantics and portability caveats.
- **Risks:** Backend divergence (ignored/error options, naming differences) can produce false assumptions.
- **Study notes:** Clarifies TLS1.3 vs TLS1.2 naming (`_WITH_` heuristic) and union behavior unless TLSv1.3-only forced.

## `sources/base-system/curl/docs/CMakeLists.txt`
- **Purpose:** Build/install rules for docs via CMake.
- **Important symbols/config:** `BUILD_LIBCURL_DOCS`, `ENABLE_CURL_MANUAL`, `BUILD_CURL_EXE`, `BUILD_MISC_DOCS`, `CURL_DISABLE_INSTALL`.
- **Dependencies:** Perl and `scripts/cd2nroff`; source markdown files like `curl-config.md`.
- **Integration role:** Generates section-1 manpages and conditionally installs them.
- **Risks:** Missing `PERL_EXECUTABLE`/script/file deps breaks docs build; conditional targets can hide missing docs in some builds.
- **Study notes:** `mk-ca-bundle.1` is generated but excluded from install logic here.

## `sources/base-system/curl/docs/CODE_OF_CONDUCT.md`
- **Purpose:** Contributor behavior policy (Contributor Covenant v1.1.0 adapted).
- **Important symbols/config:** Defines unacceptable behavior and maintainer enforcement authority.
- **Dependencies:** Community reporting path (issues or maintainers).
- **Integration role:** Governance baseline for project interactions.
- **Risks:** Minimal process detail for investigations/appeals in this file; handled elsewhere informally.
- **Study notes:** Applies both in project spaces and public representation contexts.

## `sources/base-system/curl/docs/CODE_REVIEW.md`
- **Purpose:** Practical review checklist for curl patches/PRs.
- **Important symbols/config:** Highlights `DEBUGASSERT()`, dynbuf preference, portability/C89, docs+tests required.
- **Dependencies:** checksrc, CI/tests, contribution standards.
- **Integration role:** Quality gate before merges; reviewer norms for technical and social feedback.
- **Risks:** Reviewer inconsistency if checklist not followed; large legacy functions still acknowledged debt.
- **Study notes:** Strongly emphasizes API/ABI stability plus behavior stability, not ABI alone.

## `sources/base-system/curl/docs/CONTRIBUTE.md`
- **Purpose:** End-to-end contribution workflow and standards.
- **Important symbols/config:** Patch hygiene, commit message template/keywords, feature window policy, REUSE compliance.
- **Dependencies:** GitHub PR flow, mailing lists, CI, `reuse lint`.
- **Integration role:** Primary onboarding and submission contract for contributors.
- **Risks:** Non-compliant commits/docs/tests can stall or be dropped; explicit submitter ownership model.
- **Study notes:** Contains explicit AI-use guidance for reports/PRs and anti-fabrication stance.

## `sources/base-system/curl/docs/CURL-DISABLE.md`
- **Purpose:** Reference of preprocessor defines for disabling/enabling features/protocols.
- **Important symbols/config:** Many `CURL_DISABLE_*` plus `CURL_ENABLE_SMB`.
- **Dependencies:** Compile-time configuration and feature guards.
- **Integration role:** Build-size/surface control for distributors and embedded users.
- **Risks:** Combinations can remove transitive capabilities (e.g., disabling HTTP also removes HTTP proxy support).
- **Study notes:** Useful map when auditing unexpected “protocol not supported/disabled” behavior.

## `sources/base-system/curl/docs/CURLDOWN.md`
- **Purpose:** Specify “curldown” markdown-like source format for manpages.
- **Important symbols/config:** Required metadata header fields; tools `cd2nroff`, `nroff2cd`, `cd2cd`, `cdall`; placeholders `%PROTOCOLS%`/`%AVAILABILITY%`.
- **Dependencies:** nroff toolchain and curl docs generation scripts.
- **Integration role:** Authoritative authoring format enabling consistent man/html generation.
- **Risks:** Metadata omissions or formatting edge cases (split bold/italic markers) can break generated output.
- **Study notes:** Enforces protocol/TLS-backend metadata rules and auto-linking of curl symbol patterns.

## `sources/base-system/curl/docs/DEPRECATE.md`
- **Purpose:** Track planned future removals plus historical removals.
- **Important symbols/config:** Scheduled removals: TLS-SRP (Aug 2026), SMB (Sep 2026), NTLM (Sep 2026), local crypto (Oct 2026).
- **Dependencies:** Release planning and downstream migration timelines.
- **Integration role:** Early warning for users/distributors to adapt builds and auth/protocol choices.
- **Risks:** Consumers depending on deprecated features may face hard breaks if not migrated.
- **Study notes:** Distinguishes “became opt-in” vs fully removed in past removals list.

## `sources/base-system/curl/docs/DISTROS.md`
- **Purpose:** Directory of distro/package ecosystem entry points for curl.
- **Important symbols/config:** Per-distro links for package source, issues, patches, security; rolling-release markers.
- **Dependencies:** External distro infrastructure and trackers.
- **Integration role:** Collaboration map for downstream patch triage and issue routing.
- **Risks:** Stale/missing links (`Buildroot` explicitly missing) reduce utility.
- **Study notes:** Encourages distro-specific discussion via `curl-distros` mailing list.

## `sources/base-system/curl/docs/EARLY-RELEASE.md`
- **Purpose:** Decision criteria for out-of-cycle patch releases.
- **Important symbols/config:** Trigger questions (security severity, corruption, API/ABI break, user impact); cooldown guidance.
- **Dependencies:** Release cadence (8-week cycle) and post-fix impact assessment.
- **Integration role:** Governance rubric for balancing urgency vs release stability.
- **Risks:** Subjective impact estimation may vary; document mitigates with structured question set.
- **Study notes:** Early release only considered after fix lands on master.

## `sources/base-system/curl/docs/ECH.md`
- **Purpose:** Build/use notes for experimental ECH + HTTPS RR support.
- **Important symbols/config:** `--enable-ech`, `--ech` modes (`false|true|grease|hard|ecl:|pn:`), `USE_ECH`, `USE_HTTPSRR`, DoH requirement.
- **Dependencies:** TLS backends (OpenSSL/AWS-LC/BoringSSL/Rustls/wolfSSL), DoH path, resolver behavior, test servers.
- **Integration role:** Design+ops reference for new ECH codepaths (`lib/vtls/openssl.c`, `lib/vtls/wolfssl.c`, `lib/doh.c`).
- **Risks:** Explicitly experimental; backend capability gaps, HRR issues (wolfSSL), limited automated tests, config fragility.
- **Study notes:** Documents real-world constraints (`LD_LIBRARY_PATH` mismatches, stale ECHConfigList failures, retry_configs handling).

## `sources/base-system/curl/docs/EXPERIMENTAL.md`
- **Purpose:** Define what “experimental” means and list active experiments with graduation criteria.
- **Important symbols/config:** Current experiments include non-ngtcp2 HTTP/3 backend, Rustls backend, ECH, SSL session import/export, HTTPS RR.
- **Dependencies:** User feedback, upstream library maturity, test coverage expectations.
- **Integration role:** Scope control for unstable features and API/behavior flexibility.
- **Risks:** Experimental behavior can change outside normal API/ABI guarantees.
- **Study notes:** Graduation requirements are explicit, feature-specific, and test-driven.

## `sources/base-system/curl/docs/FAQ.md`
- **Purpose:** Broad user/developer operational FAQ for curl/libcurl.
- **Important symbols/config:** Covers protocol behavior, options (`-L`, `-f`, `-k`, `-X`, etc.), build/linking, resolver modes, licensing.
- **Dependencies:** Many other docs (`BUGS`, `CONTRIBUTE`, SSL docs, internals).
- **Integration role:** High-volume support deflection and canonical quick guidance.
- **Risks:** Large scope can age unevenly; includes estimates/time-bound facts.
- **Study notes:** Valuable for common misuses (method forcing, redirects, cookies/JS expectations, Windows quirks).

## `sources/base-system/curl/docs/FEATURES.md`
- **Purpose:** Capability inventory for curl tool and libcurl by subsystem.
- **Important symbols/config:** Feature lists across TLS/HTTP/protocols/API surfaces.
- **Dependencies:** Build options/backends materially affect actual enabled set.
- **Integration role:** Marketing+capability checklist baseline for docs and package claims.
- **Risks:** Could be misread as universally enabled defaults regardless of compile-time choices.
- **Study notes:** Includes newer items like ECH, HSTS, alt-svc, trailers, parallel transfers.

## `sources/base-system/curl/docs/GOVERNANCE.md`
- **Purpose:** Describe project decision model, roles, maintainer expectations, and leadership continuity.
- **Important symbols/config:** BDFL model, core/security team roles, maintainer merge advice and requirements.
- **Dependencies:** GitHub org permissions, mailing lists, sponsor/donation channels.
- **Integration role:** Social/operational constitution for authority and escalation.
- **Risks:** Some ambiguity in non-consensus decisions; mitigated by role guidance and open discussion preference.
- **Study notes:** Includes explicit post-Daniel transition considerations.

## `sources/base-system/curl/docs/HELP-US.md`
- **Purpose:** New-contributor entry guide with practical contribution paths.
- **Important symbols/config:** Routes: own itch, docs/tests, `help wanted`, known bugs, autobuild fixes, TODO.
- **Dependencies:** Mailing list/GitHub discussions, issue labels, build dashboards.
- **Integration role:** Onramp that converts users into contributors with low-friction tasks.
- **Risks:** “Small issue” discovery can still be hard due to quick issue turnover.
- **Study notes:** Encourages collaborative participation in existing PRs/issues as first step.

## `sources/base-system/curl/docs/HISTORY.md`
- **Purpose:** Chronological project history from 1996 onward.
- **Important symbols/config:** Milestones for protocol/backends/features, release stats, removals, adoption scale.
- **Dependencies:** Historical release and project records.
- **Integration role:** Institutional memory and rationale context for current architecture choices.
- **Risks:** Narrative/historical docs can become selective and non-exhaustive.
- **Study notes:** Useful for tracing when features became experimental, default, or removed.

## `sources/base-system/curl/docs/HSTS.md`
- **Purpose:** Define curl/libcurl HSTS behavior and cache format.
- **Important symbols/config:** `CURLOPT_HSTS_CTRL`, `CURLOPT_HSTS`, `--hsts`; 10,000-host in-memory cap since 8.20.0.
- **Dependencies:** RFC 6797 semantics and file persistence format.
- **Integration role:** Security upgrade path from HTTP to HTTPS via cached policy.
- **Risks:** Cache persistence correctness and hostname scoping errors could affect redirect behavior.
- **Study notes:** Cache format uses expiry timestamp and dot-prefix for subdomain coverage.

## `sources/base-system/curl/docs/HTTP-COOKIES.md`
- **Purpose:** Explain cookie model, curl behavior, file format, and APIs/options.
- **Important symbols/config:** CLI `-b/-c/-j`; libcurl `CURLOPT_COOKIE*`, `CURLINFO_COOKIELIST`; Netscape jar 7-field tab format.
- **Dependencies:** RFC6265 lineage, optional PSL for super-cookie protection.
- **Integration role:** Canonical reference for cookie engine interoperability and persistence.
- **Risks:** Without PSL support, super-cookie rejection is weaker; JS-set cookies remain invisible to curl.
- **Study notes:** `http://localhost` treated as secure context for `Secure` cookies to match browser practice.

## `sources/base-system/curl/docs/HTTP3.md`
- **Purpose:** Build/run guide and status notes for HTTP/3 and QUIC support.
- **Important symbols/config:** Backends `ngtcp2` (non-experimental) and `quiche` (experimental); `--http3`, `--http3-only`, Alt-Svc usage.
- **Dependencies:** QUIC stack (`ngtcp2` + `nghttp3` + TLS lib), backend-specific build chains.
- **Integration role:** Implementation and operator guide for enabling HTTP/3 in curl builds.
- **Risks:** Multi-component version coupling (e.g., OpenSSL v3.5.0+ requires ngtcp2 v1.12.0+), experimental backend instability.
- **Study notes:** Documents HTTP “eyeballing” fallback timing and interaction with happy-eyeballs timeout.

## `sources/base-system/curl/docs/HTTPSRR.md`
- **Purpose:** Document experimental HTTPS DNS RR support behavior and build modes.
- **Important symbols/config:** `--enable-httpsrr` / `-DUSE_HTTPSRR=ON`; feature flags `HTTPSRR` and `asyn-rr` in `curl -V`.
- **Dependencies:** RFC 9460, DoH path, c-ares (>=1.28.0) for non-DoH/threaded-resolver augmentation.
- **Integration role:** DNS metadata ingestion layer feeding ALPN/ECH-related connection decisions and cache.
- **Risks:** Partial implementation (single RR, unused target/port/hints, A/AAAA coupling limits) can diverge from full spec behavior.
- **Study notes:** Threaded-resolver mode still relies on c-ares for separate HTTPS RR lookups, introducing potential discrepancy risk.

