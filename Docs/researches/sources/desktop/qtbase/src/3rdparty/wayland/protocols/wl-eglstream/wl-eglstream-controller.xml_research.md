# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/wl-eglstream/wl-eglstream-controller.xml

Source group: `group-014069-21c6b176f257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wl-eglstream/REUSE.toml`

- **Purpose**
  - Declares SPDX licensing metadata for this third-party protocol directory using REUSE format.
- **Important symbols / configuration**
  - `version = 1`: REUSE metadata schema version.
  - `[[annotations]]` with:
    - `path = "wl-eglstream-controller.xml"`: metadata applies to that XML file.
    - `precedence = "closest"`: this annotation should win at nearest scope.
    - `SPDX-FileCopyrightText`: NVIDIA 2017 copyright.
    - `SPDX-License-Identifier = "MIT"`.
- **Dependencies**
  - Depends on tooling/processes that consume `REUSE.toml` for license compliance checks.
- **Integration role**
  - Bridges third-party protocol import with Qt’s compliance pipeline by assigning explicit license/copyright.
- **Risks**
  - If file path changes and annotation is not updated, compliance tooling may report missing/incorrect license metadata.
- **Study notes**
  - This is legal/compliance metadata only; no runtime behavior impact.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wl-eglstream/qt_attribution.json`

- **Purpose**
  - Provides Qt attribution metadata for the bundled third-party Wayland EGLStream controller protocol.
- **Important symbols / configuration**
  - `Id`: `wayland-eglstream-controller` (unique attribution key).
  - `QDocModule`: `qtwaylandcompositor` (where attribution is surfaced).
  - `QtUsage`: explicitly says it is used in Qt Wayland Compositor.
  - `Files`: `wl-eglstream-controller.xml` (covered artifact).
  - Provenance fields: `Homepage`, `Version` (`1.1.1`), `DownloadLocation`.
  - License fields: `LicenseId`/`License` = MIT, `LicenseFile` points to `../MIT_LICENSE.txt`.
- **Dependencies**
  - Qt documentation/attribution generation tooling that reads `qt_attribution.json`.
  - Relies on existence of referenced license file and protocol XML.
- **Integration role**
  - Records source, version, and legal attribution for shipping this protocol with Qt.
- **Risks**
  - Version/provenance drift if XML is updated without updating `Version`/`DownloadLocation`.
  - Broken attribution if relative `LicenseFile` path changes.
- **Study notes**
  - Complementary to `REUSE.toml`: one is SPDX-oriented compliance metadata, the other is Qt-facing attribution metadata.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wl-eglstream/wl-eglstream-controller.xml`

- **Purpose**
  - Defines a custom Wayland protocol `wl_eglstream_controller` for EGLStream-related surface/buffer attachment behavior.
- **Important symbols / configuration**
  - `<protocol name="wl_eglstream_controller">`.
  - Interface: `<interface name="wl_eglstream_controller" version="1">`.
  - Request: `attach_eglstream_consumer`.
    - `wl_surface` arg: object of interface `wl_surface`.
    - `wl_resource` arg: object of interface `wl_buffer`.
  - Embedded MIT license text in `<copyright>`.
- **Dependencies**
  - Wayland core interfaces `wl_surface` and `wl_buffer`.
  - Generated protocol bindings/codegen path in Qt/Wayland stack (implied by standard Wayland XML protocol usage).
  - EGLStream-capable ecosystem (NVIDIA EGLStream context implied by naming/description).
- **Integration role**
  - Supplies protocol contract allowing clients to request compositor-side EGLStream creation and consumer attachment for a surface.
  - Used by Qt Wayland Compositor via third-party protocol inclusion.
- **Risks**
  - Protocol is narrowly scoped (`version="1"`, single request), so extensibility/version negotiation is limited here.
  - Tight coupling to EGLStream semantics may reduce portability across non-EGLStream Wayland paths.
  - Argument naming (`wl_resource` for `wl_buffer`) may require careful interpretation to avoid integration mistakes.
- **Study notes**
  - Good file to trace into generated Wayland protocol stubs and compositor-side request handler implementation to understand actual runtime behavior and validation paths.

