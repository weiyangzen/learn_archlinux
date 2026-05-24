# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/protolazy/pointer_unsafe.go

Source group: `group-037767-c2bc2024172b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/protolazy/bufferreader.go`

- **Purpose:** Low-level protobuf byte cursor (`BufferReader`) for fast, allocation-free parsing primitives used by lazy decoding/indexing paths.
- **Important symbols/config:** `BufferReader{Buf, Pos}`, `DecodeVarint/DecodeVarint32` fast paths with slow fallback, `SkipValue` dispatch by `protowire.Type`, group-aware `SkipGroup`, bounds/overflow guards via `io.ErrUnexpectedEOF` and `errOverflow`.
- **Dependencies:** `google.golang.org/protobuf/encoding/protowire` (wire type semantics), `io` and `errors` for decode error contracts, `fmt` for malformed-wire diagnostics.
- **Integration role:** Provides the scanning engine that higher-level lazy index construction relies on; designed to move `Pos` deterministically while avoiding full decode of message contents.
- **Risks:** Manual unrolled decode/skip logic is performance-oriented but brittle; `Skip` trusts `Pos+n` arithmetic (safe in current int range assumptions but worth care); malformed group tags can panic upstream if callers assume valid messages.
- **Study notes:** Compare inlined paths in `lazy.go` to these methods to understand why code duplication exists (hot-path inlining). Track how `Done()`/`Remaining()` are used to prevent out-of-bounds on short buffers.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/protolazy/lazy.go`

- **Purpose:** Implements lazy field indexing over raw protobuf bytes so fields can be located/appended/sized without eager full unmarshal.
- **Important symbols/config:**  
  - `IndexEntry{FieldNum, Start, End, MultipleContiguous}` captures byte spans per top-level field occurrence block.  
  - `XXX_lazyUnmarshalInfo` stores protobuf buffer, atomic index pointer, and original `UnmarshalInputFlags` (`AllowedPartial` derives required-field policy).  
  - `buildIndex` scans tags/values and records spans; sorts when fields appear out-of-order.  
  - `FindFieldInProto`, `lookupField`, `AppendField`, `SizeField` expose lookup and extraction behavior, including non-contiguous repeated-field handling via `multipleEntries`.
- **Dependencies:** `protowire` for wire-type decoding behavior, `protoiface.UnmarshalInputFlags` for original unmarshal semantics, `sort` for index normalization, `atomicLoadIndex/atomicStoreIndex` from `pointer_unsafe.go`.
- **Integration role:** Bridge between runtime lazy-unmarshal state and raw wire bytes; likely used by protobuf runtime internals to defer parsing and fetch individual fields on demand.
- **Risks:**  
  - Marked deprecated (`XXX_lazyUnmarshalInfo` comment says near-future deletion), so downstream reliance is migration risk.  
  - `FindFieldInProto` panics if `buildIndex` fails (malformed bytes become crash path unless guaranteed validated input).  
  - Index build is top-level only; nested message internals are not indexed unless separately parsed.
- **Study notes:** Field ordering assumptions matter: contiguous repeats are coalesced in one entry, non-contiguous repeats produce multiple entries after sort. Understand this distinction before using `multipleContiguous` for semantics.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/protolazy/pointer_unsafe.go`

- **Purpose:** Atomic load/store helpers for `*[]IndexEntry` pointer used by lazy index initialization.
- **Important symbols/config:** `atomicLoadIndex`, `atomicStoreIndex`; both cast through `unsafe.Pointer` to use `sync/atomic` pointer ops.
- **Dependencies:** `sync/atomic`, `unsafe`.
- **Integration role:** Ensures one-time publication and lock-free reads of the lazily built index pointer in `XXX_lazyUnmarshalInfo`.
- **Risks:** Unsafe pointer casting is correctness-sensitive; relies on Go memory model guarantees around atomic pointer publication and immutable-by-convention pointed slice.
- **Study notes:** The atomicity is on the pointer, not slice contents; safe usage depends on writing index once, then read-only access afterward.

