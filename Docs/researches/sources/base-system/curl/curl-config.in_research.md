# Research: sources/base-system/curl/curl-config.in

Source group: `group-001305-1af8ded07592`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/configure.ac`

**Purpose**
- Master Autoconf script for curl/libcurl build configuration.
- Detects platform/compiler capabilities, optional libraries, protocols/features, and generates build outputs (`Makefile`s, `curl-config`, `libcurl.pc`, headers).

**Important symbols/configuration**
- Core Autoconf flow: `AC_INIT`, `AC_CONFIG_HEADERS`, `AC_CONFIG_FILES`, `AC_OUTPUT`.
- Heavy use of curl-specific M4 macros (`CURL_*`, `XC_*`) for compiler/toolchain and feature checks.
- Central option surface via `AC_ARG_ENABLE`/`AC_ARG_WITH` for TLS backends, protocol toggles, resolver choice, docs/manual, auth methods, CA handling, etc.
- Feature/protocol synthesis: builds `SUPPORT_FEATURES` and `SUPPORT_PROTOCOLS` for downstream metadata.
- Substituted outputs: `@...@` variables feeding `curl-config`, `libcurl.pc`, generated make/config files.

**Dependencies**
- Build tools: `sed`, `grep`/`egrep`, `ar`, compiler, libtool/autotools stack, optional `perl`.
- Optional libs: TLS stacks (OpenSSL/GnuTLS/mbedTLS/wolfSSL/Schannel/AmiSSL/Rustls), compression (`zlib`, `brotli`, `zstd`), HTTP/2/3 stack (`nghttp2`, `ngtcp2`, `nghttp3`, `quiche`), IDN, LDAP, GSSAPI, SSH, etc.
- Uses `pkg-config` where available, with manual `-I/-L/-l` fallbacks.

**Integration role**
- Single source of truth for capability detection and compile-time feature defines (`AC_DEFINE`).
- Controls generated linker/compiler flags and package metadata used by consumers.
- Enforces compatibility constraints (e.g., TLS backend selection, HTTP/3/TLS combinations, resolver conflicts).

**Risks**
- Highly order-sensitive; option interactions can silently disable/force features.
- Frequent mutation/restoration of `CPPFLAGS/LDFLAGS/LIBS` is error-prone for future edits.
- Cross-compilation branches can diverge from native behavior.
- Security-impacting toggles exist (`ca-search`, disabling checks/features) and can be misconfigured.

**Study notes**
- Trace `AC_ARG_*` → `*_ENABLED`/`CURL_DISABLE_*` → `AC_DEFINE` to understand final feature state.
- Track where `LIBCURL_PC_*`, `SUPPORT_*`, and `SSL_BACKENDS` are finalized; these drive downstream tooling.
- Review related `m4/` macro definitions for real detection logic (many checks are abstracted out).

---

## `sources/base-system/curl/curl-config.in`

**Purpose**
- Template for installed `curl-config` helper script.
- Exposes build metadata to external build systems (flags, libs, version, protocols/features, SSL backends, configure args).

**Important symbols/configuration**
- Substitution placeholders from configure: `@CURLVERSION@`, `@VERSIONNUM@`, `@LIBCURL_PC_LIBS_PRIVATE@`, `@SUPPORT_FEATURES@`, etc.
- Key options: `--cflags`, `--libs`, `--static-libs`, `--features`, `--protocols`, `--ssl-backends`, `--checkfor`.

**Dependencies**
- POSIX shell tooling (`sh`, `cut`, basic test/echo).
- Correct configure-time substitutions from `configure.ac`.

**Integration role**
- Installed CLI interface for consumers not using `pkg-config`.
- Mirrors configure-detected state in a stable script contract.

**Risks**
- `--checkfor` comparison is simple major/minor/patch parsing; prerelease semantics are intentionally coarse.
- `--libs` behavior differs between shared/static builds; consumers can mislink if they assume one mode.
- Divergence risk if `curl-config` and `libcurl.pc` logic drift over time.

**Study notes**
- Compare output semantics against `libcurl.pc` for consistency in your toolchain.
- Verify static-link outputs in your target distro/toolchain; this is where most integration issues appear.

---

## `sources/base-system/curl/libcurl.pc.in`

**Purpose**
- `pkg-config` metadata template for libcurl consumers.
- Publishes include/lib paths, version, dependency requirements, and private link requirements.

**Important symbols/configuration**
- `Requires` / `Requires.private` fed by configure dependency detection.
- `Libs` / `Libs.private` plus `Cflags` / `Cflags.private`.
- Exposes `supported_protocols` and `supported_features` custom variables.

**Dependencies**
- Consumed by `pkg-config` clients.
- Populated by `configure.ac` substitutions (`@LIBCURL_PC_*@`, `@SUPPORT_*@`, etc.).

**Integration role**
- Primary machine-readable integration surface for downstream builds.
- Encodes static-vs-shared dependency behavior (especially via private fields).

**Risks**
- Incorrect private/public split can cause underlinking or overlinking.
- Dependency formatting depends on configure-time normalization/squeezing.
- Consumers that ignore `Libs.private` may fail for static builds.

**Study notes**
- For packaging/debugging, inspect generated `libcurl.pc` alongside `curl-config --static-libs`.
- Validate whether downstream build systems honor `Requires.private` and `Libs.private`.

---

## `sources/base-system/curl/renovate.json`

**Purpose**
- Renovate Bot policy for dependency automation in CI/workflow files.

**Important symbols/configuration**
- Base policy: `extends: ["config:best-practices", ":disableDependencyDashboard"]`.
- Commit labeling/prefix rules (`semanticCommitType: "ci"`, `"GHA: "` prefix, `"CI"` label).
- `github-actions` manager explicitly disabled in one rule; digest/pin updates and custom regex updates are still managed.
- Monthly schedule rules (10th each month) for CodeQL/Ruff and awslabs-sourced deps.
- Custom regex managers parse version env vars in `.circleci`/GitHub workflows and OpenLDAP tag format in `linux.yml`.

**Dependencies**
- Renovate runtime and schema.
- Workflow files matching the configured regex patterns.

**Integration role**
- Governs how automated dependency PRs are discovered, grouped, scheduled, and labeled.
- Complements CI maintenance without touching build logic directly.

**Risks**
- Regex managers are brittle: small formatting changes can break detection silently.
- Disabling `github-actions` manager may leave some action updates unmanaged unless covered elsewhere.
- Scheduled batching can delay security/non-urgent updates by design.

**Study notes**
- When workflow variable formats change, revalidate `matchStrings`.
- Audit overlap/conflicts between package rules to ensure intended manager precedence.

