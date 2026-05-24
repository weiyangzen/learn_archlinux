## `sources/input/librime/data/minimal/cangjie5.dict.yaml` (chunk `ccceba61237c-00003-of-00004`)

**Purpose**
- This chunk is part of the Cangjie 5 dictionary body: mostly `漢字<TAB>cangjie_code` mappings for single-character input.

**Important symbols / structure observed**
- Two-column lexical rows, e.g. `字<TAB>mn...`.
- Codes are lowercase alphabetic sequences (often 1–5 chars), consistent with Cangjie shape decomposition.
- Many rare/Extension characters (`𣩀`, `𩼭`, etc.) indicate broad Unicode coverage.
- Repeated characters with multiple codes exist (example pattern seen multiple times), implying alternative decompositions/aliases.
- Chunk starts with `���` (replacement glyph), likely byte-split/encoding boundary artifact from chunk extraction.

**Dependencies**
- Consumed by Rime/Librime dictionary tooling (schema deploy/build pipeline).
- Depends on strict text encoding and delimiter correctness (UTF-8 + tab-separated entries) for successful dictionary compilation.

**Integration role**
- Provides direct char→code lookup entries used by Cangjie input candidate generation.
- This section appears to be mid-body data, not metadata/header (no `name/version/sort` keys visible here).

**Risks / quality concerns**
- Encoding integrity risk at chunk boundary (`���`) can break compile or silently drop a key.
- Duplicate keys with multiple codes and many-to-one mappings may affect ranking/ambiguity behavior if not expected by deploy logic.
- Rare astral-plane chars require full UTF-8-safe tooling/editor handling.

**Study notes**
- Entry ordering appears roughly grouped by code prefixes (`mn*`, `mo*`, `mp*` … then later `o*`, `p*`, `q*`, `r*`, etc.), useful for auditing by code family.
- For validation, check full-file uniqueness/duplication policy and run dictionary build to catch malformed rows near chunk seams.
