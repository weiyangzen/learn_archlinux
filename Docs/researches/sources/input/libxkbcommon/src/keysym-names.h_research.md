# Research: sources/input/libxkbcommon/src/keysym-names.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/input/libxkbcommon/src/keysym-names.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/input/libxkbcommon/src/keysym-names.h/chunk-9c4929f4bb87-00001-of-00002_research.md` |
| 2 | 262144-325077 | `Docs/researches/chunks/sources/input/libxkbcommon/src/keysym-names.h/chunk-9c4929f4bb87-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9c4929f4bb87-00001-of-00002`

### `sources/input/libxkbcommon/src/keysym-names.h` (chunk `00001-of-00002`)

**Purpose**
- Auto-generated data/header from libxkbcommon for converting between key symbol names (`"Return"`, `"XF86AudioMute"`, etc.) and numeric `xkb_keysym_t` values.
- Optimized for fast lookup with a generated perfect-hash pipeline plus compact string storage.

**Important symbols and configuration**
- `keysym_names`: one large NUL-separated string blob containing all symbol names.
- `keysym_name_G[4731]`: hash helper table used by the generated perfect hash.
- `keysym_name_perfect_hash(const char *key)`: computes a bucket index using two fixed 32-byte coefficient strings (`T1`, `T2`) and `keysym_name_G`.
- `struct name_keysym { xkb_keysym_t keysym; uint16_t offset; }`: compact mapping record where `offset` points into `keysym_names`.
- `name_to_keysym[]`: name→keysym entries (offset points to string, comment shows name).
- `keysym_to_name[]`: keysym→name entries (reverse mapping; includes canonical names and aliases).
- GCC-only diagnostics wrapper suppresses `-Woverlength-strings` due huge literals.

**Dependencies**
- `config.h`
- `<stddef.h>`, `<stdint.h>`
- `"xkbcommon/xkbcommon.h"` for `xkb_keysym_t`
- `"utils.h"` (not used in visible fragment, likely used elsewhere in file/consumers)

**Integration role**
- Acts as generated static lookup data consumed by libxkbcommon keysym parsing/formatting paths.
- Enables near O(1) name lookup using perfect hash instead of linear scans over thousands of keysyms.

**Risks / maintenance concerns**
- Tight coupling between generated constants/tables (`keysym_names`, `keysym_name_G`, hash math, table size `4731`); manual edits are unsafe.
- `uint16_t offset` requires total string blob offsets to stay within range.
- Aliases/synonyms exist (e.g., multiple names mapping to same keysym); caller behavior depends on how collisions/canonicalization are handled in consumer code.
- This is a partial chunk; full behavior validation needs remainder of file and call sites.

**Study notes**
- Treat this as generated artifact; inspect generator script (`update-keysyms-names-handling.py`) for source-of-truth logic.
- To fully understand correctness, read the consuming `.c` lookup functions that call `keysym_name_perfect_hash` and verify exact-match checks after hashing.
- Useful focus areas: duplicate-name handling, preferred canonical name selection in `keysym_to_name`, and failure paths for unknown symbols.

### Chunk 2: `chunk-9c4929f4bb87-00002-of-00002`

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
