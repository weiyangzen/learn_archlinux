# Research: sources/desktop/gtk/tests/dummy-headers/AppKit/AppKit.h

Source group: `group-010723-18e653b8c797`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/tests/dummy-headers/AppKit/AppKit.h`

### Purpose
A minimal **dummy AppKit header** used by GTK Quartz-backend tests to satisfy Objective-C type references without requiring real macOS AppKit frameworks.

### Important symbols / configuration
- `typedef int NSTrackingRectTag;`
  - Provides the expected AppKit alias used by tracking-rect-related APIs.
- Empty interface declarations:
  - `NSAutoreleasePool`, `NSCursor`, `NSEvent`, `NSImage`, `NSView`, `NSWindow`, `NSString`
- Empty protocol declaration:
  - `NSDraggingInfo`

These are stubs only: type existence is provided, behavior is not.

### Dependencies
- Requires Objective-C compilation support (`@interface`, `@protocol` syntax).
- Intentionally avoids linking against real Apple frameworks; no imports here.

### Integration role
- Lives under `tests/dummy-headers`, so it is part of test/build isolation infrastructure.
- Enables cross-platform or CI builds to compile Quartz-related code paths that reference AppKit symbols, even on non-macOS environments.

### Risks
- API drift risk: if production code starts using additional AppKit types/methods not stubbed here, tests may fail to compile.
- False confidence risk: successful compile with dummy headers does not validate runtime behavior or real AppKit ABI/API compatibility.
- Type mismatch risk: simplified typedefs (e.g., `NSTrackingRectTag` as `int`) may diverge from platform definitions if assumptions become stricter.

### Study notes
- Treat this file as a **compile-time shim**, not a functional mock.
- When adding Quartz/backend code, update dummy headers in lockstep with newly referenced AppKit symbols.
- If debugging CI-only compile errors in Quartz tests, check this header first for missing declarations.

