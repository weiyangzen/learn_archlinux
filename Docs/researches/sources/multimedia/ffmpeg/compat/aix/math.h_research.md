# Research: sources/multimedia/ffmpeg/compat/aix/math.h

Source group: `group-023265-2c64df6cc9b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/compat/aix/math.h`

### Purpose
Compatibility shim for AIX that prevents a naming collision from AIX’s system `math.h`, where a symbol named `class` conflicts with C/C++ identifiers named `class` used elsewhere in FFmpeg or included code.

### Important symbols / configuration
- Include guard: `COMPAT_AIX_MATH_H`
- Temporary macro remap:
  - `#define class class_in_math_h_causes_problems`
  - Applied **before** including system math header.
- System header inclusion:
  - `#include_next <math.h>` ensures the next `math.h` in include search order is used (the platform header), not this wrapper again.
- Cleanup:
  - `#undef class` restores normal token behavior after inclusion.

### Dependencies
- Depends on compiler support for `#include_next` (GNU-style preprocessor behavior commonly used in portability layers).
- Depends on platform-specific behavior of AIX `math.h` exposing/using `class` in a way that can clash.

### Integration role
- Lives in FFmpeg’s `compat/aix/` layer, indicating targeted platform workaround.
- Likely pulled in via include-path precedence so FFmpeg code including `<math.h>` on AIX gets this wrapper first.
- Keeps upstream code portable without invasive renaming in core source.

### Risks
- Macro substitution of keyword-like token `class` is broad during the include window; if other headers are transitively included there, unintended token rewriting is possible.
- Reliance on include ordering and `#include_next` semantics can break if toolchain/include paths are unusual.
- AIX header changes could make this workaround obsolete or insufficient.

### Study notes
- This is a classic “header interposition” portability fix: wrap system header, patch problematic token, then undo.
- Key review point for similar files: confirm macro scope is minimal and always cleaned (`#undef` present).
- If debugging odd AIX-only parse errors around C++ keywords or math includes, this file is a first-stop suspect.

