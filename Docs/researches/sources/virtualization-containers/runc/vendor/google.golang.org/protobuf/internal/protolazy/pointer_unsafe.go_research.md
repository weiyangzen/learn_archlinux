# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/protolazy/pointer_unsafe.go

Source group: `group-037191-c821418162bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/protolazy/bufferreader.go`

- **Purpose**
  - Low-level protobuf wire reader/skipper over `[]byte` with mutable cursor (`BufferReader{Buf, Pos}`).
  - Optimized for fast sequential parsing and selective skipping without full decode.

- **Important symbols / behavior**
  - `DecodeVarint`, `DecodeVarint32`: fast-path unrolled varint decoding; fallback to `DecodeVarintSlow`.
  - `DecodeVarintSlow`: bounded loop (max 10 bytes / 64 bits), returns `io.ErrUnexpectedEOF` or `errOverflow`.
  - `SkipValue(tag)`: dispatches by wire type (`protowire.Type(tag&0x7)`), supports groups.
  - `SkipGroup(tag)`: stack-based nested group skipping with field-number match validation.
  - `SkipVarint`, `SkipFixed64`, `SkipFixed32`, `SkipBytes`, `Skip(n)`: cursor movement helpers.
  - `Done`, `Remaining`: stream-state helpers.
  - Shared errors: `errOutOfBounds`, `errOverflow`.

- **Dependencies**
  - `google.golang.org/protobuf/encoding/protowire` for wire-type constants.
  - `io` for EOF semantics; `fmt` for wire/group mismatch errors.

- **Integration role**
  - Core primitive used by lazy indexing code to scan protobuf bytes safely and quickly.
  - Avoids object allocation and full field materialization during index build.

- **Risks / edge cases**
  - `Skip(n)` checks only upper bound (`len < Pos+n`); negative `n` is not guarded (caller must ensure non-negative lengths).
  - Group wire format is legacy; malformed/mismatched end-group tags produce explicit errors.
  - Fast-path logic is manually unrolled; correctness relies on strict bounds assumptions already checked.

- **Study notes**
  - `DecodeVarint32` may call 64-bit slow decoder and cast, so overflow detection behavior follows varint rules, then truncates to `uint32`.
  - Repeated `goto done/out` patterns are intentional for branch-efficient hot paths.

---

### `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/protolazy/lazy.go`

- **Purpose**
  - Implements lazy field-location indexing for protobuf messages (`XXX_lazyUnmarshalInfo` + `IndexEntry`).
  - Enables extracting or sizing raw encoded fields by number without full unmarshal traversal.

- **Important symbols / behavior**
  - `IndexEntry{FieldNum, Start, End, MultipleContiguous}`: byte-span metadata per top-level field segment.
  - `XXX_lazyUnmarshalInfo` (deprecated): stores source protobuf bytes, unmarshal flags, and atomically published index pointer.
  - `buildIndex(buf)`: single pass over wire stream using `BufferReader`; records contiguous runs, sorts if out-of-order field numbers appear.
  - `FindFieldInProto(fieldNum)`: lazy-builds index on first use; panics if index construction fails.
  - `lookupField(...)`: returns single span or `multipleEntries` for non-contiguous repeated field encodings.
  - `SizeField`, `AppendField`: consumer-facing helpers built on lookup results.
  - `AllowedPartial`: derives from `protoiface.UnmarshalCheckRequired` flag.

- **Dependencies**
  - `protowire` for wire-type dispatch.
  - `protoiface` (`runtime/protoiface`) for unmarshal flags.
  - `sort` for normalization when fields are encountered out of numeric order.
  - Atomic helpers from `pointer_unsafe.go`.

- **Integration role**
  - Bridge between unmarshaled message state and raw wire bytes in protobuf runtime internals.
  - Supports deferred field decoding/access patterns in `google.golang.org/protobuf` internals vendored into `runc`.

- **Risks / edge cases**
  - On corrupt wire data during lazy lookup, code `panic`s (`FindFieldInProto`) rather than returning error.
  - Uses legacy/deprecated `XXX_` API; future upstream removal could force refactors.
  - Index lookup is linear scan (not binary search), trading simplicity for potential cost on very large field counts.

- **Study notes**
  - Index is top-level only; submessages are not recursively indexed.
  - Repeated field handling distinguishes:
    - contiguous repeated encodings (`MultipleContiguous=true` in one entry), vs
    - non-contiguous repeated encodings (`multipleEntries` slice returned).

---

### `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/protolazy/pointer_unsafe.go`

- **Purpose**
  - Provides atomic load/store wrappers for `*[]IndexEntry` pointer publication.

- **Important symbols / behavior**
  - `atomicLoadIndex(p **[]IndexEntry) *[]IndexEntry`
  - `atomicStoreIndex(p **[]IndexEntry, v *[]IndexEntry)`
  - Uses `atomic.LoadPointer` / `atomic.StorePointer` with `unsafe.Pointer` casts.

- **Dependencies**
  - `sync/atomic`
  - `unsafe`

- **Integration role**
  - Ensures thread-safe one-time visibility of lazily built index in `XXX_lazyUnmarshalInfo` without mutexes.
  - Enables lock-free read path after index creation.

- **Risks / edge cases**
  - Relies on unsafe pointer conversions; correctness depends on Go memory model assumptions and pointer lifetime.
  - No CAS: concurrent builders may duplicate work, but final stored pointer remains valid for readers.

- **Study notes**
  - Atomicity is on pointer publication, not on slice contents mutation; design assumes index slice is immutable once built.

