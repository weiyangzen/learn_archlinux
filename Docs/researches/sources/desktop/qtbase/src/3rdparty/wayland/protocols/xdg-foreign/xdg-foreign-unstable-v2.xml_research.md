# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-foreign/xdg-foreign-unstable-v2.xml

Source group: `group-014075-f04473ac3d0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-foreign/REUSE.toml`

- **Purpose**: REUSE compliance metadata for the vendored `xdg-foreign` protocol file.
- **Important symbols/configuration**:
  - `version = 1` (REUSE spec format version).
  - `[[annotations]]` targets `xdg-foreign-unstable-v2.xml`.
  - `precedence = "closest"` indicates this annotation should win for that path scope.
  - SPDX tags set copyright and license (`MIT`).
- **Dependencies**: Depends on REUSE/SPDX tooling conventions; no runtime dependency.
- **Integration role**: Legal/licensing attribution guardrail for third-party source inclusion in Qt’s tree.
- **Risks**:
  - If the XML file changes or more files are added without matching annotations, license scanning can become inconsistent.
- **Study notes**:
  - This file is compliance-only; behavior is defined elsewhere (the XML protocol spec).

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-foreign/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for the XDG Foreign protocol.
- **Important symbols/configuration**:
  - `Id`: `xdg-foreign-unstable-v2`.
  - `QDocModule`: `qtwaylandcompositor`.
  - `QtUsage`: used in Qt Wayland platform plugin.
  - `Files`: `xdg-foreign-unstable-v2.xml`.
  - Upstream provenance: `DownloadLocation` points to wayland-protocols `1.25` raw XML.
  - Licensing fields: `LicenseId: MIT`, `LicenseFile: ../MIT_LICENSE.txt`.
- **Dependencies**: Qt’s attribution/documentation and compliance pipeline that consumes `qt_attribution.json`.
- **Integration role**: Connects vendored protocol file to Qt docs/legal metadata and upstream source tracking.
- **Risks**:
  - Metadata drift if local XML diverges from the declared upstream/version.
  - Incorrect `QtUsage`/module mapping could mislead packaging or compliance docs.
- **Study notes**:
  - Useful anchor for tracing exactly which upstream protocol snapshot is intended.

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-foreign/xdg-foreign-unstable-v2.xml`

- **Purpose**: Wayland protocol definition enabling one client to reference another client’s toplevel surface via exported/imported handles.
- **Important symbols/configuration**:
  - Protocol: `xdg_foreign_unstable_v2` (explicitly unstable/experimental).
  - Interfaces:
    - `zxdg_exporter_v2`: exports `wl_surface` to `zxdg_exported_v2`; request `export_toplevel`.
    - `zxdg_importer_v2`: imports by string handle via `import_toplevel`.
    - `zxdg_exported_v2`: emits `handle` event; `destroy` revokes export.
    - `zxdg_imported_v2`: can `set_parent_of` child surface; emits `destroyed`.
  - Errors:
    - `invalid_surface` on exporter/imported operations when surface is not xdg_toplevel-equivalent.
  - Lifecycle semantics:
    - Handles are shareable strings, may be imported multiple times.
    - Destroying exported/imported objects invalidates established relationships.
- **Dependencies**:
  - Wayland core object model (`wl_surface`, global interfaces, request/event semantics).
  - XDG toplevel semantics (`xdg_toplevel.set_parent` equivalence referenced).
- **Integration role**:
  - Serves as protocol contract used by generated bindings/compositor-client integration in Qt Wayland paths.
  - Supports cross-process window parenting/stacking scenarios (e.g., sandboxed app + external dialog process).
- **Risks**:
  - Unstable protocol: backward-incompatible changes are possible by design.
  - Handle sharing channel is out-of-band; misuse can cause invalid imports and `destroyed` events.
  - Parent/stacking relationships can break when exporter/imported objects are destroyed.
- **Study notes**:
  - Key flow to remember: `export_toplevel` -> receive `handle` -> share handle -> `import_toplevel` -> optional `set_parent_of`.
  - Error and teardown behavior (`invalid_surface`, `destroyed`) are central for robust client handling.

