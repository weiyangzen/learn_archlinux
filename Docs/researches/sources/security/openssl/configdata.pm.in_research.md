# Research: sources/security/openssl/configdata.pm.in

Source group: `group-026779-b0cc0d9ff70d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/README.md`
- **Purpose:** Top-level project orientation for OpenSSL: scope (`libssl`, `libcrypto`, `openssl` CLI), how to get sources, build docs, support/contributing/legal pointers.
- **Important symbols/configuration:** Declares protocol coverage up to TLS 1.3, DTLS 1.2, QUIC v1; points to platform build notes (`NOTES-*`), migration guide (`ossl-guide-migration`), and release/manual doc branches.
- **Dependencies:** Primarily external references (RFCs, docs.openssl.org, GitHub mirror/wiki, binaries page); no executable dependency logic here.
- **Integration role:** Entry index that routes users/developers to the real operational files (`INSTALL.md`, `CONTRIBUTING.md`, `SUPPORT.md`, provider/FIPS/QUIC READMEs).
- **Risks:** Can become stale vs actual code/config behavior (especially protocol/version statements and doc links). “Main repo is private + GitHub mirror” is workflow-critical context.
- **Study notes:** Next operational docs to inspect are `INSTALL.md`, `README-PROVIDERS.md`, and `README-FIPS.md`.

## `sources/security/openssl/SUPPORT.md`
- **Purpose:** Defines official support/triage paths for users and bug reporters.
- **Important symbols/configuration:** Bug-report checklist requires `openssl version -a`, `perl configdata.pm --dump`, OS/compiler/app details, repro steps, traceback. Recommends debugging toggles (`no-asm`, remove optimization flags).
- **Dependencies:** GitHub Issues/PR workflow, OpenSSL mailing lists (`openssl-users`, `openssl-announce`, `openssl-project`), and contributing guide.
- **Integration role:** Governance/process layer connecting runtime issues to reproducible diagnostics and contribution flow.
- **Risks:** If users skip required diagnostic outputs, issues become low-quality and hard to reproduce. Mailing-list policy (subscriber posting limits) can block communication.
- **Study notes:** Correlate with `CONTRIBUTING.md` and verify issue templates in GitHub repo for consistency.

## `sources/security/openssl/VERSION.dat`
- **Purpose:** Canonical version metadata used during build/release templating.
- **Important symbols/configuration:** `MAJOR=4`, `MINOR=1`, `PATCH=0`, `PRE_RELEASE_TAG=dev`, `SHLIB_VERSION=4`, empty `RELEASE_DATE`.
- **Dependencies:** Consumed by configure/build generation machinery (e.g., scripts that derive library/package version strings).
- **Integration role:** Single source of truth for pre-release identity and ABI-facing shared-library version line.
- **Risks:** Incorrect bumping or mismatch between semantic version and `SHLIB_VERSION` can break packaging/ABI expectations.
- **Study notes:** Trace where `VERSION` is injected (e.g., `build.info` `mkinstallvars.pl` invocation and generated `opensslv.h`).

## `sources/security/openssl/build.info`
- **Purpose:** Unified build graph declaration for core OpenSSL components and generated artifacts.
- **Important symbols/configuration:**  
  - `SUBDIRS` composition with conditional test/demo inclusion based on disabled flags.  
  - Core libs: `LIBS=libcrypto libssl`, with `DEPEND[libssl]=libcrypto`.  
  - Massive `DEPEND[]` + `GENERATE[]` matrix for generated public headers and provider `*.inc` files from `*.in` templates.  
  - Provider include generation tied to `util/perl|OpenSSL/paramnames.pm` and `include/openssl/core_names.h`.  
  - Platform conditionals for shared export maps (`*.ld` via ordinals) and Windows resources (`*.rc`).  
  - Build-tree integration outputs for CMake/pkg-config and `builddata.pm`.
- **Dependencies:** Configure-derived vars (`$disabled`, `$target`, `builddata.pm`), Perl helper scripts (`mkinstallvars.pl`, `Ordinals.pm`, `mkrc.pl`, `paramnames.pm`), exporters templates.
- **Integration role:** Central contract between configuration results and concrete build outputs across Unix/Windows/CMake/pkg-config consumers.
- **Risks:** High coupling and breadth: a small dependency/generation mistake can cascade into missing symbols, stale headers, or provider capability mismatches.
- **Study notes:** For debugging build issues, inspect generated `builddata.pm`, resolved disable list, and whether `GENERATE` prerequisites are actually rebuilt.

## `sources/security/openssl/config`
- **Purpose:** Minimal POSIX shell entrypoint that forwards to `Configure`.
- **Important symbols/configuration:** `THERE=\`dirname $0\`` then `exec "$THERE/Configure" "$@"`.
- **Dependencies:** Requires `Configure` script at same relative location and executable shell environment.
- **Integration role:** Convenience wrapper so users run `./config ...` instead of invoking `Configure` directly.
- **Risks:** Relies on path resolution via script location; unusual invocation contexts/symlink setups may affect behavior.
- **Study notes:** Behavior is intentionally thin; real logic is in `Configure`.

## `sources/security/openssl/config.com`
- **Purpose:** OpenVMS command procedure that selects target architecture/options then runs `Configure`.
- **Important symbols/configuration:** Parses `-32/-64`, `-d`, `-t`, `-v`, `-h`; builds target string `vms-<arch><-P32/-P64>`; supports dry-run and verbose modes.
- **Dependencies:** OpenVMS lexical functions (`f$getsyi`, `F$EDIT`, etc.), Perl availability, local `Configure`.
- **Integration role:** VMS-specific bootstrap equivalent to `config`, preserving platform-native argument handling.
- **Risks:** Limited arg parsing window (`P1..P8`), so very long arg lists may truncate; VMS-specific quoting/concatenation can be fragile.
- **Study notes:** If VMS build failures occur, verify computed `target` and emitted verbose `PERL ... Configure` command first.

## `sources/security/openssl/configdata.pm.in`
- **Purpose:** Template for generated `configdata.pm`, acting both as a configuration data module and an interactive maintenance/query script.
- **Important symbols/configuration:**  
  - Exports `%config`, `%target`, `%disabled`, `%withargs`, `%unified_info`, `@disablables`.  
  - Path normalization helper (`_fixup_path`) ensures absolute Unix-style paths, including VMS conversion.  
  - No-arg mode regenerates build file(s) and updates `include/openssl/configuration.h` + `apps/include/configuration.h`.  
  - CLI options for dumps (`--dump`, `--target`, etc.), reconfigure (`--reconf`), and query (`--query` via `OpenSSL::Config::Query`).
- **Dependencies:** Perl core modules plus OpenSSL Perl tooling (`OpenSSL::Util`, `OpenSSL::Template`, `gentemplate`, `OpenSSL::fallback`, `OpenSSL::Config::Query`), generated values inserted by `Configure`.
- **Integration role:** Primary introspection/rebuild surface for configured build state; many support/debug workflows reference it.
- **Risks:** Generated file should not be manually edited; re-generation overwrites. `eval`-based query execution is powerful but should be treated as trusted-local tooling.
- **Study notes:** In practice, `perl configdata.pm --dump` is the quickest full-state snapshot when diagnosing configuration/build discrepancies.

## `sources/security/openssl/funding.json`
- **Purpose:** Machine-readable funding manifest describing ownership entity, project metadata, donation channels, and sponsorship tiers.
- **Important symbols/configuration:** Manifest `version` (`v1.0.0`), owner entity (OpenSSL Software Foundation), project descriptor (`openssllibrary`), channels (`bank`, GitHub Sponsors), tiered yearly plans with USD amounts.
- **Dependencies:** External funding endpoints (foundation/library websites, GitHub Sponsors) and likely ecosystem tooling that reads funding manifests.
- **Integration role:** Non-build governance/financing metadata that can be consumed by platforms, automation, or donors.
- **Risks:** Financial/contact data can become outdated; metadata drift may mislead donors or automation that assumes current pricing/channels.
- **Study notes:** Treat as policy/ops metadata; validate periodically against official foundation and sponsors pages.

