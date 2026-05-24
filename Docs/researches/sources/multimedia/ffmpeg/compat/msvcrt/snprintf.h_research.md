# Research: sources/multimedia/ffmpeg/compat/msvcrt/snprintf.h

Source group: `group-023273-47ebefc4d609`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/compat/msvcrt/snprintf.c`

**Purpose**
- Provides C99-like `snprintf`/`vsnprintf` behavior for MSVCRT environments where legacy `_vsnprintf` semantics are non-compliant (notably truncation handling and null-termination behavior).

**Important symbols / configuration**
- `avpriv_snprintf(...)`: variadic wrapper that forwards to `avpriv_vsnprintf`.
- `avpriv_vsnprintf(...)`: core compatibility implementation.
- `#if defined(__MINGW32__) #define EOVERFLOW EFBIG`: normalizes missing/variant overflow errno on MinGW.
- Uses `AVERROR(EOVERFLOW)` (from FFmpeg error framework) when `n > INT_MAX`.

**Key behavior details**
- `n == 0`: returns required output length via `_vscprintf(fmt, ap)` (size-query behavior).
- `n > INT_MAX`: hard-fails with FFmpeg-style negative error code.
- For `n > 0`: zeroes entire buffer (`memset(s, 0, n)`) and calls `_vsnprintf(s, n - 1, ...)` to force room for terminator due to MSVCRT quirks.
- If `_vsnprintf` returns `-1` (legacy truncation/error signal), recomputes full required length with `_vscprintf`.

**Dependencies**
- C runtime: `_vsnprintf`, `_vscprintf`.
- FFmpeg internals: `compat/va_copy.h`, `libavutil/error.h`.
- Standard headers: `stdio.h`, `stdarg.h`, `limits.h`, `string.h`.

**Integration role**
- Compatibility shim used to make formatting calls behave predictably across Windows/MSVCRT toolchains, aligning with expected C99-style return semantics in FFmpeg code.

**Risks / edge cases**
- Assumes `_vscprintf` availability/behavior on target CRT.
- `memset` of full buffer may be a minor perf cost for large `n`.
- Return contract mixes libc-style lengths with FFmpeg negative error on oversized `size_t`; callers must handle both.
- Format-string misuse remains unchecked (as usual for printf-family APIs).

**Study notes**
- This is a targeted workaround for historical MS CRT nonconformance.
- Good example of “normalize platform oddities at compatibility boundary” so higher layers can use standard expectations.

---

### FILE: `sources/multimedia/ffmpeg/compat/msvcrt/snprintf.h`

**Purpose**
- Declares compatibility functions and remaps standard `snprintf`/`vsnprintf` names to FFmpeg’s MSVCRT-safe implementations.

**Important symbols / configuration**
- Declarations:
  - `int avpriv_snprintf(char *s, size_t n, const char *fmt, ...);`
  - `int avpriv_vsnprintf(char *s, size_t n, const char *fmt, va_list ap);`
- Macro remapping:
  - `#undef snprintf`, `#undef _snprintf`, `#undef vsnprintf`
  - `#define snprintf avpriv_snprintf`
  - `#define _snprintf avpriv_snprintf`
  - `#define vsnprintf avpriv_vsnprintf`

**Dependencies**
- Standard headers for signatures: `stdarg.h`, `stdio.h`.

**Integration role**
- Acts as a preprocessor-level interception layer so existing code calling `snprintf`/`vsnprintf` automatically gets compatibility-safe implementations when this header is included.

**Risks / edge cases**
- Macro replacement can surprise code expecting native libc symbols (debugging/symbol lookup/readability impact).
- Include-order sensitivity: remapping only affects translation units that include this header before calls.
- Potential conflicts if other compatibility layers also redefine these names.

**Study notes**
- Header demonstrates a classic portability strategy: API shim + macro aliasing to minimize invasive source changes across a large codebase.

