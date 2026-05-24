## CHUNK Notes — `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/tables11.0.0.go` (bytes 0-262144, part 1/2)

### Purpose
Generated Unicode/IDNA lookup tables and trie traversal code for `golang.org/x/net/idna`, pinned to Unicode **11.0.0**. This file is data-heavy and drives fast rune classification/mapping during IDNA processing.

### Important symbols / configuration
- `//go:build go1.13 && !go1.14`: version-gated table variant for specific Go toolchain range.
- `const UnicodeVersion = "11.0.0"`: explicit Unicode data baseline.
- Large generated payloads:
  - `mappings` (mapping text payload)
  - `xorData` (compressed transform payload)
  - `idnaValues` (dense trie blocks, `uint16`)
  - `idnaIndex` (multi-byte UTF-8 traversal index)
  - `idnaSparseOffset`, `idnaSparseValues` (sparse tail blocks)
- Core APIs in this chunk:
  - `(*idnaTrie).lookup`, `lookupUnsafe`
  - `(*idnaTrie).lookupString`, `lookupStringUnsafe`
  - `(*idnaTrie).lookupValue`
  - `newIdnaTrie`

### Dependencies
- Internal package-only dependency graph: this code expects `idnaSparse`, `valueRange`, and related decode logic elsewhere in the same package/files (not fully visible in this chunk).
- No external runtime calls in shown region; behavior is table-driven.

### Integration role
- This is foundational runtime data for IDNA normalization/validation inside vendored `x/net/idna`.
- In containerd’s vendored tree, it indirectly affects any domain-name handling paths relying on this IDNA package.

### Risks / caveats
- **Staleness risk**: Unicode fixed at 11.0.0; newer Unicode/IDNA edge cases are not represented.
- **Version-fragmentation risk**: build-tag split by Go version can diverge behavior if other table files differ.
- **Correctness sensitivity**: UTF-8 boundary/error handling in `lookup*` is performance-oriented and subtle (different return sizes for invalid continuation bytes).
- **Operational cost**: very large static tables increase binary/data footprint; edits should be regeneration-only.

### Study notes
- Treat as generated artifact; do not hand-edit.
- To understand returned `uint16` semantics (`0x0008`, `0x0040`, `0xe105`, etc.), inspect decode/mapping consumers in sibling `idna` files.
- Since this is chunk 1/2, complete interpretation of sparse table coverage requires reading the second chunk (this one ends mid-`idnaSparseValues`).
