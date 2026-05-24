# Research: sources/input/librime/include/utf8/unchecked.h

Source group: `group-022697-cde2edc376a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/librime/include/utf8/checked.h`

**Purpose**  
Checked UTF-8 API layer: validates input and throws typed exceptions on malformed UTF-8/UTF-16/code points. Provides safe encode/decode, conversion, navigation, and iterator utilities.

**Important symbols / configuration**  
- Exception hierarchy: `utf8::exception`, `invalid_code_point`, `invalid_utf8`, `invalid_utf16`, `not_enough_room`.  
- Core checked ops: `append`, `next`, `prior`, `advance`, `distance`, `peek_next`.  
- Repair/cleanup: `replace_invalid(...)` (default replacement U+FFFD).  
- Converters: `utf16to8`, `utf8to16`, `utf32to8`, `utf8to32`.  
- `utf8::iterator<octet_iterator>`: bidirectional code-point iterator with range checks and range-consistency checks in comparison.
- Conditional include of `cpp17.h` / `cpp11.h` via `UTF_CPP_CPLUSPLUS`.

**Dependencies**  
- Internal primitives from `core.h` (`validate_next`, surrogate helpers, `internal::append`, error enum).  
- STL: `<stdexcept>`, iterator traits/tags.

**Integration role**  
Primary “safe” interface likely intended for higher-level text handling in librime where malformed input must be detectable and recoverable.

**Risks / caveats**  
- Exception-based control flow; callers must be exception-safe.  
- Several functions use `start < end` / `first < last`; effectively assumes random-access iterators despite template form.  
- `prior`/`advance` misuse with wrong range bounds can throw or misbehave.

**Study notes**  
- `next()` is the key boundary: all validation funnels through `internal::validate_next`.  
- `replace_invalid` behavior is sequence-aware (collapses invalid continuation bytes to one replacement marker).

---

### `sources/input/librime/include/utf8/core.h`

**Purpose**  
Low-level UTF-8 implementation core and lightweight public helpers (`find_invalid`, `is_valid`, BOM detection). Defines portability macros and integer typedefs.

**Important symbols / configuration**  
- Compatibility macros: `UTF_CPP_CPLUSPLUS`, `UTF_CPP_OVERRIDE`, `UTF_CPP_NOEXCEPT`.  
- Integer typedefs in `utf8` namespace: `uint8_t`, `uint16_t`, `uint32_t` (custom, not `<cstdint>`).  
- Unicode constants: surrogate ranges, offsets, `CODE_POINT_MAX`.  
- Internal validators/decoders: `sequence_length`, `increase_safely`, `get_sequence_[1..4]`, `validate_next`.  
- Encoding backend: `internal::append(...)` overload family.  
- Public helpers: `bom`, `find_invalid`, `is_valid`, `starts_with_bom`.

**Dependencies**  
- `<iterator>` and iterator traits; no heavy runtime deps.

**Integration role**  
Shared foundation for both checked (`checked.h`) and unchecked (`unchecked.h`) APIs. Centralizes decoding correctness checks and UTF-8 encoding mechanics.

**Risks / caveats**  
- Macro `UTF8_CPP_INCREASE_AND_RETURN_ON_ERROR` is local but macro-based logic can complicate debugging.  
- Custom integer typedefs may conflict conceptually with platform/tooling expectations.  
- Iterator category assumptions leak into some algorithms (`<` comparisons in higher layers).

**Study notes**  
- `validate_next` is the canonical state machine: lead-byte classification -> decode -> overlong/code-point checks -> iterator rollback on failure.  
- Internal `append` overload resolution is designed to support raw pointers, back inserters, and generic output iterators.

---

### `sources/input/librime/include/utf8/cpp17.h`

**Purpose**  
C++17 convenience wrappers around checked API using `std::string_view`, `std::u16string_view`, and `std::u32string_view`.

**Important symbols / configuration**  
- High-level overloads:  
  `append(char32_t, std::string&)`, `utf16to8(u16string_view)`, `utf8to16(string_view)`, `utf32to8(u32string_view)`, `utf8to32(string_view)`.  
- Validation helpers returning ergonomic types:  
  `find_invalid(string_view)` returns index or `npos`; `is_valid(string_view)`.  
- Sanitization/BOM helpers: `replace_invalid(string_view, ...)`, `starts_with_bom(string_view)`.

**Dependencies**  
- Includes `checked.h` and `<string>` (string view types expected from C++17 stdlib).

**Integration role**  
Bridges iterator-based core APIs to modern string-view-based call sites, reducing boilerplate in C++17+ consumers.

**Risks / caveats**  
- Still throws checked exceptions underneath for invalid transformations.  
- Allocates result strings internally; not zero-copy conversions.

**Study notes**  
- Thin wrappers only; behavior semantics come from `checked.h`/`core.h`.

---

### `sources/input/librime/include/utf8/unchecked.h`

**Purpose**  
Performance-oriented UTF-8 API variant that skips validation in traversal/conversion hot paths (except `replace_invalid` path, which still uses validator to repair input).

**Important symbols / configuration**  
- Namespace `utf8::unchecked`.  
- Unchecked ops: `append`, `next`, `prior`, `advance`, `distance`, `peek_next`.  
- Converters: `utf16to8`, `utf8to16`, `utf32to8`, `utf8to32`.  
- `iterator<octet_iterator>` without range ownership/checking.

**Dependencies**  
- `core.h` internal helpers (`sequence_length`, `mask*`, surrogate constants, validator in `replace_invalid`).

**Integration role**  
Alternative API for trusted input or throughput-sensitive paths where caller guarantees correctness.

**Risks / caveats**  
- Invalid UTF-8 can yield wrong decoding, out-of-bounds iterator movement, or undefined behavior patterns.  
- `utf16to8` logic silently returns early on trailing unmatched unit pattern (`if (start == end) return result;`) instead of erroring, which can truncate conversion.  
- Iterator increment uses `sequence_length` directly; malformed lead byte (`0` length) risks non-progress behavior.

**Study notes**  
- Safe usage requires strict pre-validation (`utf8::is_valid`) before unchecked traversal.  
- Good split model: validate once, process many times in unchecked mode for speed.

