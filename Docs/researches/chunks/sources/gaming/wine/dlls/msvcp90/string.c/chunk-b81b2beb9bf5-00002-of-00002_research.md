## `sources/gaming/wine/dlls/msvcp90/string.c` (chunk `b81b2beb9bf5-00002-of-00002`)

**Purpose**
- Implements wide-string reverse-iterator endpoints for MSVCP: `MSVCP_basic_string_wchar_rbegin` and `MSVCP_basic_string_wchar_rend`.
- Bridges C-level Wine code to MSVC-style `std::basic_string<wchar_t>` ABI via `__thiscall` wrappers and exported mangled-symbol coverage (shown in comments).

**Important symbols / configuration**
- `DEFINE_THISCALL_WRAPPER(...)`: calling-convention shim for MSVC-compatible member-function exports.
- `MSVCP_basic_string_wchar_rbegin(basic_string_wchar *this, String_reverse_iterator_wchar *ret)`
  - Sets `ret->bstr = this`
  - Sets `ret->pos = basic_string_wchar_const_ptr(this) + this->size` (reverse begin at logical end)
- `MSVCP_basic_string_wchar_rend(...)`
  - Sets `ret->bstr = this`
  - Sets `ret->pos = basic_string_wchar_const_ptr(this)` (reverse end at logical begin)
- Version guards:
  - Inner `#if _MSVCP_VER == 80` sets `ret->cont = NULL`.
  - File chunk ends with `#endif  /* _MSVCP_VER < 80 */`, indicating these definitions are within a version-gated block.

**Dependencies**
- Internal string/iterator layouts: `basic_string_wchar`, `String_reverse_iterator_wchar` (`cont`, `bstr`, `pos` fields).
- Helper: `basic_string_wchar_const_ptr(...)`.
- Diagnostics: `TRACE(...)`.
- Compile-time ABI selection via `_MSVCP_VER`.

**Integration role**
- Provides ABI-accurate reverse-iterator construction points used by Wine’s `msvcp90` emulation layer for C++ runtime compatibility with Windows binaries.
- Mangled-name comment list suggests one implementation services multiple const/non-const and versioned symbol signatures.

**Risks / edge concerns**
- No explicit null checks for `this` or `ret`; assumes caller correctness (ABI-level contract).
- Iterator stores raw pointers into string storage; invalid after string mutation/reallocation.
- Possible config ambiguity: `_MSVCP_VER == 80` branch appears inside a region commented as `< 80`; worth verifying surrounding preprocessor structure in full file.

**Study notes**
- Reverse iterator convention here is pointer-based: `rbegin` starts at end pointer, `rend` at begin pointer.
- The repeated decorated-name comments are useful for mapping runtime exports back to C++ methods during compatibility debugging.
