# Research: sources/desktop/qtbase/src/3rdparty/xcb/qt_attribution.json

Source group: `group-014082-94d056922ddf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/xcb/LICENSE`

- **Purpose**: Defines the legal terms for the bundled `xcb-xinput` third-party code (MIT license text).
- **Important symbols/configuration**:
  - Core grant: free use/copy/modify/distribute/sublicense/sell.
  - Conditions: copyright + permission notice must be retained.
  - Warranty/liability disclaimer: software provided “AS IS”.
  - Name-use restriction: authors/institutions cannot be used for promotion without permission.
- **Dependencies**: Legal dependency for redistribution/compliance; no runtime/code dependency.
- **Integration role**: Governs how Qt can ship and redistribute this vendored component.
- **Risks**:
  - Packaging/compliance risk if notice text is omitted from binary/source distributions.
  - Marketing/legal risk if author names are used in promotional material improperly.
- **Study notes**: This is standard MIT plus explicit non-endorsement language; ensure downstream redistribution pipelines preserve it.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/xcb/README`

- **Purpose**: Documents provenance and local modifications to bundled `xcb-xinput` sources used by Qt.
- **Important symbols/configuration**:
  - Base generated from `libxcb 1.13` + `xcb-proto 1.13`.
  - Removed APIs:
    - Pointer Barriers API (needs newer xfixes/proto combo)
    - SendExtensionEvent API (needs `xcb_raw_generic_event_t` from newer libxcb context)
  - Added patches:
    - Forward-compat fix for X Server 21.1 unknown XI device classes (`xinput-device-class-sizeof.patch`)
    - Touchpad gesture support (`touchpad-gestures-*.patch`)
  - Include/layout patches for system includes:
    - `fixup-xinput-h.patch`
    - `fixup-xinput-c.patch`
  - Build/config switch context: bundled copy can be dropped once minimum libxcb reaches 1.15.
- **Dependencies**:
  - Runtime/protocol dependency on XInput/X server behavior.
  - Version coupling with `libxcb`, `xcb-proto`, and X server XI 2.4 behavior.
  - References upstream MRs for rationale/history.
- **Integration role**: Explains why Qt vendors and patches this code in XCB platform plugin path, instead of always using system `xcb-xinput`.
- **Risks**:
  - Divergence from upstream libxcb may increase maintenance burden.
  - Mixed-client XI version negotiation scenario can still trigger severe failures without this patching strategy.
  - Future libxcb bumps may make bundled logic obsolete; risk of stale vendored code if not revisited.
- **Study notes**:
  - Key architectural point: this is compatibility glue around protocol evolution (XI 2.4 gestures vs older parsing assumptions).
  - Patch list here is the map for auditing local delta vs upstream.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/xcb/REUSE.toml`

- **Purpose**: REUSE metadata declaring SPDX licensing/copyright for this subtree.
- **Important symbols/configuration**:
  - `version = 1`
  - `[[annotations]]`
    - `path = ["**"]` (applies broadly)
    - `precedence = "closest"`
    - `SPDX-FileCopyrightText` entries (three copyright groups)
    - `SPDX-License-Identifier = "MIT"`
- **Dependencies**: Consumed by REUSE/SPDX compliance tooling in CI/release/legal workflows.
- **Integration role**: Machine-readable license attribution for all files under this directory, aligning with Qt’s third-party compliance process.
- **Risks**:
  - Broad `["**"]` annotation can mask per-file exceptions if any appear later.
  - If file ownership/license changes upstream, metadata drift can create compliance inaccuracies.
- **Study notes**: Treat as compliance source-of-truth for automated scanners; verify with actual headers when updating vendored content.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/xcb/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for `xcb-xinput`.
- **Important symbols/configuration**:
  - `Id`: `xcb-xinput`
  - `QDocModule`: `qtgui`
  - `QtUsage`: used by XCB platform plugin when system `xcb-xinput` missing or `-bundled-xcb-xinput` is selected; `-no-bundled-xcb-xinput` forces system use.
  - License fields: `License`/`LicenseId` = MIT, `LicenseFile` = `LICENSE`
  - Metadata: `Homepage`, `PURL`, `Copyright`.
- **Dependencies**: Hooks into Qt documentation, attribution generation, and packaging/legal reporting tooling.
- **Integration role**: Connects build-time choice (bundled vs system) with disclosure/compliance artifacts for Qt GUI/XCB platform stack.
- **Risks**:
  - Inaccurate `QtUsage` or license metadata can mislead packagers and create compliance defects.
  - If build flags or dependency logic change, attribution text can become stale.
- **Study notes**: This file is the policy/documentation counterpart to README’s technical rationale; keep them synchronized when vendoring strategy changes.

