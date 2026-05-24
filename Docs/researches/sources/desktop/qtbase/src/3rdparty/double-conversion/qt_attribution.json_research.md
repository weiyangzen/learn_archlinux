# Research: sources/desktop/qtbase/src/3rdparty/double-conversion/qt_attribution.json

Source group: `group-013889-b6699328ceb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/double-conversion/LICENSE`

- **Purpose**: Defines redistribution and liability terms for the bundled `double-conversion` third-party code.
- **Important symbols/configuration**:
  - Standard BSD-3-Clause conditions:
    - retain copyright/conditions/disclaimer in source
    - reproduce notices in binary redistributions
    - no endorsement using Google/contributor names without permission
  - Warranty/liability disclaimer (`"AS IS"`, no implied warranties, no consequential liability).
- **Dependencies**: Legal dependency for any source/binary distribution that includes this component.
- **Integration role**: Primary legal text referenced by attribution metadata (`LicenseFile: "LICENSE"` in `qt_attribution.json`).
- **Risks**:
  - Compliance risk if notice text is omitted from redistributed binaries/docs.
  - Branding/legal risk if product messaging implies Google/contributor endorsement.
- **Study notes**: Copyright years here are `2006-2011`, which should be checked against other metadata files for consistency.

### FILE: `sources/desktop/qtbase/src/3rdparty/double-conversion/REUSE.toml`

- **Purpose**: REUSE compliance annotation mapping files to SPDX copyright/license metadata.
- **Important symbols/configuration**:
  - `version = 1`
  - `[[annotations]]` with:
    - `path = ["double-conversion/*"]`
    - `precedence = "closest"`
    - `SPDX-FileCopyrightText = "Copyright 2006-2012, the V8 project authors"`
    - `SPDX-License-Identifier = "BSD-3-Clause"`
- **Dependencies**: Depends on REUSE/SPDX tooling conventions; affects automated license scanning.
- **Integration role**: Machine-readable license declaration for the vendored subtree.
- **Risks**:
  - Path pattern may miss files outside `double-conversion/*` if layout changes.
  - Year range (`2006-2012`) differs from `LICENSE` (`2006-2011`), potential metadata drift.
- **Study notes**: `precedence = "closest"` implies this annotation should override broader rules when applicable.

### FILE: `sources/desktop/qtbase/src/3rdparty/double-conversion/qt_attribution.json`

- **Purpose**: Qt attribution manifest describing third-party component identity, version, usage, and licensing.
- **Important symbols/configuration**:
  - Identity: `Id: "doubleconversion"`, `Name`, `Homepage`
  - Qt mapping: `QDocModule: "qtcore"`, `QtUsage` notes `-system-doubleconversion` / `-no-doubleconversion`
  - Supply-chain metadata: `Version: "3.4.0"`, `DownloadLocation`, `PURL`, `CPE`
  - Licensing: `LicenseId: "BSD-3-Clause"`, `LicenseFile: "LICENSE"`, copyright.
- **Dependencies**: Consumes/links to `LICENSE`; tied to Qt documentation/build attribution systems.
- **Integration role**: Central metadata node for compliance documentation, component provenance, and optional build/system-library substitution guidance.
- **Risks**:
  - Version/URL/CPE/PURL can become stale if bundled source updates without metadata sync.
  - Same copyright-year mismatch as above (`2006-2012` vs `LICENSE`).
- **Study notes**: `QtUsage` indicates this dependency may be replaced or disabled at configure time, relevant for distro packaging and compliance scope.

