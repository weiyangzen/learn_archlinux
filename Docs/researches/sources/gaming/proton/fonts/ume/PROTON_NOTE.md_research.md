# Research: sources/gaming/proton/fonts/ume/PROTON_NOTE.md

Source group: `group-017942-cf43fcd08d9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/fonts/ume/PROTON_NOTE.md`

- **Purpose**
  - Documents the exact UmeFont source/version (`670`) used for Proton font provisioning, with upstream project and tarball links.
  - Records the selected font files likely intended for install/use in this repo context.

- **Important symbols / configuration**
  - Version marker: `UmeFont (version 670)`.
  - Upstream project URL: `https://osdn.net/projects/ume-font/`.
  - Download artifact: `umefont_670.tar.xz`.
  - Listed font assets:
    - `ume-tgo4.ttf` (Ume Gothic)
    - `ume-pgo4.ttf` (Ume P Gothic)
    - `ume-ugo4.ttf` (Ume UI Gothic)
  - Licensing pointer: `See license.html for details`.
  - Rationale note: metric compatibility with MS Japanese fonts (plus ArchWiki reference).

- **Dependencies**
  - External hosting on OSDN for both project metadata and release tarball.
  - Local dependency on `license.html` for legal terms.
  - Informational dependency on ArchWiki page for compatibility motivation.

- **Integration role**
  - Acts as provenance + intent metadata for bundled/used Japanese fallback fonts in Proton-related sources.
  - Helps maintain deterministic font choice by pinning a specific upstream release.

- **Risks**
  - Link rot or upstream artifact removal can break reproducibility.
  - No checksum/signature recorded here; supply-chain verification appears out-of-band.
  - Version pinned in note may drift from actual bundled binaries if not audited.

- **Study notes**
  - Treat this file as source-of-truth for *which* Ume release and *why*.
  - Cross-check actual font files in repo/build scripts against the three listed filenames and version `670`.

## `sources/gaming/proton/fonts/ume/license.html`

- **Purpose**
  - Provides the UmeFont family license text (Japanese + English), covering redistribution/use terms.

- **Important symbols / configuration**
  - License scope enumerates many Ume family variants (Gothic/P Gothic/UI Gothic/Hy Gothic/Mincho families and subvariants).
  - Key grant (English section): unlimited permission to use/copy/distribute, with or without modification, including commercial use.
  - Warranty disclaimer: provided “AS IS” without warranty.
  - Encoding declaration indicates UTF-8 content.

- **Dependencies**
  - No runtime dependency; this is legal documentation.
  - Depends on consumers honoring bundled license inclusion in redistribution paths.

- **Integration role**
  - Serves as legal basis for including and redistributing Ume fonts in this repository/proton-font workflow.
  - Supports compliance when packaging or shipping font assets downstream.

- **Risks**
  - Custom/non-SPDX-style license wording may require manual compliance review by tooling/policy gates.
  - If redistribution omits this file, downstream license traceability may be weakened.

- **Study notes**
  - English section is sufficient for quick legal interpretation; Japanese section is canonical parallel text.
  - For compliance automation, map this text to an internal license classification rather than assuming a standard SPDX ID.

