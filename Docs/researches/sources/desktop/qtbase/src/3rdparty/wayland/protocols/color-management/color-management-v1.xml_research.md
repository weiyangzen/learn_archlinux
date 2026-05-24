# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/color-management/color-management-v1.xml

Source group: `group-014052-98c19ffe0834`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/color-management/REUSE.toml`
- **Purpose**: REUSE/SPDX metadata for license compliance of this bundled protocol directory.
- **Important symbols/config**:
  - `version = 1` (REUSE file format version).
  - `[[annotations]]` for `path = "color-management-v1.xml"`.
  - `precedence = "closest"` so this annotation applies at nearest scope.
  - `SPDX-FileCopyrightText` and `SPDX-License-Identifier = "MIT"`.
- **Dependencies**: REUSE tooling and SPDX-aware license scanners.
- **Integration role**: Legal metadata layer for the vendored Wayland XML protocol used by Qt.
- **Risks**:
  - Drift between SPDX metadata and actual upstream file copyright/license.
  - If more files are added later without annotations, compliance may become partial.
- **Study notes**: Cross-check this file against `qt_attribution.json` and XML header when updating protocol revisions.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/color-management/color-management-v1.xml`
- **Purpose**: Defines Wayland `color_management_v1` staging protocol for output/surface color metadata, HDR signaling, and image-description negotiation.
- **Important symbols/config**:
  - Core manager: `wp_color_manager_v1` (singleton), capability discovery via `supported_*` events + `done`.
  - Main objects:
    - `wp_color_management_output_v1` (output image description + change notification).
    - `wp_color_management_surface_v1` (set/unset surface image description, render intent).
    - `wp_color_management_surface_feedback_v1` (preferred description hinting).
    - Creators: `wp_image_description_creator_icc_v1`, `wp_image_description_creator_params_v1`.
    - Result object: `wp_image_description_v1` (`ready`/`failed`, optional `get_information`).
    - Info carrier: `wp_image_description_info_v1` (one-shot event dump + `done` destructor).
  - Key enums:
    - Manager: `render_intent`, `feature`, `primaries`, `transfer_function`.
    - Errors/causes per interface (`unsupported_feature`, `not_ready`, `low_version`, `no_output`, etc.).
  - Protocol mechanics:
    - Feature-gated requests (must be advertised first).
    - Async creation lifecycle (`ready` or `failed`); not-ready objects are mostly unusable.
    - Surface state is double-buffered and applied on `wl_surface.commit`.
    - Numeric scaling conventions (`xy * 1,000,000`, luminance min `* 10,000`, TF exponent `* 10,000`).
- **Dependencies**:
  - Wayland core objects (`wl_output`, `wl_surface`, `wl_output.done`).
  - ICC and color standards referenced in spec text (ICC.1:2022, ITU H.273, BT.2100/ST2084/HLG, etc.).
  - Wayland protocol codegen/scanner in consumers.
- **Integration role**: Contract file from which client/compositor bindings are generated; Qt uses it to interoperate with compositor color-management capabilities.
- **Risks**:
  - Marked “testing phase” (staging): behavior and interface details can evolve with version bumps.
  - Easy implementation bugs around async readiness, inert-object handling, and feature negotiation.
  - Unit/scale conversion errors can silently corrupt color intent.
  - ICC fd/size/offset validation and delayed read semantics are security/robustness sensitive.
- **Study notes**:
  - Model it as state machines: manager discovery, image-description creation, surface attach/commit.
  - Track which creation paths allow `get_information` (not all do).
  - Pay attention to identity semantics (`ready(identity)`) for deduplication and lifetime limits.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/color-management/qt_attribution.json`
- **Purpose**: Qt third-party attribution manifest for the bundled Wayland color-management protocol.
- **Important symbols/config**:
  - `Id`: `wayland-color-management-protocol`
  - `QDocModule`: `qtwaylandcompositor`
  - `QtUsage`: used in Qt Wayland platform plugin
  - `Files`: `color-management-v1.xml`
  - `Version`: `1`
  - `DownloadLocation`: upstream raw URL (wayland-protocols `1.45`, staging path)
  - License fields (`MIT`, `LicenseFile`, copyright block).
- **Dependencies**: Qt attribution/legal tooling and documentation generation pipelines.
- **Integration role**: Bridges vendored source to Qt’s compliance/docs metadata and upstream provenance.
- **Risks**:
  - Metadata drift if XML is updated without adjusting `Version`, URL, or copyright years.
  - Potential mismatch with `REUSE.toml`/actual file content if one is edited independently.
- **Study notes**: Treat this as lock metadata; update in tandem with protocol file refreshes and license annotations.

