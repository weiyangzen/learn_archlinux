# Research: sources/desktop/qtbase/src/gui/opengl/qopenglextensions_p.h

Source group: `group-014359-2e729ff11fd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/opengl/LICENSE.KHRONOS.txt`

- **Purpose**: Carries the Khronos permissive license text used for bundled OpenGL header material.
- **Important symbols/config**: No code symbols; legal terms grant use/copy/modify/distribute/sublicense/sell with notice retention requirement.
- **Dependencies**: Tied to Khronos-derived files in this directory (`qopengles2ext.h`, `qopenglext.h` via reuse metadata).
- **Integration role**: Compliance artifact ensuring redistributed Qt sources/binaries include required upstream license notice.
- **Risks**: Removing/mismatching this text can create license compliance issues.
- **Study notes**: Treat as authoritative license payload for Khronos-generated headers, not Qt-authored logic.

## FILE: `sources/desktop/qtbase/src/gui/opengl/REUSE.toml`

- **Purpose**: SPDX/REUSE metadata mapping selected files to copyright/license.
- **Important symbols/config**:
  - `version = 1`
  - Annotation `path = ["qopengles2ext.h", "qopenglext.h"]`
  - `SPDX-FileCopyrightText = "Copyright (c) 2013-2018 The Khronos Group Inc."`
  - `SPDX-License-Identifier = "MIT-Khronos-old"`
- **Dependencies**: Depends on REUSE tooling and SPDX-aware compliance workflows.
- **Integration role**: Machine-readable legal attribution for generated Khronos headers in Qt’s tree.
- **Risks**: Drift between this metadata and actual embedded header notices can break automated compliance checks.
- **Study notes**: If Khronos headers are regenerated/upgraded, update this file and verify SPDX identifier remains correct.

## FILE: `sources/desktop/qtbase/src/gui/opengl/qopengl.cpp`

- **Purpose**: Runtime OpenGL capability/config support:
  - Extension enumeration (`QOpenGLExtensionMatcher`)
  - GPU-feature blacklist/feature-rule evaluation from JSON (`QOpenGLConfig`)
  - Minimal GPU identity extraction from active/current context
- **Important symbols/config**:
  - `QOpenGLExtensionMatcher::QOpenGLExtensionMatcher()`: collects extension names via `glGetString(GL_EXTENSIONS)` (legacy) or `glGetStringi` + `GL_NUM_EXTENSIONS` (GL3 path).
  - JSON matching helpers: `VersionTerm`, `OsTypeTerm`, recursive `matches(...)`.
  - `readGpuFeatures(...)` overloads for `QJsonDocument`, raw JSON bytes, and filename.
  - `QOpenGLConfig::Gpu::fromContext()`: creates temporary offscreen context if needed, reads `GL_VENDOR`.
  - Windows-specific OS release mapping (`10` vs `11`) via `QOperatingSystemVersion`.
- **Dependencies**:
  - Qt GUI/GL stack: `QOpenGLContext`, `QOpenGLFunctions`, `QOffscreenSurface`.
  - Qt Core JSON/filesystem/types: `QJson*`, `QFile`, `QDir`, `QVersionNumber`, `QSysInfo`.
  - Compile-time gate: `QT_OPENGL_3`.
- **Integration role**:
  - Feeds higher-level Qt OpenGL code with per-device feature flags (typically for driver workarounds/disable lists).
  - Provides context-safe extension presence checks.
- **Risks**:
  - Matching semantics differ from Chromium rules (`gl_vendor` is substring, not regex) and can surprise maintainers.
  - `fromContext()` only sets `glVendor`; `vendorId/deviceId/driverVersion` require out-of-band data.
  - Silent feature omission if JSON schema deviates (warnings only for some type mismatches).
  - Context-loss/error-state handling around `glGetStringi` is defensive but still platform-sensitive.
- **Study notes**:
  - Start by tracing `QOpenGLConfig::gpuFeatures(...)` overload chain.
  - Understand recursion order in `matches`: base rule + exceptions negate match.
  - Review OS identification (`hostOs`, kernel version, Windows release) when debugging rule application.

## FILE: `sources/desktop/qtbase/src/gui/opengl/qopengl.h`

- **Purpose**: Public cross-platform OpenGL include/compatibility umbrella for Qt, normalizing platform header differences.
- **Important symbols/config**:
  - Windows macro setup/cleanup for `APIENTRY`, `WINGDIAPI`, `QT_APIENTRY`.
  - Controlled vs uncontrolled platform split:
    - Apple: uses system OpenGL headers.
    - Others: uses Khronos headers (`qopengles2ext.h`/`qopenglext.h`) to expose broader extension surface.
  - Build-time feature macros: `QT_OPENGL_3`, `QT_OPENGL_4`, etc. on desktop GL builds.
  - Fallback typedef blocks for missing GL types (`GLchar`, `GLintptr`, `GLsync`, debug proc typedefs, 64-bit types).
  - Qt aliases: `qopengl_GLintptr`, `qopengl_GLsizeiptr`, `QOPENGLF_APIENTRY/QOPENGLF_APIENTRYP`.
- **Dependencies**:
  - Qt build config macros (`QT_CONFIG(opengles2/opengles3/...)`, OS macros).
  - Platform SDK GL headers and bundled Qt Khronos extension headers.
- **Integration role**:
  - Foundation header included by Qt GL function wrappers/classes; determines ABI-visible GL typedef/macro environment.
- **Risks**:
  - Macro ordering/definition collisions on Windows if included with foreign GL headers in different order.
  - Typedef fallbacks can diverge from vendor headers on unusual toolchains.
  - Build-time GLES macros must not be confused with runtime capability checks.
- **Study notes**:
  - Treat this as “header choreography” rather than logic.
  - When debugging compile issues, inspect preprocessor path selected by OS + `QT_CONFIG(...)`.

## FILE: `sources/desktop/qtbase/src/gui/opengl/qopengl_p.h`

- **Purpose**: Private (non-stable) declarations for internal GL extension matching and GPU feature rule evaluation.
- **Important symbols/config**:
  - `QOpenGLExtensionMatcher`: stores `QSet<QByteArray>` extensions, `match()` helper.
  - `QOpenGLConfig::Gpu`:
    - Fields: `vendorId`, `deviceId`, `driverVersion`, `driverDescription`, `glVendor`.
    - Builders: `fromDevice`, `fromGLVendor`, `fromContext`.
    - Equality/hash helpers (`operator==`, `qHash`).
  - `QOpenGLConfig::gpuFeatures(...)` overloads.
- **Dependencies**:
  - Depends on `qopengl.h`, private `qopenglcontext_p.h`, Qt core containers/version types.
  - Implemented by `qopengl.cpp`.
- **Integration role**:
  - Internal contract used by Qt GUI OpenGL internals for capability/workaround decisions.
- **Risks**:
  - Marked private API; binary/source compatibility not guaranteed across Qt versions.
  - `qHash` excludes `driverDescription`/`glVendor`, so hash collisions across semantically different `Gpu` values are possible (equality still correct).
- **Study notes**:
  - Read alongside `qopengl.cpp`; header alone hides matching behavior details and JSON schema assumptions.

## FILE: `sources/desktop/qtbase/src/gui/opengl/qopengles2ext.h`

- **Purpose**: Bundled Khronos-generated OpenGL ES extension header with constants, typedefs, and optional prototypes.
- **Important symbols/config**:
  - Generated registry-based file (`OpenGL-Registry`, generated date marker).
  - Massive `#ifndef GL_<ext>` blocks defining:
    - Extension tokens/enums
    - Function pointer typedefs (`PFN...PROC`)
    - Optional direct prototypes under `GL_GLEXT_PROTOTYPES`
  - Early shared type declarations (`GLint64`, `GLuint64`, `GLsync`) when needed.
- **Dependencies**:
  - Requires base GLES headers and Khronos platform types (`khrplatform.h` family).
  - Included via `qopengl.h` on non-Apple ES builds.
- **Integration role**:
  - Supplies compile-time symbol coverage for many GLES vendor/KHR/EXT extensions used by Qt wrappers and downstream apps.
- **Risks**:
  - Manual edits are fragile; file is generated and should be updated via registry tooling.
  - Prototype availability depends on macro state (`GL_GLEXT_PROTOTYPES`), so mixed include environments can change visible declarations.
- **Study notes**:
  - Don’t read linearly; search by extension macro/function of interest.
  - Validate any extension usage against runtime loading/availability, not header presence.

## FILE: `sources/desktop/qtbase/src/gui/opengl/qopenglextensions_p.h`

- **Purpose**: Private helper class extending `QOpenGLExtraFunctions` with Qt-level extension capability flags and selected wrapper calls.
- **Important symbols/config**:
  - `QOpenGLExtensions::OpenGLExtension` bitmask enum (texture compression, framebuffer ops, map buffer, geometry shaders, ASTC/ETC2, multiview, etc.).
  - API:
    - `openGLExtensions()`, `hasOpenGLExtension(...)`
    - wrappers: `glMapBuffer`, `glGetBufferSubData`, `discardFramebuffer`
    - `flushShared()` synchronization helper.
  - `QOpenGLExtensionsPrivate` function pointers:
    - `MapBuffer`, `GetBufferSubData`, `DiscardFramebuffer`
    - flush behavior flags (`flushVendorChecked`, `flushIsSufficientToSyncContexts`).
- **Dependencies**:
  - `qopenglextrafunctions.h` and Qt private GL function infrastructure (`QOpenGLFunctionsPrivate`/`d_ptr`).
- **Integration role**:
  - Central convenience layer for internal Qt GL code to query coarse extension capabilities and call extension-backed functions safely.
- **Risks**:
  - Private API instability across versions.
  - Requires initialization; wrappers assert on uninitialized private state.
  - Enum flags are abstraction-level features, not raw extension-string names; mapping must remain maintained elsewhere.
- **Study notes**:
  - Pair this header with corresponding `.cpp` implementation to see how enum flags are derived from context/extensions.
  - Useful entry point when debugging missing extension behavior in Qt internals.

