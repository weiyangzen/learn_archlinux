# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/cases/tables17.0.0.go

Source group: `group-035054-84bffb4982fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/cases/tables17.0.0.go`

- **Purpose:** Generated Unicode case-mapping trie tables and lookup routines for `golang.org/x/text/cases`, pinned to `UnicodeVersion = "17.0.0"` and gated by `//go:build go1.27`.
- **Important symbols/configuration:**
- `UnicodeVersion`: declares table source version.
- `xorData`, `exceptions`: compact encoded mapping/exception payloads.
- `caseTrie` + `newCaseTrie`: table access type constructor (stateless wrapper).
- `lookup`, `lookupString`: validated UTF-8 trie lookup returning `(value, size)`.
- `lookupUnsafe`, `lookupStringUnsafe`: fast-path lookup assuming valid/full UTF-8.
- `lookupValue`: routes to dense `caseValues` blocks or sparse blocks via `sparse.lookup`.
- `caseValues`, `caseIndex`, `sparseOffsets`, `sparseValues`: core compressed trie/index data.
- **Dependencies:** Uses types/constants/runtime wiring from `trieval.go` (`sparse`, `valueRange`, and interpretation of returned `uint16` as `info` bitfields).
- **Integration role:** This is the data + byte-level traversal engine behind rune case classification/mapping used by higher-level casing APIs; `trieval.go` explains semantics of returned values.
- **Risks/edge cases:**
- Generated file; manual edits are brittle and will be overwritten.
- `lookup*` functions require non-empty input; callers must satisfy precondition.
- Safe vs unsafe functions differ on invalid/truncated UTF-8 behavior; misuse of unsafe variants can yield wrong results.
- Build tag `go1.27` can exclude this table on older toolchains.
- Large static tables (~16 KiB plus strings) increase binary/data footprint.
- **Study notes:**
- The trie is multi-stage: first-byte dispatch (`caseIndex`) then dense/sparse block lookup.
- UTF-8 validation logic in safe lookups is explicit and returns partial-width errors (`sz` 0/1/2/3 depending on failure point).
- Dense block cutoff (`n < 24`) is a key compression/perf tradeoff.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/cases/trieval.go`

- **Purpose:** Defines how to interpret per-rune trie values (`type info uint16`) and provides shared sparse-block lookup logic; shared between generator and runtime output.
- **Important symbols/configuration:**
- `info` bit layout: case mode, exception flag/index, CCC class bits, XOR mapping/index bits, `inverseFoldBit`, `isMidBit`.
- Case mode constants: `cUncased`, `cTitle`, `cLower`, `cUpper`, `cIgnorableUncased`, `cIgnorableCased`, `cXORCase`.
- CCC constants: `cccBreak`, `cccZero`, `cccAbove`, `cccOther`.
- Helper methods: `isCased`, `isCaseIgnorable`, `isMid`, etc.
- Exception format docs: packed header/body encoding for fold/lower/upper/title mappings.
- Global wiring: `var trie = newCaseTrie(0)`, `var sparse = sparseBlocks{...}`.
- `sparseBlocks.lookup`: binary search over `valueRange` intervals.
- `lastRuneForTesting = rune(0x1FFFF)`.
- **Dependencies:** Consumed by generated table files (like `tables17.0.0.go`) for concrete arrays and trie traversal; no external runtime deps beyond standard Go primitives.
- **Integration role:** Semantic contract layer for table data. `tables*.go` returns raw `uint16`; this file defines how case engines decode and apply those bits.
- **Risks/edge cases:**
- Bitfield contract is tight; any generator/runtime drift breaks mappings silently.
- Exception header/body parsing is sensitive to length fields (`0x7` meaning no-change semantics).
- Sparse lookup returns `0` for miss; callers must treat that as meaningful default state.
- **Study notes:**
- `cXORCase` is a compression strategy for alternating upper/lower codepoint ranges.
- CCC bits are encoded directly in trie values to avoid separate canonical-class lookups in hot paths.
- This file is the best starting point to understand the meaning of numeric entries in `caseValues`/`sparseValues`.

