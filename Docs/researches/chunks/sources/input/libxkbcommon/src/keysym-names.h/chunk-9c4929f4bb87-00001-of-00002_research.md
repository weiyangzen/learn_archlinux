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
