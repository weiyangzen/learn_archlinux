### CHUNK Notes: [tables15.0.0.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go)

**Purpose**
- Generated Unicode normalization data and trie logic for `norm` (Unicode `15.0.0`), used to drive NFC/NFKC decomposition/classification quickly at runtime.
- This chunk is mostly data tables (`decomps`, `nfcValues`, `nfcIndex`, sparse tables) plus UTF-8 trie lookup functions.

**Important symbols/configuration**
- Build gate: `//go:build !go1.27` selects this table file for older Go toolchains.
- `Version = "15.0.0"`.
- `MaxTransformChunkSize = 35 + maxNonStarters*4` defines worst-case atomic output chunk for `Transform`.
- Core tables in this chunk:
  - `ccc` (canonical combining class mapping helpers).
  - `decomps` byte blob (commented size: 19426 bytes).
  - NFC trie data: `nfcValues`, `nfcIndex`, `nfcSparseOffset`, `nfcSparseValues`.
  - NFKC trie begins similarly: `nfkcTrie` methods and `nfkcValues` start.
- Trie methods:
  - `lookup`, `lookupString`: safe decoding with partial/invalid UTF-8 handling.
  - `lookupUnsafe`, `lookupStringUnsafe`: fast path assuming valid full rune.
  - `lookupValue`: dense-block vs sparse-block dispatch.

**Dependencies**
- Internal package coupling to symbols not defined in this chunk: `maxNonStarters`, `nfcSparse`, `nfkcSparse`, `valueRange`, and downstream normalization logic.
- Imports `sync`; usage likely appears in the unseen remainder of the file/chunk 2 (lazy init/cache patterns common in this package).

**Integration role**
- This file is the data/lookup backbone for normalization forms in vendored `golang.org/x/text/unicode/norm`.
- Higher-level normalization code calls these trie lookups to map runes to normalization metadata and decomposition entries.

**Risks / maintenance concerns**
- Generated file: manual edits are brittle and should be avoided.
- Large static tables increase binary/data footprint and can affect compile time.
- `lookupUnsafe*` functions rely on caller guarantees; misuse can produce incorrect behavior.
- Invalid UTF-8 paths intentionally return zero/short-width sentinel behavior; callers must handle this correctly to avoid infinite loops or skipped bytes.

**Study notes**
- Read this file as two layers: `lookup` code paths first, then table layout.
- For behavior understanding, trace `lookup -> lookupValue -> nfcValues/nfcSparse` and compare with the corresponding NFKC path.
- Because this is chunk `1/2`, full initialization flow and any `sync`-guarded globals likely continue in chunk 2.
