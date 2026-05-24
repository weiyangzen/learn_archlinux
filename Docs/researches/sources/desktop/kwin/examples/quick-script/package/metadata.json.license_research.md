# Research: sources/desktop/kwin/examples/quick-script/package/metadata.json.license

Source group: `group-010944-0328b589bc48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/examples/quick-script/package/metadata.json`

- **Purpose**: KPackage manifest for a KWin example script package using a QtQuick/declarative script API.
- **Important symbols/configuration**:
  - `KPackageStructure: "KWin/Script"` declares package type expected by KWin.
  - `KPlugin` block provides plugin metadata:
    - `Id: "quick-script"` unique plugin identifier.
    - `Name`, `Description`, `Icon` define UI-facing identity.
    - `EnabledByDefault: false` prevents automatic activation.
    - `License: "MIT"` states plugin code license.
    - `Authors` currently uses placeholder identity (`Your Name`, `user@example.com`).
  - `X-Plasma-API: "declarativescript"` selects declarative/QtQuick scripting interface.
- **Dependencies**:
  - KDE Frameworks plugin metadata schema (`KPlugin`).
  - KWin script loader for `KWin/Script` packages.
  - Plasma declarative scripting runtime implied by `X-Plasma-API`.
- **Integration role**: Entry metadata KWin reads to discover/list/install this example script package and decide loading behavior/default state.
- **Risks**:
  - Placeholder author fields can leak into distributed builds/docs.
  - `Id` collisions if reused across multiple local test scripts.
  - API compatibility risk if `declarativescript` expectations change across Plasma/KWin versions.
- **Study notes**:
  - Correlate this manifest with package payload files (likely `contents/` QML script entrypoints) to see runtime behavior.
  - Check how KWin consumes `EnabledByDefault` and `Id` during install/update lifecycle.

## `sources/desktop/kwin/examples/quick-script/package/metadata.json.license`

- **Purpose**: REUSE/SPDX sidecar declaring license metadata for `metadata.json`.
- **Important symbols/configuration**:
  - `SPDX-FileCopyrightText: None`
  - `SPDX-License-Identifier: CC0-1.0`
- **Dependencies**:
  - SPDX/REUSE tooling conventions for per-file licensing.
- **Integration role**: Ensures compliance scanners can classify this metadata file’s license independently of script code license (`MIT` in `metadata.json`).
- **Risks**:
  - Potential confusion between file-level license (`CC0-1.0` for metadata text) and plugin project/license (`MIT` for script/package content).
- **Study notes**:
  - Verify repository-wide REUSE pattern: sidecar `.license` files may intentionally differ from in-file plugin license fields.

