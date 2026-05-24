# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/const_expr.go

Source group: `group-034024-e085b2bda1d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `code.go`
- **Purpose**: Decodes a single Wasm code entry (locals + function body) into `wasm.Code`.
- **Key symbols/config**: `decodeCode`, `codeSectionStart`, `BodyOffsetInCodeSection`, local type validation against `wasm.ValueType*`, `math.MaxUint32` guard for total locals.
- **Dependencies**: `leb128` for varuint decoding, `wasm` opcode/type constants, `io` for strict reads/EOF behavior.
- **Integration role**: Called from `decodeCodeSection`; fills `LocalTypes` expanded from compressed local decls and raw `Body`.
- **Risks**: Two-pass locals parse + seek rewind is subtle; malformed lengths can drive `remaining` negative; requires body to end in `OpcodeEnd` but doesn’t validate full instruction stream here.
- **Study notes**: Offset math (`codeSectionStart - uint64(r.Len())`) is important for debugging/source mapping and any later PC-to-binary correlation.

### `const_expr.go`
- **Purpose**: Decodes initializer/constant expressions used by globals/elements/data offsets.
- **Key symbols/config**: `decodeConstantExpression`, feature gates (`CoreFeatureBulkMemoryOperations`, `CoreFeatureSIMD`), accepted opcodes (`i32/i64/f32/f64 const`, `global.get`, `ref.null`, `ref.func`, `v128.const`).
- **Dependencies**: `api.CoreFeatures`, `leb128`, `ieee754`, `wasm` opcode constants.
- **Integration role**: Shared parser for multiple sections (`global`, `data`, `element`), and stores immediate bytes in `ret.Data`.
- **Risks**: `ret.Opcode` can be suffix opcode for SIMD prefixed ops (intentional but easy to misuse); relies on `ReadAt`/offset bookkeeping that is easy to break if logic changes.
- **Study notes**: Terminator enforcement (`OpcodeEnd`) is strict; parsing allows only a constrained subset suitable for const expressions, not full instruction decoding.

### `custom.go`
- **Purpose**: Reads non-`name` custom section payload into `wasm.CustomSection`.
- **Key symbols/config**: `decodeCustomSection(r, name, limit)`.
- **Dependencies**: `bytes.Reader`, `wasm.CustomSection`.
- **Integration role**: Used by main module decoder for retained custom sections (including DWARF blobs).
- **Risks**: Uses `r.Read(buf)` without checking short read; error is returned but partial-read handling is implicit.
- **Study notes**: Minimal wrapper: no parsing by section type beyond raw bytes.

### `data.go`
- **Purpose**: Decodes one data segment across Wasm 1.0/2.0 prefix forms.
- **Key symbols/config**: `dataSegmentPrefix*` constants, `decodeDataSegment`, `ret.Passive`, `ret.OffsetExpression`, `ret.Init`.
- **Dependencies**: `api.CoreFeatures` (bulk-memory gate), `leb128`, `decodeConstantExpression`, `io.ReadFull`.
- **Integration role**: Section-level data loader feeding memory initialization/runtime data segment semantics.
- **Risks**: Prefix typo variable (`dataSegmentPrefx`) is harmless but readability risk; active-with-memory-index requires index zero here.
- **Study notes**: Non-zero prefix is only legal with bulk memory enabled; passive segments skip offset expr.

### `decoder.go`
- **Purpose**: Top-level Wasm binary module decoder and section dispatcher.
- **Key symbols/config**: `DecodeModule`, magic/version checks, `checkSectionOrder`, `newMemorySizer`, `dwarfEnabled`, `storeCustomSections`.
- **Dependencies**: all section decoders, `leb128`, `wasm`, `wasmdebug`, Go `debug/dwarf`.
- **Integration role**: Central orchestration layer producing fully-populated `*wasm.Module`, including import/export maps, optional DWARF line info, section consistency checks.
- **Risks**: Correctness depends on strict section length accounting and order checks; custom-section skipping/retention path differences affect debug data availability.
- **Study notes**: Final invariant check `function count == code count` is a key structural validation; `memorySizer` behavior significantly affects runtime memory bounds/capacity.

### `element.go`
- **Purpose**: Decodes element segments for table initialization across legacy and bulk-memory/reference-types encodings.
- **Key symbols/config**: prefix constants `0..7`, `decodeElementSegment`, `decodeElementConstExprVector`, `decodeElementRefType`, mode/type assignment (`Active/Passive/Declarative`).
- **Dependencies**: `api.CoreFeatures`, `leb128`, `decodeConstantExpression`, `wasm` element/ref constants.
- **Integration role**: Builds table init metadata consumed at instantiation.
- **Risks**: Complex prefix matrix is easy to regress; ref-type and const-expr opcode compatibility checks are critical; `global.get` in element init defers type resolution to instantiation.
- **Study notes**: `ensureElementKindFuncRef` enforces old fixed elemkind semantics; table index nonzero needs reference-types feature.

### `errors.go`
- **Purpose**: Defines shared package-level error sentinels.
- **Key symbols/config**: `ErrInvalidByte`, `ErrInvalidMagicNumber`, `ErrInvalidVersion`, `ErrInvalidSectionID`, `ErrCustomSectionNotFound`.
- **Dependencies**: std `errors`.
- **Integration role**: Used in decode error wrapping and caller-side discrimination.
- **Risks**: Mixed `%w` vs `%v` wrapping in callers may affect sentinel unwrapping consistency.
- **Study notes**: Keep sentinel usage consistent if extending decode paths.

### `export.go`
- **Purpose**: Decodes one export descriptor entry.
- **Key symbols/config**: `decodeExport`, export kind switch over `ExternType*`, name via `decodeUTF8`.
- **Dependencies**: `leb128`, `wasm`.
- **Integration role**: Used by export section decoder which also enforces unique names.
- **Risks**: Kind byte validation strict; malformed indices bubble with wrapped context.
- **Study notes**: No cross-validation against section sizes here; done at higher layer.

### `function.go`
- **Purpose**: Decodes function type signatures (`0x60`, params/results).
- **Key symbols/config**: `decodeFunctionType`, multi-value feature gate when `resultCount > 1`, cached `ret.String()`.
- **Dependencies**: `api.CoreFeatures`, `leb128`, `decodeValueTypes`.
- **Integration role**: Type section parsing; function type canonicalization/cache prep.
- **Risks**: Feature-gate boundary is important for compatibility with older engines.
- **Study notes**: The final `ret.String()` call is side-effectful cache warming.

### `global.go`
- **Purpose**: Decodes globals: type (value+mutability) and init const expression.
- **Key symbols/config**: `decodeGlobal`, `decodeGlobalType`, mutability bytes `0x00/0x01`.
- **Dependencies**: `decodeValueTypes`, `decodeConstantExpression`, `api.CoreFeatures`.
- **Integration role**: Populates global section entries for import/export/linking/runtime init.
- **Risks**: Mutability parsing is strict; init expr validity delegated to const-expr decoder.
- **Study notes**: Value type support includes newer refs/v128 via shared value-type parser.

### `header.go`
- **Purpose**: Defines Wasm binary magic and version constants.
- **Key symbols/config**: `Magic = 00 61 73 6D`, `version = 01 00 00 00`.
- **Dependencies**: none.
- **Integration role**: Used by `DecodeModule` header validation.
- **Risks**: None beyond accidental mutation (they are vars, not const arrays).
- **Study notes**: Version remains stable across current spec revisions.

### `import.go`
- **Purpose**: Decodes a single import entry and its descriptor by external kind.
- **Key symbols/config**: `decodeImport`, contextual error wrapping with `import[idx] module.name`.
- **Dependencies**: `decodeUTF8`, `leb128`, `decodeTable`, `decodeMemory`, `decodeGlobalType`, `api.CoreFeatures`.
- **Integration role**: Feeds import section assembly and per-type/per-module indexing.
- **Risks**: Descriptor branch correctness is critical; errors include rich context useful for diagnosis.
- **Study notes**: `memorySizer` and memory limits are injected here via memory decode path.

### `limits.go`
- **Purpose**: Decodes limits structure (`min/max`) plus threads-era shared flag variants.
- **Key symbols/config**: `decodeLimitsType`, flag values `0x00..0x03`, `shared` derivation.
- **Dependencies**: `leb128`.
- **Integration role**: Reused by memory and table decoders.
- **Risks**: Flag semantics are compact but subtle; wrong handling can break threads/shared memory/table validation.
- **Study notes**: Shared flag decoding is here; policy enforcement happens in callers.

### `memory.go`
- **Purpose**: Decodes memory type and validates against feature flags and runtime limits.
- **Key symbols/config**: `decodeMemory`, threads gate via `experimental.CoreFeaturesThreads`, shared memory must encode max, `mem.Validate(memoryLimitPages)`.
- **Dependencies**: `decodeLimitsType`, `api`, `experimental`, `wasm`.
- **Integration role**: Used for memory section and memory imports.
- **Risks**: Shared-memory constraints are strict and currently conservative; behavior depends on external `memorySizer`.
- **Study notes**: Constructs `wasm.Memory` with `IsMaxEncoded` and `IsShared`, then defers canonical validation to model type.

### `names.go`
- **Purpose**: Decodes custom `name` section subsections (module/function/local names).
- **Key symbols/config**: subsection IDs `0/1/2`, `decodeNameSection`, `decodeFunctionNames`, `decodeLocalNames`.
- **Dependencies**: `leb128`, `decodeUTF8`, `io.CopyN`, `wasm` name map types.
- **Integration role**: Optional metadata enrichment for debugging/tooling; integrated via custom section path.
- **Risks**: Subsection size accounting (`limit` decrements) must stay correct; unknown subsection skipping is size-based.
- **Study notes**: Stores entries in order of appearance (`result[i]`), with explicit indices inside each assoc struct.

### `section.go`
- **Purpose**: Section-level vector decoders and aggregators for all standard Wasm sections.
- **Key symbols/config**: `decode*Section` functions, import per-type counters, export duplicate-name check, code section start offset capture, optional data count handling.
- **Dependencies**: all element decoders (`decodeImport`, `decodeGlobal`, etc.), `api.CoreFeatures`, `leb128`, `io`.
- **Integration role**: Mid-layer between raw bytes and top-level `DecodeModule`.
- **Risks**: Many similar loops; off-by-one/size errors can cascade. `decodeDataCountSection` treats EOF as acceptable, which is nuanced.
- **Study notes**: `decodeExportSection` builds both ordered slice and name map; `decodeMemorySection` enforces at most one memory (unless spec/features evolve).

### `table.go`
- **Purpose**: Decodes table type and limits with feature-based type constraints.
- **Key symbols/config**: `decodeTable`, funcref default, reference-types gate for non-funcref, max/min checks, disallow shared tables.
- **Dependencies**: `decodeLimitsType`, `api.CoreFeatures`, `wasm`.
- **Integration role**: Used by table section and table imports.
- **Risks**: Shared flag rejection assumes no shared-table support; future spec changes would require updates.
- **Study notes**: Enforces `ret.Min <= MaximumFunctionIndex` and `max >= min` when max present.

### `value.go`
- **Purpose**: Decodes value type vectors and UTF-8 length-prefixed strings.
- **Key symbols/config**: `decodeValueTypes`, `decodeUTF8`, accepted value types include refs and `v128`.
- **Dependencies**: `leb128`, `utf8` validation, `unsafe.String`.
- **Integration role**: Core utility used broadly across section/type/name/import/export decoders.
- **Risks**: `unsafe.String` avoids copy and ties string storage to underlying buffer lifetime assumptions; currently safe because buffer escapes via returned string and Go heap semantics, but worth scrutiny.
- **Study notes**: `decodeUTF8` returns both decoded string and bytes consumed, enabling precise section/limit accounting.

