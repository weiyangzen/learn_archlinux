# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/wayland/qt_attribution.json

Source group: `group-014068-b2f851edce2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wayland/README`

**Purpose**
- Minimal provenance pointer: this directory’s `wayland.xml` is sourced from the Wayland version referenced in `qtwayland/README`.

**Important symbols/configuration**
- No structured config; the key contract is textual: “version defined in qtwayland/README”.

**Dependencies**
- Implicit dependency on `qtwayland/README` for authoritative upstream version selection.

**Integration role**
- Acts as a maintenance breadcrumb for vendored protocol origin/version policy in Qt’s 3rdparty Wayland protocol copy.

**Risks**
- Very terse; easy for version provenance to become ambiguous if `qtwayland/README` changes or is not checked during updates.

**Study notes**
- Verify that `qt_attribution.json` `Version`/`DownloadLocation` matches whatever `qtwayland/README` currently declares.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wayland/REUSE.toml`

**Purpose**
- Defines SPDX/REUSE metadata for licensing and copyright of vendored `wayland.xml`.

**Important symbols/configuration**
- `version = 1`
- `[[annotations]]` targeting `path = "wayland.xml"` with `precedence = "closest"`.
- `SPDX-License-Identifier = "MIT"`.
- Multiple `SPDX-FileCopyrightText` entries for original upstream authors/organizations.

**Dependencies**
- Consumed by REUSE/SPDX compliance tooling in CI/release/legal workflows.

**Integration role**
- Legal compliance anchor for this specific third-party artifact inside Qt source tree.

**Risks**
- If `wayland.xml` is replaced with a different upstream revision/copyright set and this file is not updated, compliance metadata may become stale.

**Study notes**
- Check alignment with `qt_attribution.json` copyright/license fields and `../MIT_LICENSE.txt`.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wayland/qt_attribution.json`

**Purpose**
- Qt attribution manifest entry for bundled “Wayland Protocol” third-party content.

**Important symbols/configuration**
- `Id`: `wayland-protocol`
- `QDocModule`: `qtwaylandcompositor`
- `QtUsage`: used by Qt Wayland compositor and platform plugin.
- `Files`: `wayland.xml`
- Upstream pinning: `Version: 1.24.0`, `DownloadLocation` points to Wayland GitLab raw protocol XML.
- License mapping: `LicenseId: MIT`, `LicenseFile: ../MIT_LICENSE.txt`.

**Dependencies**
- Qt documentation/licensing attribution generation pipeline.
- Depends on correctness of version/download URL and local license file path.

**Integration role**
- Human/machine-readable legal + provenance metadata that links vendored XML to upstream source and Qt module usage.

**Risks**
- Drift risk between this pinned `1.24.0` metadata and actual `wayland.xml` contents.
- If upstream URL layout changes, provenance link may rot.

**Study notes**
- During updates, treat `Version`, `DownloadLocation`, `Files`, and copyright block as an atomic set.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wayland/wayland.xml`

**Purpose**
- Canonical Wayland core protocol definition used for code generation and ABI-level client/compositor interaction contracts.

**Important symbols/configuration**
- Root protocol: `<protocol name="wayland">`.
- Defines core interfaces and versions, including:
  - Connection/core lifecycle: `wl_display`, `wl_registry`, `wl_callback`.
  - Rendering primitives: `wl_compositor`, `wl_surface` (v6), `wl_buffer`, `wl_shm`/`wl_shm_pool`, `wl_region`.
  - Input stack: `wl_seat` (v10), `wl_pointer` (v10), `wl_keyboard` (v10), `wl_touch` (v10).
  - Output stack: `wl_output` (v4).
  - Data transfer: `wl_data_device_manager`, `wl_data_device`, `wl_data_source`, `wl_data_offer`.
  - Subsurface tree/composition: `wl_subcompositor`, `wl_subsurface`.
  - Legacy shell: `wl_shell`, `wl_shell_surface` (explicitly deprecated in description).
  - Compatibility fix global: `wl_fixes` (`destroy_registry` helper).
- Contains protocol-level error enums, version-gated requests/events (`since=...`), and deprecations (`deprecated-since`, e.g., `axis_discrete`).

**Dependencies**
- Consumed by Wayland protocol code generators (e.g., `wayland-scanner`-style pipelines/tooling used by Qt Wayland integration).
- Semantic dependencies on related extensions referenced in descriptions (e.g., `xdg_shell`, `linux-dmabuf`, `wp_viewport`) though not defined here.
- Depends on kernel/input/drm conventions for certain enums/codes (documented in descriptions).

**Integration role**
- Source-of-truth schema for generated protocol bindings and runtime message validation used by Qt Wayland compositor/platform components.

**Risks**
- Manual edits can break wire compatibility or generated bindings.
- Version negotiation hazards: clients/servers binding wrong interface versions can hit protocol errors.
- Deprecated/legacy interfaces (`wl_shell`) may remain available but should not drive new behavior.
- Large `wl_shm.format` enum can drift from authoritative DRM format list if update process is bypassed (comment explicitly warns to use automation).

**Study notes**
- For behavior reasoning, focus on:
  1. `wl_surface` double-buffered state and commit ordering rules.
  2. Input event framing/version transitions (`axis_discrete` -> `axis_value120`, key repeat semantics in v10).
  3. Data-device DnD action negotiation (`set_actions`, `action`, `finish` sequencing).
  4. Role constraints on `wl_surface` to avoid `role`/`defunct_role_object` errors.
- For update audits, compare interface version bumps and `since` annotations against generated code expectations.

