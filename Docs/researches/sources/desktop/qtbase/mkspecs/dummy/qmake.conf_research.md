# Research: sources/desktop/qtbase/mkspecs/dummy/qmake.conf

Source group: `group-013789-cbe8f82c1ab3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/dummy/qmake.conf`

### Purpose
Provides a **minimal placeholder qmake spec** used when `qt_configure.prf` runs.  
It sets just enough variables so qmake’s spec-related logic can execute without a real platform/compiler toolchain spec.

### Important symbols / configuration
- `MAKEFILE_GENERATOR = DUMMY`  
  Satisfies qmake logic expecting a generator value (not intended for real Makefile generation).
- `QMAKE_PLATFORM = dummy_platform`  
  Placeholder platform identifier.
- `QMAKE_COMPILER = dummy_compiler`  
  Placeholder compiler identifier.

### Dependencies
- Directly tied to `qt_configure.prf` workflow (as noted in file comment).
- Explicitly supports `spec_post.prf` expectations (“Make spec_post.prf happy.”).

### Integration role
Acts as a **bootstrap/fallback mkspec** within QtBase’s configure pipeline, letting configuration-time `.prf` processing proceed in contexts where full host/target specs are not yet selected or needed.

### Risks
- If accidentally used beyond configure-time, build behavior would be invalid/nonfunctional due to dummy values.
- Downstream logic that assumes real platform/compiler metadata could mis-detect capabilities if this spec leaks into later stages.

### Study notes
- This file is intentionally tiny and declarative; its significance is lifecycle timing (configure phase), not build feature coverage.
- Useful to map alongside `qt_configure.prf` and `spec_post.prf` to understand when/why dummy spec variables are sufficient.

