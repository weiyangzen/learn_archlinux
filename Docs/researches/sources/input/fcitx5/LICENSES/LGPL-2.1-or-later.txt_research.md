# Research: sources/input/fcitx5/LICENSES/LGPL-2.1-or-later.txt

Source group: `group-022540-f962f5fc01c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/LICENSES/LGPL-2.1-or-later.txt`

- **Purpose**: Canonical license text for GNU LGPL v2.1 “or later”; defines redistribution/modification/linking rights and obligations for covered library code.
- **Important symbols/configuration**:
  - License identifier implied by filename: `LGPL-2.1-or-later`.
  - Core operative areas: Sections 2 (modified library conditions), 5–6 (linking and executable distribution duties), 15–16 (no warranty/liability).
  - “Or later” grants recipients version choice among FSF-published later LGPL versions.
- **Dependencies**:
  - Legal dependency on accompanying copyright notices in covered source/binaries.
  - If distributing linked executables, operational dependency on relinkability path (object files or suitable shared-library mechanism per §6).
- **Integration role in repo**:
  - Acts as compliance artifact under `LICENSES/` for third-party components (here, fcitx5 inputs).
  - Supports packaging/audit workflows that map source artifacts to license texts.
- **Risks**:
  - Misclassification risk between “work based on the Library” vs “work that uses the Library” can cause under-compliance.
  - Static linking/object distribution without relinking materials can violate §6.
  - Mixing with incompatible proprietary license constraints (patent/redistribution limits) can block lawful distribution (§11).
- **Study notes**:
  - Focus review on §§5–6 for engineering distribution model decisions.
  - Keep NOTICE/license-copy propagation explicit in build/release pipelines.
  - Treat as legal text source-of-truth; do not edit content.

## FILE: `sources/input/fcitx5/LICENSES/Unicode-DFS-2016.txt`

- **Purpose**: Unicode Data Files and Software permissive license text (Unicode DFS 2016 family) covering Unicode data/code reuse terms.
- **Important symbols/configuration**:
  - Copyright window in text: `1991–2022 Unicode, Inc.`
  - Main condition: include copyright+permission notice in copies or associated docs.
  - Explicit warranty/liability disclaimer and trademark-style name-use restriction.
- **Dependencies**:
  - Compliance depends on preserving notice text in redistributed data/software or documentation.
  - References Unicode-hosted directories to define scope of “Data Files” and “Software.”
- **Integration role in repo**:
  - License evidence for Unicode-derived tables/data/code bundled via fcitx5 or related text-processing assets.
  - Enables downstream redistribution with minimal copyleft obligations compared to LGPL components.
- **Risks**:
  - Omitting notice in packaged artifacts/docs is primary compliance failure mode.
  - Scope ambiguity if files are transformed/generated from Unicode inputs without retaining attribution trail.
- **Study notes**:
  - Track which generated assets originate from Unicode sources and ensure notice propagation.
  - In mixed-license bundles, keep this permissive notice separate from copyleft obligations to avoid policy confusion.

