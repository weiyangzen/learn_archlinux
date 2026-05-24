# Research: sources/base-system/iwd/shared/jsmn.h

Source group: `group-003457-733cb09f69c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/shared/jsmn.h`

**Purpose**
- Header-only/single-file JSON tokenizer (jsmn) embedded in-tree.
- Parses JSON text into a flat token array (`jsmntok_t`) with offsets into original input, not copied strings.
- Supports lightweight/low-allocation parsing suitable for system components.

**Important symbols and configuration**
- `jsmntype_t`: token kinds (`JSMN_OBJECT`, `JSMN_ARRAY`, `JSMN_STRING`, `JSMN_PRIMITIVE`).
- Error codes (`enum jsmnerr`):  
  - `JSMN_ERROR_NOMEM` (token buffer too small)  
  - `JSMN_ERROR_INVAL` (invalid JSON)  
  - `JSMN_ERROR_PART` (incomplete JSON)
- Core structs:
  - `jsmntok_t`: token type, `start`/`end` offsets, child count `size`, optional `parent`.
  - `jsmn_parser`: mutable parse state (`pos`, `toknext`, `toksuper`).
- Public API:
  - `jsmn_init(jsmn_parser*)`
  - `jsmn_parse(...)`
- Compile-time flags:
  - `JSMN_STATIC` / default `extern` via `JSMN_API`.
  - `JSMN_HEADER`: declaration-only mode (omit implementation).
  - `JSMN_STRICT`: tighter JSON grammar checks.
  - `JSMN_PARENT_LINKS`: store parent index in each token for easier upward traversal.

**Dependencies**
- Only standard `<stddef.h>`.
- No external runtime/library dependency; pure C implementation.

**Integration role**
- Acts as a foundational utility for JSON handling in the `iwd/shared` area.
- Likely used where minimal footprint and deterministic token-buffer parsing are preferred over full DOM-style parsers.
- Designed for caller-managed memory: caller allocates token array and handles re-parse on `NOMEM`.

**Risks / caveats**
- Non-owning tokens: consumers must keep input buffer alive and slice by offsets correctly.
- Buffer sizing risk: underestimated `num_tokens` yields `JSMN_ERROR_NOMEM`; callers typically need retry logic.
- Strictness variability: behavior differs with/without `JSMN_STRICT` (acceptance surface changes).
- Limited semantic validation: tokenizer focuses on structure; downstream code must validate expected schema/types.
- Character handling is minimal; escape sequences are checked, but no higher-level Unicode normalization/decoding.
- State is mutable per parser instance; safe only with proper per-thread/per-call parser ownership.

**Study notes**
- `jsmn_parse` can be used in sizing mode with `tokens == NULL` to get token count, then rerun with allocated array.
- `size` field meaning differs by token type context (number of child items/elements), so traversal logic must be explicit.
- `JSMN_PARENT_LINKS` simplifies tree navigation and close-brace matching path, at cost of per-token memory.

