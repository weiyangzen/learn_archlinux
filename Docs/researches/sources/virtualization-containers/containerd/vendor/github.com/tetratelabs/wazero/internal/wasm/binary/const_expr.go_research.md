# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/const_expr.go

Source group: `group-029019-44589a881a3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/code.go`
- **Purpose:** Decodes one Code section entry (`wasm.Code`): local declarations + function body bytes.
- **Important symbols/config:** `decodeCode`, `BodyOffsetInCodeSection`, local-type validation (`i32/f32/i64/f64/funcref/externref/v128`), terminal check `OpcodeEnd`.
- **Dependencies/integration:** Uses `leb128`, `wasm` opcode/type constants, and is called by `decodeCodeSection`.
- **Risks:** Large `sum`/`remaining` can allocate big slices (`localTypes`, `body`); validation is two-pass with `Seek` rewind and careful byte accounting, so malformed sizes can surface as EOF or length mismatch later.
- **Study notes:** `bodyOffsetInCodeSection` is derived from section-relative reader position (`codeSectionStart - r.Len()`), useful for debug/source mapping.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/const_expr.go`
- **Purpose:** Parses Wasm constant expressions used in globals/elements/data offsets.
- **Important symbols/config:** `decodeConstantExpression`; supports `i32/i64/f32/f64.const`, `global.get`, `ref.null`, `ref.func`, SIMD `v128.const`.
- **Dependencies/integration:** Uses `api.CoreFeatures` gates, `leb128`, `ieee754`; called from global/data/element decoders.
- **Risks:** Feature gating is strict and proposal-sensitive; malformed immediates or missing end opcode fail fast; SIMD path rewrites `ret.Opcode` to suffix opcode.
- **Study notes:** Captures immediate bytes in `ret.Data` via `ReadAt` + offset bookkeeping, enabling later reinterpretation.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/custom.go`
- **Purpose:** Reads non-`name` custom section payload into `wasm.CustomSection`.
- **Important symbols/config:** `decodeCustomSection(r, name, limit)`.
- **Dependencies/integration:** Used by `DecodeModule` for optional custom storage and DWARF extraction.
- **Risks:** Reads exactly `limit` bytes into memory; large custom sections can increase memory pressure.
- **Study notes:** Minimal parser by design; semantic interpretation happens elsewhere (e.g., DWARF names in `decoder.go`).

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/data.go`
- **Purpose:** Decodes data segments (active/passive/active-with-memory-index) per core 2.0 encoding.
- **Important symbols/config:** `dataSegmentPrefix*` constants, `decodeDataSegment`, bulk-memory feature requirement for non-zero prefixes.
- **Dependencies/integration:** Uses `decodeConstantExpression` for active offset and `leb128` vector length decoding.
- **Risks:** Large `vs` can allocate large `Init`; prefix/memory-index validation rejects unsupported layouts.
- **Study notes:** Prefix `0x2` enforces memory index `0` currently (future-proofing hook).

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/decoder.go`
- **Purpose:** Top-level module binary decoder (`DecodeModule`) orchestrating all section decoders.
- **Important symbols/config:** Magic/version checks, `checkSectionOrder`, per-section dispatch, section-length verification, `newMemorySizer`.
- **Dependencies/integration:** Central entrypoint; wires feature flags, memory runtime limits, optional custom/DWARF retention.
- **Risks:** Any section size/order mismatch aborts decode; DWARF construction ignores returned error from `dwarf.New`; ordering logic has explicit special cases (`Custom`, `DataCount`).
- **Study notes:** Final structural invariant checks function-count vs code-count, catching cross-section inconsistency.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/element.go`
- **Purpose:** Decodes element segments across legacy and bulk-memory/reference-types forms.
- **Important symbols/config:** `elementSegmentPrefix*` constants, `decodeElementSegment`, `decodeElementConstExprVector`, `decodeElementRefType`.
- **Dependencies/integration:** Relies on `decodeConstantExpression`, feature gates (`BulkMemoryOperations`, `ReferenceTypes`), and `wasm` sentinel encodings (null/global-wrapped init).
- **Risks:** Complex prefix matrix is easy to regress; large vectors allocate heavily; strict type matching between segment reftype and const-expr opcode/data.
- **Study notes:** `global.get` in element init is preserved as wrapped global index for instantiation-time resolution.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/errors.go`
- **Purpose:** Defines shared decoder sentinel errors.
- **Important symbols/config:** `ErrInvalidByte`, `ErrInvalidMagicNumber`, `ErrInvalidVersion`, `ErrInvalidSectionID`, `ErrCustomSectionNotFound`.
- **Dependencies/integration:** Wrapped throughout decoder helpers for contextual error messages.
- **Risks:** None significant; behavior depends on callers preserving wrapping context.
- **Study notes:** Useful anchors for tests asserting specific failure classes.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/export.go`
- **Purpose:** Decodes one export entry (name, kind, index).
- **Important symbols/config:** `decodeExport`, kind validation against func/table/memory/global.
- **Dependencies/integration:** Called by `decodeExportSection`, uses `decodeUTF8` and `leb128`.
- **Risks:** Invalid export kind bytes fail with `ErrInvalidByte`.
- **Study notes:** Uniqueness of export names is enforced at section-level (`decodeExportSection`), not here.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/function.go`
- **Purpose:** Decodes function type signatures from type section entries.
- **Important symbols/config:** `decodeFunctionType`, leading-byte check `0x60`, multi-value gate (`CoreFeatureMultiValue`).
- **Dependencies/integration:** Uses `decodeValueTypes`; consumed by `decodeTypeSection`.
- **Risks:** Invalid/result-overflow signatures rejected early; feature mismatch for multiple results is a hard error.
- **Study notes:** Calls `ret.String()` to populate cached string key for downstream canonicalization/lookups.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/global.go`
- **Purpose:** Decodes globals and global types.
- **Important symbols/config:** `decodeGlobal`, `decodeGlobalType`, mutability byte (`0x00`/`0x01`).
- **Dependencies/integration:** Global init uses `decodeConstantExpression`; section-level loop in `decodeGlobalSection`.
- **Risks:** Invalid mutability/value-type bytes are rejected.
- **Study notes:** Global type parsing is reused by imports (`decodeImport`).

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/header.go`
- **Purpose:** Defines Wasm binary preamble constants.
- **Important symbols/config:** `Magic = 00 61 73 6D`, `version = 01 00 00 00`.
- **Dependencies/integration:** `DecodeModule` checks these first for fast format rejection.
- **Risks:** None; static constants.
- **Study notes:** Version remains fixed across currently supported spec revisions in this code.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/import.go`
- **Purpose:** Decodes one import descriptor with type-specific payload.
- **Important symbols/config:** `decodeImport`, import type switch (`func/table/memory/global`), rich error wrapping with `module.name`.
- **Dependencies/integration:** Calls `decodeTable`, `decodeMemory`, `decodeGlobalType`; section-level counts/indexing handled in `decodeImportSection`.
- **Risks:** Invalid type byte and malformed desc payloads are hard failures; memory decode is runtime-limit aware.
- **Study notes:** `idx` is included in context, making decode errors diagnosable in large import vectors.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/limits.go`
- **Purpose:** Decodes min/max limits encoding (including shared flags from threads proposal).
- **Important symbols/config:** `decodeLimitsType`, flag bytes `0x00..0x03`, returns `(min, *max, shared)`.
- **Dependencies/integration:** Used by table and memory decoders.
- **Risks:** Invalid flag bytes fail; no semantic min/max validation here (deferred to callers).
- **Study notes:** Separation of syntactic decode from semantic validation keeps callers policy-specific.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/memory.go`
- **Purpose:** Decodes memory type and applies runtime sizing/validation policy.
- **Important symbols/config:** `decodeMemory`, threads gate for shared memories, shared-memory max-required rule.
- **Dependencies/integration:** Uses `decodeLimitsType`, injected `memorySizer`, and `wasm.Memory.Validate`.
- **Risks:** Feature misconfiguration (threads off + shared flag) is fatal; max absence on shared memory rejected.
- **Study notes:** `memorySizer` decouples parse-time limits from runtime capacity policy.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/names.go`
- **Purpose:** Decodes `name` custom section subsections (module/function/local names), skipping unknown subsections.
- **Important symbols/config:** `subsectionIDModuleName/FunctionNames/LocalNames`, `decodeNameSection`, helper decoders.
- **Dependencies/integration:** Triggered from custom-section handling in `DecodeModule`; uses `decodeUTF8`, `leb128`.
- **Risks:** Size/limit bookkeeping is manual; malformed subsection lengths can trigger skip/read errors.
- **Study notes:** Name maps preserve ordered associations (`NameAssoc`) rather than direct index-keyed hash semantics.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/section.go`
- **Purpose:** Implements per-section vector decoders and section-specific invariants.
- **Important symbols/config:** `decode*Section` functions for type/import/function/table/memory/global/export/start/element/code/data/data_count.
- **Dependencies/integration:** Core dispatch targets from `DecodeModule`; composes leaf decoders (`decodeImport`, `decodeCode`, etc.).
- **Risks:** Large declared vector sizes lead to direct slice allocations; some messages are generic, so higher-level context wrapping is important.
- **Study notes:** `decodeExportSection` enforces unique export names; `decodeCodeSection` passes section-relative start for body offsets.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/table.go`
- **Purpose:** Decodes table type and bounds.
- **Important symbols/config:** `decodeTable`, reftype read + reference-types gate, min/max consistency checks, shared-table rejection.
- **Dependencies/integration:** Uses `decodeLimitsType`; called by import/table section decoders.
- **Risks:** Non-funcref tables require feature enablement; shared bit is syntactically possible in limits but semantically forbidden for tables here.
- **Study notes:** Also enforces `Min <= MaximumFunctionIndex`, aligning table capacity with function-index domain limits.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/binary/value.go`
- **Purpose:** Decodes value type vectors and UTF-8 length-prefixed strings.
- **Important symbols/config:** `decodeValueTypes`, `decodeUTF8`, allowed value-type set includes `v128`, `externref`, `funcref`.
- **Dependencies/integration:** Foundational helper used across type/global/import/export/name decoding.
- **Risks:** `decodeUTF8` allocates `size` bytes directly; invalid UTF-8 is rejected; uses `unsafe.String` for zero-copy conversion.
- **Study notes:** `unsafe.String` here is a performance optimization; correctness relies on buffer lifetime and immutability assumptions after conversion.

