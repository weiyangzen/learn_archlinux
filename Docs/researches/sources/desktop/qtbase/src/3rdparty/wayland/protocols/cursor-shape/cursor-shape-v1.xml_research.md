# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/cursor-shape/cursor-shape-v1.xml

Source group: `group-014053-77f5e0808418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/cursor-shape/REUSE.toml`

- **Purpose**
  - Declares REUSE/SPDX metadata for licensing and copyright attribution in this protocol folder.

- **Important symbols/configuration**
  - `version = 1`: REUSE metadata format version.
  - `[[annotations]]` with:
    - `path = "cursor-shape-v1.xml"`
    - `precedence = "closest"` (annotation applies at nearest scope to that file)
    - `SPDX-FileCopyrightText`:
      - `Copyright 2018 The Chromium Authors`
      - `Copyright 2023 Simon Ser`
    - `SPDX-License-Identifier = "MIT"`

- **Dependencies**
  - Depends on REUSE/SPDX tooling conventions; no runtime dependency.

- **Integration role**
  - Provides machine-readable licensing for vendored Wayland protocol XML in Qt’s `3rdparty` tree.

- **Risks**
  - If XML file changes path/name without updating `path`, license automation may miss or misattribute.
  - Single-file annotation means additional files here would need explicit coverage.

- **Study notes**
  - Treat as compliance metadata, not protocol behavior.
  - Validate with REUSE tooling during audits/releases.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/cursor-shape/cursor-shape-v1.xml`

- **Purpose**
  - Defines Wayland extension protocol `cursor_shape_v1` for setting cursor by named shape (not client-provided buffer surface).

- **Important symbols/configuration**
  - Protocol/interface:
    - `wp_cursor_shape_manager_v1` (v1): global manager.
      - `get_pointer(new_id wp_cursor_shape_device_v1, wl_pointer)`
      - `get_tablet_tool_v2(new_id wp_cursor_shape_device_v1, zwp_tablet_tool_v2)`
      - `destroy`
    - `wp_cursor_shape_device_v1` (v1): per-input-device cursor-shape control.
      - `enum shape` values `1..34` (CSS cursor-aligned names like `default`, `pointer`, `text`, resize variants, `zoom_in/out`, etc.)
      - `enum error.invalid_shape = 1`
      - `set_shape(serial:uint, shape:uint enum=shape)`
      - `destroy` (does not reset cursor)
  - Behavioral constraints in spec text:
    - Applies only when requesting client owns focused surface.
    - `shape` must be valid enum or protocol error.
    - `serial` must match latest `wl_pointer.enter` or `zwp_tablet_tool_v2.proximity_in`, else request ignored.
    - Explicitly marked as **testing phase** protocol.

- **Dependencies**
  - Wayland core object: `wl_pointer`.
  - Tablet extension object: `zwp_tablet_tool_v2`.
  - Conceptual mapping to CSS cursor taxonomy (referenced spec URL in description).

- **Integration role**
  - Third-party protocol spec likely consumed by Wayland protocol code generation in Qt/Wayland integration.
  - Enables compositor-selected cursor assets via standardized shape IDs; can coexist with `set_cursor` surface-based flow.

- **Risks**
  - Protocol stability risk: testing-phase warning allows future backward-compatible changes with version bumps.
  - Input-serial mismatch causes silent ignore, easy source of “cursor didn’t update” bugs.
  - Compositor/client support mismatch for this extension can require fallback to traditional `set_cursor`.
  - Invalid enum use triggers protocol error (`invalid_shape`), potentially disconnecting misbehaving clients.

- **Study notes**
  - Focus review on serial lifecycle handling and fallback path between `set_shape` and `set_cursor`.
  - Verify shape enum coverage against app UX needs and compositor behavior differences.

