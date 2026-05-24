# Research: sources/desktop/qtbase/mkspecs/common/uikit/GLES2/gl2.h

Source group: `group-013744-9cdccb801956`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/common/uikit/GLES2/gl2.h`

### Purpose
Thin platform-specific shim header for Qt’s iOS/UIKit mkspec path that exposes OpenGL ES 2.0 APIs by forwarding to Apple system headers.

### Important symbols / configuration
- No symbols are declared here directly.
- Effective API surface comes from:
  - `<OpenGLES/ES2/gl.h>`
  - `<OpenGLES/ES2/glext.h>`
- Placement under `mkspecs/common/uikit/GLES2/` indicates build-spec-level header indirection, not runtime logic.

### Dependencies
- Apple OpenGLES framework headers (`OpenGLES/ES2/*`).
- Toolchain/platform must provide iOS SDK with ES2 headers.

### Integration role
- Acts as a stable include target inside Qt build/spec machinery so platform-dependent include paths stay centralized.
- Likely used by Qt modules/components that need GLES2 on UIKit targets without hardcoding Apple include paths everywhere.

### Risks
- OpenGL ES on Apple platforms is legacy/deprecated; long-term compatibility and warning noise risk.
- Build breaks if SDK/header layout changes or if target SDK no longer ships these headers.
- No guards/adaptation logic here, so compatibility handling must exist upstream in build config.

### Study notes
- To understand usage flow, trace includes/references to this path in `qtbase` mkspecs and platform plugins.
- Verify how Qt selects GLES2 vs Metal/ANGLE on current Apple targets; this file is likely part of legacy rendering paths.

