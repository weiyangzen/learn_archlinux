## CHUNK Research Notes: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/tables9.0.0.go` (bytes 0-262144)

### Purpose
- Generated Unicode/IDNA lookup tables and trie logic for `golang.org/x/net/idna`, pinned to `UnicodeVersion = "9.0.0"`.
- Implements fast UTF-8 rune classification/mapping lookup used by IDNA normalization/validation paths.
- This file is explicitly generated (`go generate`) and marked `//go:build !go1.10` (legacy-toolchain build path).

### Important Symbols / Configuration
- `UnicodeVersion`: declares table provenance (`9.0.0`).
- `mappings`, `xorData`: compact encoded mapping payloads (casefold/decomposition-like data consumed elsewhere in the package).
- `idnaTrie` + methods:
  - `lookup([]byte) (uint16, int)`
  - `lookupUnsafe([]byte) uint16`
  - `lookupString(string) (uint16, int)`
  - `lookupStringUnsafe(string) uint16`
  - `lookupValue(uint32, byte) uint16`
- Dense/sparse trie data structures:
  - `idnaValues` (dense blocks)
  - `idnaIndex` (UTF-8 traversal index)
  - `idnaSparseOffset`, `idnaSparseValues` (compressed sparse tail)
- Encoding behavior details:
  - Safe lookups validate UTF-8 starter/continuation bytes and return `(0, sz)` on illegal/incomplete sequences.
  - Unsafe lookups assume valid/full rune for speed.

### Dependencies
- Internal package dependencies (defined elsewhere in `idna` package):
  - `idnaSparse.lookup(...)`
  - `valueRange` type
  - Consumers that interpret returned `uint16` class/mapping codes and dereference `mappings`/`xorData`.
- No external runtime deps beyond standard Go primitives; this is data + hot-path lookup code.

### Integration Role
- Serves as core data backend for IDNA processing in vendored `x/net/idna`.
- In containerd’s vendor tree, this supports any component using IDN-aware domain handling via x/net.
- Because of `!go1.10` build tag, it is primarily a compatibility artifact for very old Go toolchains; modern builds likely select alternate table files.

### Risks / Maintenance Concerns
- **Do not hand-edit**: generated, large, and bit-packed; manual changes are high-risk and non-reviewable.
- **Version skew risk**: Unicode 9.0.0 tables are old; behavior may diverge from newer Unicode/IDNA expectations if this path is used.
- **Opaque constants** (`0x0008`, `0x0040`, `0xe...`) require companion decoder logic; misinterpreting these can cause subtle correctness/security bugs.
- **Dual safe/unsafe APIs**: misuse of `lookupUnsafe*` on invalid input can bypass validation assumptions.

### Study Notes
- Read algorithm flow in this order:
  1. `lookup*` UTF-8 byte-path branching,
  2. `idnaIndex` traversal,
  3. `lookupValue` dense-vs-sparse switch (`n < 124`),
  4. sparse decoding via `idnaSparseOffset` + `idnaSparseValues`.
- For semantic meaning of returned `uint16` values, inspect companion files where IDNA property bits and mapping resolution are decoded.
- This chunk is partial (1/2); sparse table tail and possibly additional generated data continue in the next chunk.
