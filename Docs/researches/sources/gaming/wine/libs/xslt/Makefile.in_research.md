# Research: sources/gaming/wine/libs/xslt/Makefile.in

Source group: `group-020292-b803696ec810`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/xslt/AUTHORS`

- **Purpose**: Project attribution record for the bundled `libxslt` code in Wine’s source tree.
- **Important symbols/configuration**: No code symbols; key maintainers/contributors are listed, including Daniel Veillard (libxml2 author), Bjorn Reese, Thomas Broyer, Windows-port contributor Igor Zlatkovic, plus many patch contributors.
- **Dependencies**: None at build/runtime; this is documentation metadata.
- **Integration role**: Supports provenance tracking, maintainership context, and downstream packaging/compliance workflows.
- **Risks**:
  - Contact details and affiliations are historical and may be stale.
  - Contributor list is not a legal substitute for license obligations in `COPYING`.
- **Study notes**:
  - Useful for tracing origin and likely design intent of core XSLT behavior (notably libxml2 lineage).
  - “Windows port” mention is relevant when assessing Wine-specific portability history.

### FILE: `sources/gaming/wine/libs/xslt/COPYING`

- **Purpose**: License terms for this subtree, split between `libxslt` and `libexslt`.
- **Important symbols/configuration**:
  - Two permissive license blocks (MIT-like wording), each with copyright and disclaimer.
  - Explicit split:
    - `libxslt`: copyright Daniel Veillard.
    - `libexslt`: copyright Thomas Broyer, Charlie Bozeman, Daniel Veillard.
  - Requires preservation of copyright/permission notice.
  - Includes no-warranty and no-endorsement clauses.
- **Dependencies**: Legal dependency for redistribution/compliance; no technical/runtime dependency.
- **Integration role**: Governs how Wine can vendor, modify, and redistribute this library code.
- **Risks**:
  - Compliance risk if notices are omitted in redistributed binaries/source packages.
  - Mixed-component licensing (`libxslt` vs `libexslt`) can be mishandled if files are re-separated or repackaged.
- **Study notes**:
  - Treat as authoritative for this vendored snapshot, but verify if upstream added newer notices in later versions.

### FILE: `sources/gaming/wine/libs/xslt/Makefile.in`

- **Purpose**: Build manifest for the static XSLT library in this Wine subtree.
- **Important symbols/configuration**:
  - `STATICLIB = libxslt.a`: target artifact is a static library.
  - `EXTRAINCL = $(XML2_PE_CFLAGS) $(XSLT_PE_CFLAGS)`: compile flags injected from XML/XSLT dependency configuration.
  - `SOURCES = ...`: core compilation unit list, including transform engine pieces (`transform.c`, `templates.c`, `variables.c`, `functions.c`, `pattern.c`, etc.) and headers (`security.h`).
- **Dependencies**:
  - Build-time dependency on external flag variables (`XML2_PE_CFLAGS`, `XSLT_PE_CFLAGS`) supplied by higher-level Wine build tooling.
  - Internal dependency on `libxslt/*` source layout matching this list.
- **Integration role**: Declares exactly which upstream `libxslt` modules are compiled into Wine’s internal static archive, defining feature surface and behavior.
- **Risks**:
  - Manual source list can drift from upstream (missing/new files), causing silent feature gaps or build issues.
  - Incorrect/missing `*_PE_CFLAGS` propagation can break headers/includes for XML/XSLT backends.
- **Study notes**:
  - This file is a quick map of implemented subsystems; start here before deep-diving individual `.c` files.
  - Compare `SOURCES` against upstream release manifests when auditing version skew.

