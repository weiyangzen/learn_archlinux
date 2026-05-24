# Research: sources/base-system/shadow/lib/string/strspn/stprcspn.h

Source group: `group-004459-3a6a2092d88b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/string/strspn/stprcspn.c`
- Purpose: Minimal translation unit that just includes [`stprcspn.h`] logic via `config.h`; no standalone implementation body.
- Important symbols/configuration: No symbols defined here; build-time behavior is inherited from included headers.
- Dependencies: `config.h`, `string/strspn/stprcspn.h`.
- Integration role: Keeps a consistent per-API `.c + .h` layout in the string helper subtree.
- Risks: Easy to misread as missing implementation, but this file is intentionally thin.
- Study notes: Real behavior is in the macro in the header.

### `sources/base-system/shadow/lib/string/strspn/stprcspn.h`
- Purpose: Defines `stprcspn(s, reject)`, a pointer-returning helper built on rear `cspn` logic.
- Important symbols/configuration: Macro `stprcspn`; uses GNU statement expression and `__auto_type`.
- Dependencies: `string.h`, `string/strspn/strrcspn.h`, `config.h`.
- Integration role: Converts rear-offset (`strrcspn`) into a pointer (`s + offset`) for suffix-oriented parsing.
- Risks: GNU C extension dependency (portability), requires NUL-terminated `s`; performance inherits `strrcspn` characteristics.
- Study notes: Result points to start of trailing region not containing `reject` chars (or `s` if none qualifies).

### `sources/base-system/shadow/lib/string/strspn/stprspn.c`
- Purpose: Thin translation unit that includes the corresponding header only.
- Important symbols/configuration: No symbol body here.
- Dependencies: `config.h`, `string/strspn/stprspn.h`.
- Integration role: Follows same structural pattern as sibling helpers.
- Risks: None beyond possible confusion about where logic lives.
- Study notes: Inspect header for implementation semantics.

### `sources/base-system/shadow/lib/string/strspn/stprspn.h`
- Purpose: Defines `stprspn(s, accept)`, pointer form of rear `spn` behavior.
- Important symbols/configuration: Macro `stprspn`; internally calls `strrspn_`.
- Dependencies: `string.h`, `string/strspn/strrspn.h`, `config.h`.
- Integration role: Produces direct pointer into `s` for trailing accepted-character runs.
- Risks: GNU macro extensions; relies on internal-looking function name `strrspn_` (API readability/consistency concern); NUL-termination required.
- Study notes: Returns `s + strrspn_(...)`; conceptually “start of trailing suffix fully in `accept`”.

### `sources/base-system/shadow/lib/string/strspn/stpspn.c`
- Purpose: Header-only bridge translation unit.
- Important symbols/configuration: No function bodies.
- Dependencies: `config.h`, `string/strspn/stpspn.h`.
- Integration role: Part of uniform library file organization.
- Risks: None material.
- Study notes: Behavior entirely macro-defined in header.

### `sources/base-system/shadow/lib/string/strspn/stpspn.h`
- Purpose: Defines `stpspn(s, accept)`, pointer variant of `strspn`.
- Important symbols/configuration: Macro `stpspn`; returns `s + strspn(s, accept)`.
- Dependencies: `string.h`, `attr.h`, `config.h`.
- Integration role: Convenience primitive for forward scanning, complementary to rear-scanning helpers.
- Risks: GNU extensions (`({ ... })`, `__auto_type`); depends on valid C string input.
- Study notes: Similar to `strchrnul` style API ergonomics but for “first non-accepted char”.

### `sources/base-system/shadow/lib/string/strspn/strrcspn.c`
- Purpose: Emits/anchors inline API via `extern inline size_t strrcspn(...)`.
- Important symbols/configuration: `strrcspn` declaration with `extern inline`.
- Dependencies: `string/strspn/strrcspn.h`, `<stddef.h>`, `config.h`.
- Integration role: Supports inline-in-header implementation while still satisfying linkage/build patterns.
- Risks: `extern inline` semantics vary across compilers/standards modes if build flags are inconsistent.
- Study notes: Actual algorithm is in header; this file is linkage scaffolding.

### `sources/base-system/shadow/lib/string/strspn/strrcspn.h`
- Purpose: Implements rear complement span length: index after last `reject` char when scanning from end.
- Important symbols/configuration: `inline size_t strrcspn(const char *s, const char *reject)` with `ATTR_STRING` annotations.
- Dependencies: `<stddef.h>`, `<string.h>`, `attr.h`, `string/strchr/strnul.h`, `config.h`.
- Integration role: Core primitive used by `stprcspn` and likely other suffix-processing code.
- Risks: O(n*m) worst-case (`strchr` inside reverse scan), undefined behavior on non-NUL-terminated input.
- Study notes: Logic: `p = strnul(s)` then walk backward; on first rejected char, return `p+1-s`; else `0`.

### `sources/base-system/shadow/lib/string/strspn/strrspn.c`
- Purpose: Linkage unit for inline rear span helper.
- Important symbols/configuration: `extern inline size_t strrspn_(...)`.
- Dependencies: `string/strspn/strrspn.h`, `<stddef.h>`, `config.h`.
- Integration role: Same inline/linkage pattern as `strrcspn.c`.
- Risks: Same `extern inline` portability/toolchain-mode caveat.
- Study notes: Implementation details are in header.

### `sources/base-system/shadow/lib/string/strspn/strrspn.h`
- Purpose: Implements rear span length over `accept` set (`strrspn_`).
- Important symbols/configuration: `inline size_t strrspn_(const char *s, const char *accept)` with `ATTR_STRING`.
- Dependencies: `<stddef.h>`, `<string.h>`, `attr.h`, `string/strchr/strnul.h`, `config.h`.
- Integration role: Fundamental for `stprspn`; provides trailing accepted-run boundary offset.
- Risks: O(n*m) scan pattern; relies on proper C strings; underscore-suffixed public name may signal internal API and can confuse callers.
- Study notes: Walks backward from NUL; first char not in `accept` ends the run and returns boundary index (`p+1-s`), else `0`.

