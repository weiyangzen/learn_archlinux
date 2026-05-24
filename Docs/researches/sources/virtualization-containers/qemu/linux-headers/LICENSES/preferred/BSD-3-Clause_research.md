# Research: sources/virtualization-containers/qemu/linux-headers/LICENSES/preferred/BSD-3-Clause

Source group: `group-036472-33ee110c9b1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-headers/LICENSES/preferred/BSD-2-Clause`

- **Purpose**: Canonical license text + metadata entry for SPDX identifier `BSD-2-Clause` in the QEMU vendored Linux headers license catalog.
- **Important symbols/config**:
  - `Valid-License-Identifier: BSD-2-Clause`
  - `SPDX-URL: https://spdx.org/licenses/BSD-2-Clause.html`
  - Usage directive: add `SPDX-License-Identifier: BSD-2-Clause` in source comments per licensing rules.
- **Dependencies**:
  - Relies on SPDX identifier parsing/validation in build or compliance tooling.
  - References external licensing placement guidelines (not included in this file).
- **Integration role**:
  - Acts as a normalized reference for license scanners and for developers tagging source files consistently.
  - Supports redistribution compliance by embedding the full license terms.
- **Risks**:
  - Incorrect SPDX tag usage in source files can create compliance gaps despite this reference existing.
  - Placeholder fields (`<year> <owner>`) must be concretized in actual copyrighted works.
- **Study notes**:
  - Key obligations are notice retention in source/binary redistribution plus warranty/liability disclaimer.
  - No endorsement restriction (distinguishes it from BSD-3-Clause).

## `sources/virtualization-containers/qemu/linux-headers/LICENSES/preferred/BSD-3-Clause`

- **Purpose**: Canonical SPDX-mapped text for `BSD-3-Clause` in the same preferred license set.
- **Important symbols/config**:
  - `Valid-License-Identifier: BSD-3-Clause`
  - `SPDX-URL: https://spdx.org/licenses/BSD-3-Clause.html`
  - Usage directive: `SPDX-License-Identifier: BSD-3-Clause`.
  - Clause 3 adds non-endorsement language.
- **Dependencies**:
  - Same SPDX/compliance tooling dependency pattern as BSD-2 entry.
  - Depends on external licensing rules doc for correct tag placement.
- **Integration role**:
  - Provides machine-readable + human-readable anchor for classifying BSD-3-licensed files in vendored headers.
- **Risks**:
  - Confusing BSD-2 vs BSD-3 can miss the endorsement prohibition requirement.
  - Placeholder copyright line still needs real attribution in consuming files.
- **Study notes**:
  - Compare directly with BSD-2 when auditing provenance; the operational delta is primarily the endorsement restriction.

## `sources/virtualization-containers/qemu/linux-headers/LICENSES/preferred/GPL-2.0`

- **Purpose**: Full GPLv2 license reference with accepted SPDX variants for code that is GPL-2.0-only or GPL-2.0-or-later.
- **Important symbols/config**:
  - Valid identifiers listed:
    - `GPL-2.0`, `GPL-2.0-only`, `GPL-2.0+`, `GPL-2.0-or-later`
  - `SPDX-URL: https://spdx.org/licenses/GPL-2.0.html`
  - Usage guide explicitly maps identifier choice to “only” vs “or later” semantics.
- **Dependencies**:
  - SPDX-aware tooling must interpret synonym identifiers correctly.
  - Compliance workflows must track source-offer obligations for binary/object redistribution.
- **Integration role**:
  - Legal baseline for copyleft-governed files inside the imported Linux headers tree.
  - Clarifies licensing intent at file level via SPDX tags while retaining full GPL terms for distribution.
- **Risks**:
  - Mislabeling `-only` vs `-or-later` materially changes downstream relicensing rights.
  - GPL redistribution conditions (source availability, notices, no extra restrictions) can be violated in packaging pipelines.
  - License compatibility issues may arise if mixed with incompatible proprietary distribution expectations.
- **Study notes**:
  - For audits, focus on Sections 2–3 (derivatives and source distribution) and identifier selection correctness.
  - The file is policy-defining, not executable; risk is procedural/compliance, not runtime behavior.

