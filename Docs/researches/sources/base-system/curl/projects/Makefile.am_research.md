# Research: sources/base-system/curl/projects/Makefile.am

Source group: `group-001358-889a265db433`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/projects/Makefile.am`

### Purpose
Automake fragment for the `projects/` area, mainly distributing platform/package support assets (especially OS/400) and wiring optional source-style checks.

### Important symbols / configuration
- `SUBDIRS = vms`: only `vms` is descended into for sub-build logic.
- `EXTRA_DIST = ...`: explicitly includes `README.md` and many `OS400/*` scripts, headers, C files, templates, and command files in distribution tarballs.
- Checksrc verbosity switch:
  - `CHECKSRC = $(CS_$(V))`
  - `CS_0` prints `RUN` banner, `CS_1` silent, default `CS_ = $(CS_0)`.
- `checksrc` target runs:
  - `@PERL@ $(top_srcdir)/scripts/checksrc.pl -D$(srcdir)/OS400 $(srcdir)/OS400/*.[ch]`
- Conditional hook:
  - Under `NOT_CURL_CI` + `DEBUGBUILD`, `all-local: checksrc` makes style scan run on normal `make` in debug builds.

### Dependencies
- GNU autotools/automake variable context (`SUBDIRS`, `EXTRA_DIST`, `all-local`).
- Perl interpreter substituted as `@PERL@`.
- Curl repo script: `scripts/checksrc.pl`.
- OS/400 source files matching `OS400/*.[ch]`.

### Integration role
Bridges packaging-oriented project assets into release distribution and adds lightweight style enforcement for OS/400 C sources during local debug-oriented builds.

### Risks / caveats
- Style check scope is narrow (`OS400/*.[ch]` only); other extensions/paths are not covered.
- Check execution depends on build flags (`NOT_CURL_CI`, `DEBUGBUILD`) and may not run in many environments.
- Wildcard expansion can fail/no-op if expected files are absent or renamed.

### Study notes
- This file is more about distribution and developer hygiene than compilation of curl core.
- The OS/400 footprint in `EXTRA_DIST` signals maintained downstream packaging/tooling support for that platform.

---

## FILE: `sources/base-system/curl/projects/README.md`

### Purpose
Top-level explanation for `projects/`: it stores special packaging information, templates, scripts, and docs for platform-specific binary/source packaging workflows.

### Important symbols / configuration
- No build symbols; plain documentation.
- SPDX marker: `SPDX-License-Identifier: curl`.

### Dependencies
- Conceptual dependency on subdirectory content (platform/package assets), not runtime/build dependencies.

### Integration role
Acts as orientation metadata for maintainers/packagers, clarifying why this directory exists and who should use it.

### Risks / caveats
- Very high-level; does not map specific subdirectories/files to workflows, so users must inspect per-platform docs/scripts directly.

### Study notes
- Treat as an index/introduction, not an operational guide.

