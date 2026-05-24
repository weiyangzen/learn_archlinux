## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/idna/tables17.0.0.go` (chunk 1/2)

### Purpose
This chunk is a generated Unicode/IDNA data+lookup implementation for `golang.org/x/net/idna`, gated by `//go:build go1.27`, with `UnicodeVersion = "17.0.0"`.  
It provides fast rune classification/mapping data used during domain-name normalization/validation.

### Important symbols and configuration
- `UnicodeVersion`: pins table derivation to Unicode 17.0.0.
- `mappings`, `mappingIndex`, `xorData`: dense/compressed mapping payloads for character remapping.
- `idnaTrie` and methods:
  - `lookup([]byte) (uint16, int)`
  - `lookupUnsafe([]byte) uint16`
  - `lookupString(string) (uint16, int)`
  - `lookupStringUnsafe(string) uint16`
  - `lookupValue(n uint32, b byte) uint16`
- `newIdnaTrie(i int) *idnaTrie`: constructor stub (parameter unused in this chunk).
- Main tables:
  - `idnaValues` (dense trie blocks)
  - `idnaIndex` (UTF-8 trie transitions)
  - `idnaSparseOffset` + `idnaSparseValues` (sparse fallback blocks)

### Dependencies and coupling
- Uses package-local data structures and constants (`idnaValues`, `idnaIndex`, sparse tables).
- Calls `idnaSparse.lookup(n, b)` for sparse blocks; sparse lookup implementation/type details are outside this visible chunk.
- Uses low-level UTF-8 byte checks directly instead of `utf8` package helpers for speed and tighter control.

### Integration role
This file is the core table backend for IDNA processing in vendored `x/net/idna`.  
Higher-level IDNA profile logic likely consumes returned `uint16` category/mapping codes to enforce UTS#46/IDNA behaviors (map, valid/disallowed, contextual handling, etc.).

### Risks and maintenance notes
- Generated artifact (`DO NOT EDIT`): manual edits are brittle and should be replaced by regeneration.
- Build-tag sensitivity: `go1.27` means behavior can differ across Go-version-specific table files.
- UTF-8 error semantics are subtle:
  - returns `(0,0)` for incomplete sequences,
  - returns `(0,<consumed>)` for illegal continuations/starter patterns.
  Callers must correctly interpret `(value,size)` to avoid parser bugs.
- Table/mapping correctness is opaque in raw literals; regressions are hard to review manually.

### Study notes
- Treat this file as a data engine, not business logic.
- For understanding behavior, focus on:
  - how higher layers decode the `uint16` flags/indices,
  - how `mappings` + `xorData` are applied,
  - how sparse vs dense blocks affect coverage/performance.
- Because this is chunk 1/2, table definitions are incomplete here; final semantic decoding likely appears in remaining chunk(s) or neighboring files.
