## `tables17.0.0.go` (chunk `00001/00002`) — research notes

- **Purpose**
  - Generated Unicode normalization data and lookup code for `golang.org/x/text/unicode/norm`, pinned to **Unicode 17.0.0** (`Version = "17.0.0"`).
  - Provides fast trie-based rune-property lookup used by normalization forms, especially NFC/NFKC paths shown in this chunk.

- **Important symbols / configuration**
  - `//go:build go1.27`: this table set is gated to Go 1.27 builds.
  - `MaxTransformChunkSize = 35 + maxNonStarters*4`: sizing contract for `Transform` callers to avoid `ErrShortDst` stalls.
  - `ccc` and constants (`firstMulti`, `firstCCC`, `firstLeadingCCC`, etc.): compact indices/thresholds for canonical combining class and decomposition metadata encoding.
  - `decomps` (`~19.6KB`): large packed decomposition payload.
  - `nfcTrie` and `nfkcTrie`:
    - `lookup`, `lookupString`: checked UTF-8 decoding with partial/illegal handling.
    - `lookupUnsafe`, `lookupStringUnsafe`: fast path assuming valid/full UTF-8.
    - `lookupValue`: dispatches dense-block (`*_Values`) vs sparse-block (`*_Sparse.lookup`) access.
  - Table families shown: `nfcValues`, `nfcIndex`, `nfcSparseOffset`, `nfcSparseValues`, and corresponding NFKC sections beginning (`nfkc*`).

- **Dependencies**
  - Internal dependency on package-local types/helpers (for example `valueRange`, sparse lookup helpers, `maxNonStarters`, likely defined elsewhere in `norm` package).
  - UTF-8 decoding is implemented locally in these trie methods; no external decoder dependency here.
  - `sync` is imported in this file; visible chunk does not yet show usage (likely in unseen lazy-init/table wiring later in file).

- **Integration role**
  - Core data plane for normalization transforms in this vendored `norm` package.
  - Used transitively by consumers like `skopeo` through vendored text handling; this file is foundational and not business-logic-specific.

- **Risks / maintenance concerns**
  - **Generated binary table file**: manual edits are unsafe and non-reviewable at semantic level.
  - **Version coupling**: behavior tied to Unicode 17.0.0; upstream/vendor drift can change normalization results.
  - **Build-tag gating**: `go1.27` constraint may select different table files across toolchains.
  - **Subtle API contract**: `lookup*` return `(value, size)` with special `size=0/1/2/3` invalid/incomplete semantics; misuse can cause parser edge bugs.

- **Study notes / next checks**
  - Confirm where packed `uint16` value bits are decoded into normalization actions (flags/class/decomp indexes).
  - Read remaining chunk for:
    - completion of `nfkcValues` and sparse tables,
    - any `sync.Once` or lazy init paths,
    - form wiring (`newNfcTrie/newNfkcTrie`) and cross-form sharing.
  - Cross-reference generator in upstream `golang.org/x/text` to understand table format evolution.
