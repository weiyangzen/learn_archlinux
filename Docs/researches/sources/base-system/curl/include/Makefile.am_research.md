# Research: sources/base-system/curl/include/Makefile.am

Source group: `group-001330-097150ada93b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/include/Makefile.am`

**Purpose**
Defines Automake behavior for the `include/` subtree in curl’s source, focusing on distribution and subdirectory traversal.

**Important symbols / configuration**
- `SUBDIRS = curl`  
  Limits build-system recursion to the `include/curl` subdirectory.
- `EXTRA_DIST = README.md`  
  Ensures `README.md` is included in distribution tarballs even if not built.
- `AUTOMAKE_OPTIONS = foreign no-dependencies`  
  - `foreign`: relaxes GNU strictness requirements for expected files/layout.  
  - `no-dependencies`: disables automatic dependency tracking in this scope.

**Dependencies**
- Depends on GNU Autotools/Automake processing (`Makefile.am` -> generated `Makefile.in`/`Makefile`).
- Assumes a `curl` subdirectory exists and is build/distribution-relevant.

**Integration role**
Acts as the top-level include-dir build manifest, delegating actual header handling to `include/curl` while controlling packaging metadata for this level.

**Risks**
- `no-dependencies` can hide dependency-related rebuild issues if sources were added here later.
- If `include/curl` structure changes, stale `SUBDIRS` can break recursion.
- Missing files in `EXTRA_DIST` can cause incomplete release artifacts.

**Study notes**
- This file is intentionally minimal; meaningful header install/export logic is likely deeper in `include/curl` build files.
- Treat it as orchestration metadata, not implementation logic.

---

## FILE: `sources/base-system/curl/include/README.md`

**Purpose**
Documents how external users should consume libcurl public headers and why they are organized under `curl/`.

**Important symbols / configuration**
- Canonical include style: `#include <curl/curl.h>`
- Compiler include path must target the directory *containing* the `curl` subdirectory.

**Dependencies**
- Depends on consumers configuring include paths correctly in their build systems.
- Implies stable public-header packaging convention across platforms/architectures.

**Integration role**
Developer-facing contract for header layout and usage, supporting API portability and forward compatibility of include paths.

**Risks**
- Misconfigured include paths by downstream users can cause compile failures.
- Non-canonical includes (e.g., direct relative paths) may be brittle against future layout changes.

**Study notes**
- Explicitly frames these headers as public and shareable across architectures.
- The guidance is compatibility-oriented: using `<curl/...>` reduces breakage from future structural refactors.

