## `sources/input/libxkbcommon/src/keysym-names.h` (chunk `9c4929f4bb87-00002-of-00002`)

### Purpose
This chunk is the tail of a large generated keysym-name mapping header. It stores:
- A dense `{ keysym_value, name_offset }` table for many Unicode/script, legacy vendor, and XF86 multimedia keysyms.
- A deprecation/alias map that tells libxkbcommon which names are canonical, deprecated aliases, or fully deprecated with no replacement.

### Important Symbols and Configuration
- `#define UNICODE_KEYSYM 0xfffe`
- `#define DEPRECATED_KEYSYM 0xffff`
  - Sentinel values used in deprecated mapping offsets.
- `struct deprecated_keysym { xkb_keysym_t keysym; uint16_t offset; uint8_t explicit_index; uint8_t explicit_count; };`
  - `offset` points to canonical name text or sentinel.
  - `explicit_*` indexes into an explicit alias list.
- `static const struct deprecated_keysym deprecated_keysyms[]`
  - Canonicalization examples: `quoteright -> apostrophe`, `Eth -> ETH`, `KP_Page_Up -> KP_Prior`, many Hebrew/Armenian/Ukrainian/Serbian legacy spellings.
  - Hard deprecations map to `DEPRECATED_KEYSYM`.
  - Some entries mark unicode-form names as deprecated (`notapproxeq`, `approxeq` with `UNICODE_KEYSYM`).
- `static const uint32_t explicit_deprecated_aliases[] = { 24103 };`
  - Extra alias index storage for entries needing explicit alias lists.
- `static_assert(ARRAY_SIZE(explicit_deprecated_aliases) < UINT8_MAX, ...)`
  - Guards `explicit_index`/`explicit_count` being `uint8_t`.

### Dependencies
- Types/macros from surrounding libxkbcommon headers: `xkb_keysym_t`, `uint16_t`, `uint8_t`, `uint32_t`, `ARRAY_SIZE`, `UINT8_MAX`, `static_assert`.
- Implicit dependency on a shared names blob/string table addressed by the integer offsets.

### Integration Role
- Feeds keysym lookup and normalization paths:
  - keysym-to-name printing (canonical name choice),
  - name-to-keysym parsing (accepting legacy aliases),
  - deprecated-name diagnostics/compat behavior.
- Includes modern extended domains (large `0x1008...` XF86 ranges) and legacy vendor namespaces (HP, Sun, OSF), so it is a compatibility backbone.

### Risks
- Offset integrity risk: if name blob ordering changes without regenerating offsets, lookups silently break.
- Sentinel misuse risk: `UNICODE_KEYSYM`/`DEPRECATED_KEYSYM` must be handled consistently in all consumers.
- Alias ambiguity risk: multiple historical names per keysym require deterministic canonicalization.
- Manual edits are high-risk; this appears generated/data-driven and should be regenerated, not hand-patched.

### Study Notes
- Treat this as data, not business logic; behavior is in consumers that read these tables.
- For full understanding, inspect:
  - where the string table is defined,
  - lookup/search functions using `deprecated_keysyms`,
  - generator scripts that emit this header.
- The chunk ends with safeguards and final alias metadata, suggesting this is near file end and a critical consistency point.
