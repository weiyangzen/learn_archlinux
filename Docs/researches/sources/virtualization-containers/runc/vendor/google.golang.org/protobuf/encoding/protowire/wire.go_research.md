# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/encoding/protowire/wire.go

Source group: `group-037173-cd03114f58da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/encoding/protowire/wire.go`

- **Purpose**
  - Implements low-level Protobuf wire-format primitives: tag/value parsing, encoding, size calculation, and scalar transforms (zig-zag, bool).
  - Acts as a fast, allocation-light building block beneath higher-level message marshal/unmarshal logic.

- **Important symbols / configuration**
  - `Number`, `Type`: core wire identifiers.
  - Field-number bounds: `MinValidNumber=1`, reserved `19000..19999`, `MaxValidNumber=1<<29-1`.
  - Wire types: `VarintType`, `Fixed32Type`, `Fixed64Type`, `BytesType`, `StartGroupType`, `EndGroupType`.
  - Error-code convention: parsing functions return negative `int` codes; `ParseError` maps to concrete `error`.
  - `DefaultRecursionLimit=10000`: used by grouped-field parsing to limit nested recursion.
  - Key APIs:
    - Field-level: `ConsumeField`, `ConsumeFieldValue`, `ConsumeTag`, `AppendTag`.
    - Varint/fixed/bytes/string/group: `Append*`, `Consume*`, `Size*`.
    - Tag codec: `EncodeTag`, `DecodeTag`.
    - Scalar helpers: `EncodeZigZag`/`DecodeZigZag`, `EncodeBool`/`DecodeBool`.

- **Dependencies**
  - Stdlib: `io` (EOF mapping), `math` (int32 bound in `DecodeTag`), `math/bits` (`SizeVarint` optimization).
  - Internal: `google.golang.org/protobuf/internal/errors` for package-local error values.

- **Integration role**
  - Core wire-format engine for vendored protobuf runtime used in this repo’s dependency tree.
  - Provides deterministic encode/decode behavior that upper layers rely on for correctness and compatibility with protobuf binary format.

- **Risks / edge cases**
  - Callers must handle negative return lengths correctly; forgetting `ParseError` mapping can hide parse failures.
  - `ConsumeFieldValue` on groups depends on recursion depth and matching end-group field numbers; malformed groups produce explicit errors.
  - Reserved/invalid wire forms are surfaced (`errCodeReserved`, `errCodeFieldNumber`, overflow/truncation).
  - `ConsumeBytes`/`ConsumeString` trust length prefix within input bounds; large but valid lengths can still pressure memory/CPU in upstream callers.
  - Group handling trims denormalized varint tails in `ConsumeGroup`; subtle behavior to preserve compatibility with non-canonical encodings.

- **Study notes**
  - The varint parser is intentionally unrolled for speed and precise overflow/truncation detection.
  - `SizeVarint` includes CPU/compiler-oriented micro-optimizations (LZCNT-friendly path, zero-case handling).
  - `DecodeTag` allows wire-type bits via `x & 7`; semantic rejection of unsupported types occurs later during value consumption.

