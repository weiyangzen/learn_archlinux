# Research: sources/desktop/qtbase/src/3rdparty/icc/qt_attribution.json

Source group: `group-013995-796bd38f18b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/icc/LICENSE.txt`
- **Purpose:** Defines the custom license terms for `sRGB2014.icc` bundled in Qt’s `3rdparty/icc`.
- **Important symbols/configuration:** No code symbols; key legal constraints are:
  - free copy/distribute/embed/use/sell rights,
  - altered versions must remove original identification/copyright,
  - altered versions must not be represented as original.
- **Dependencies:** Legal dependency on ICC-provided terms; references upstream source URL `http://www.color.org/srgbprofiles.xalter`.
- **Integration role:** Provides the license text referenced by Qt attribution metadata for compliance when shipping PDF/A-related functionality.
- **Risks:** If profile is modified but identifiers are not removed, distribution may violate license terms.
- **Study notes:** Treat as a permissive-but-conditional data license (`LicenseRef-ICC-License`), not a standard SPDX OSI license id.

### `sources/desktop/qtbase/src/3rdparty/icc/REUSE.toml`
- **Purpose:** REUSE compliance mapping for this directory.
- **Important symbols/configuration:**
  - `version = 1`
  - `path = ["**"]` with `precedence = "closest"`
  - `SPDX-FileCopyrightText = "Copyright International Color Consortium, 2015"`
  - `SPDX-License-Identifier = "LicenseRef-ICC-License"`
- **Dependencies:** Depends on REUSE/SPDX tooling conventions used by Qt’s compliance pipeline.
- **Integration role:** Ensures all files in this subtree inherit consistent copyright/license metadata.
- **Risks:** Broad `["**"]` annotation can mask file-specific exceptions if new files with different licensing are added.
- **Study notes:** Check for directory-local overrides if additional files are introduced later.

### `sources/desktop/qtbase/src/3rdparty/icc/qt_attribution.json`
- **Purpose:** Qt third-party attribution manifest entry for the bundled ICC profile.
- **Important symbols/configuration:**
  - `Id`: `icc-srgb-color-profile`
  - `QDocModule`: `qtgui`
  - `QtUsage`: embedded into PDF/A-1b via `QPrinter/QPdfWriter`
  - `Files`: `sRGB2014.icc`
  - `LicenseId`: `LicenseRef-ICC-License`
  - `LicenseFile`: `LICENSE.txt`
  - `PURL`: generic package URL pointing to color.org
- **Dependencies:** Consumed by Qt documentation/compliance tooling for third-party notices.
- **Integration role:** Connects binary asset to module usage, license id, and notice text for release/legal reporting.
- **Risks:** `Homepage`/`PURL` use `http` and “No upstream: treat as final”; stale metadata may reduce traceability if upstream location changes.
- **Study notes:** This file is the authoritative integration metadata; keep it aligned with `REUSE.toml` and `LICENSE.txt`.

### `sources/desktop/qtbase/src/3rdparty/icc/sRGB2014.icc`
- **Purpose:** Binary ICC color profile asset (`sRGB2014`) used for color-managed PDF/A-1b output.
- **Important symbols/configuration (from embedded tags in dump):**
  - Profile signature `acsp`
  - Device/profile class and color space markers (`mntr`, `RGB`, `XYZ`)
  - Tag set includes `desc`, `cprt`, `wtpt`, `rTRC/gTRC/bTRC`, `rXYZ/gXYZ/bXYZ`, `chad`, `lumi`, `meas`, `tech`, `vued`
  - Embedded description string: `IEC 61966-2-1 Default RGB Colour Space - sRGB`
  - Embedded copyright string: `Copyright International Color Consortium, 2015`
- **Dependencies:** Runtime consumers in Qt GUI/PDF stack; no build-time source dependencies (data blob).
- **Integration role:** Packaged third-party data file embedded/used when generating PDF/A-1b compliant documents.
- **Risks:** Binary asset integrity is critical; accidental edits/corruption can silently affect color fidelity or PDF/A conformance.
- **Study notes:** Validate by checksum and ICC-aware tools rather than text diff; treat as immutable vendor asset unless intentionally replaced.

