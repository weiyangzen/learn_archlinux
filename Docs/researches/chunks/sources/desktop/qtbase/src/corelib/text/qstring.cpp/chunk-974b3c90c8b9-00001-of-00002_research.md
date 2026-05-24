## `sources/desktop/qtbase/src/corelib/text/qstring.cpp` (chunk `00001/00002`)

### Purpose
Implements a large portion of `QString` internals and related string-view behavior: search/comparison, mutation (`append/insert/remove/replace/resize`), encoding conversion (Latin-1/UTF-8/UTF-16/UTF-32/local 8-bit), case conversion, splitting/sectioning, numeric parsing/formatting, and locale-aware comparison. This chunk also contains extensive API docs embedded with implementations.

### Important symbols/configuration
- Core helpers/types: `StringComparisonMode`, `UnrollTailLoop`, `append_helper`, `insert_helper`, `replace_helper`, `removeStringImpl`, `splitString`.
- Search/compare internals: `qLastIndexOf`, `ucstrncmp`, `ucstricmp`, `ucstricmp8`, `QtPrivate::compareStrings`, `QtPrivate::equalStrings`, `QAnyStringView::{equal,compare}`.
- Encoding/conversion: `qt_from_latin1`, `qt_to_latin1_internal`, `QtPrivate::convertToUtf8/Latin1/Local8Bit/Ucs4`, `QString::{fromUtf8,fromLatin1,fromLocal8Bit,fromUtf16,fromUcs4}`.
- SIMD/perf controls: `UseSse4_1`, `UseAvx2`, `ATTRIBUTE_NO_SANITIZE`, `simdTestMask`, `qustrlen_sse2`.
- Behavior/config gates: `QT_CONFIG(regularexpression)`, `QT_CONFIG(icu)`, `QT_BOOTSTRAPPED`, `QT_NO_CAST_{FROM,TO}_ASCII`, `QT_RESTRICTED_CAST_FROM_ASCII`, plus env var `QT_USE_UNICODE_DIGIT_VALUES_IN_STRING_ARG` (pre-Qt7 path).

### Dependencies
- Internal Qt text/Unicode stack: `qchar.cpp`, `QStringIterator`, `QStringAlgorithms`, Unicode tables/case folding, `QUtf8`, `QStringEncoder/Decoder`.
- Platform-specific paths: SSE2/AVX2 intrinsics, ARM NEON, MIPS DSP asm stubs, Windows/macOS/Unix locale compare backends.
- Public-facing integration types: `QString`, `QStringView`, `QLatin1StringView`, `QAnyStringView`, `QRegularExpression`, `QCollator`, `QLocaleData`.

### Integration role
This file is a central execution path for nearly all QtCore string operations. Higher-level APIs in `QString` and string views route through these internals for correctness, ABI behavior (null vs empty, implicit sharing), and performance (SIMD + specialized overloads for UTF-16/Latin-1/UTF-8).

### Risks / sharp edges
- Marked `Qt-Security score: critical` (`data-parser`): parser/conversion paths are security-sensitive.
- SIMD and pointer arithmetic are complex; intentional overlap reads and sanitizer suppressions raise maintenance/audit cost.
- Copy-on-write/detach semantics can invalidate iterators/references and influence mutation behavior/perf.
- `toLatin1()` on non-Latin1 data is documented as undefined/replace-with-`?` behavior.
- Locale-aware compare has platform-dependent fallbacks (`ICU` vs OS APIs), so ordering differences are expected.
- Regex section/replace paths are much more expensive and have nuanced backreference handling.

### Study notes
- Read this chunk as “fast-path engine + API contract enforcement” for Qt strings.
- Track invariants: null-termination, `d.size`, `isMutable()/needsDetach()`, capacity vs free-space-at-begin/end.
- For future review, correlate with chunk `00002/00002` for remaining APIs and tail implementations.
