## CHUNK Notes — `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/tables11.0.0.go` (bytes 262144–277040)

### Purpose
This chunk is the tail of the generated Unicode 11.0.0 IDNA trie tables, specifically `idnaSparseValues` entries (ending at block `0x113`) plus the table checksum footer.  
It encodes rune-classification/mapping metadata for non-dense UTF-8 blocks used by IDNA processing (lookup/validation/mapping).

### Important Symbols / Configuration
- `idnaSparseValues [1997]valueRange`  
  - This chunk covers later blocks like `0xd3 ... 0x113` with `{value, lo, hi}` ranges.
  - Header entries like `{value: 0x0000, lo: 0xNN}` define per-block metadata for sparse lookup.
- `idnaSparseOffset []uint16` (referenced by offsets in comments, e.g. `offset 0x6cf`, `0x7ca`)  
  - Maps sparse block index -> start in `idnaSparseValues`.
- Encoded `value` constants are packed `info` words interpreted by IDNA logic:
  - `0x0008` => `valid`
  - `0x0018` => `validNV8`
  - `0x0040` => `disallowed`
  - Others (e.g. `0x3308`, `0x0340`, `0x0818`, `0xb5b9`) include mapped/deviation/xor/index payloads.
- Footer:
  - `Total table size 42466 bytes (41KiB); checksum: 355A58A4`

### Dependencies
- `trie.go`:
  - `type valueRange struct { value uint16; lo, hi byte }`
  - `sparseBlocks.lookup(...)` binary-searches ranges and computes `r.value + (b-r.lo)*stride`.
- `trieval.go`:
  - Defines bit layout/category semantics for packed `info` values.
- Runtime IDNA profiles (`idna10.0.0.go` etc.) call trie lookups and interpret categories for map/validate behavior.

### Integration Role
This data is read-only infrastructure for `trie.lookupString(...)` and then `info(v).category()/joinType()` decisions during:
- mapping (`validateAndMap`)
- registration validation (`validateRegistration`)
- punycode-side validation (`validateFromPunycode`)

It is not business logic itself; correctness depends on generator output + decoder semantics staying aligned.

### Risks
- Manual edits are high risk (generated file; dense packed encoding).
- Mismatch risk if `tables11.0.0.go` and decoding logic (`trieval.go`/`trie.go`) diverge.
- Version skew risk across Unicode table versions in vendor tree (9/10/11/12/13 files coexist).

### Study Notes
- Treat this as compressed data, not hand-authored rules.
- For comprehension, read in this order:
  1. `trieval.go` (bit/category meaning),
  2. `trie.go` (sparse lookup algorithm),
  3. then table chunks like this one.
- The repeated range patterns in this chunk (`0x0008`/`0x0040` bands with sparse exceptions) show compression strategy: broad default categories with pinpoint overrides.
