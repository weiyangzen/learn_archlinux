# Research: sources/virtualization-containers/moby/daemon/libnetwork/bitmap/sequence_test.go

Source group: `group-032507-616b9f34f7e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/bitmap/.gitignore`
- **Purpose**: Ignores `testdata/rapid/**`, which is where `rapid` property-testing artifacts/counterexamples are typically stored.
- **Important config**: Single rule, recursive under `testdata/rapid`.
- **Dependencies/integration**: Tied to `pgregory.net/rapid` usage in tests; keeps generated debugging fixtures out of git.
- **Risks**: Failing-property reproductions may be lost unless manually preserved elsewhere.
- **Study note**: If investigating flaky/property failures, check local ignored `testdata/rapid` before cleanup.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/bitmap/sequence.go`
- **Purpose**: Implements a fixed-size bitmap with run-length encoding (RLE) of 32-bit blocks for compact storage and efficient allocation scans.
- **Important symbols/configuration**:
  - Constants: `blockLen=32`, `blockBytes=4`, `blockMAX`, `blockFirstBit`, `invalidPos`.
  - Errors: `ErrNoBitAvailable`, `ErrBitAllocated`.
  - Types: `Bitmap` (stateful allocator), `sequence` (RLE node: `block`, `count`, `next`), `noCopy` (copylock hint).
  - Core APIs: `New`, `Copy`, `Set`, `Unset`, `SetAny`, `SetAnyInRange`, `IsSet`, `OnesCount`, `MarshalBinary/JSON`, `UnmarshalBinary/JSON`.
  - Mutation core: `pushReservation` + `mergeSequences` split/insert/merge logic across sequence boundaries.
- **Dependencies**: `encoding/binary`, `encoding/json`, `errors`, `fmt`, `math/bits`; no external package dependencies.
- **Integration role**: Allocation primitive for libnetwork-style resource tracking (bit-as-resource slot), including range-constrained and serial scanning modes plus persistence format.
- **Risks**:
  - Not concurrency-safe; shared use without locking can corrupt allocator state.
  - `UnmarshalBinary` assumes minimum length and slices fixed offsets; malformed short input can panic before validation.
  - `curr` scan pointer intentionally not serialized/reset by unmarshal, so serial allocation behavior depends on object lifecycle.
  - Recursive `mergeSequences` may be costly on very fragmented long chains.
- **Study notes**:
  - Understand invariants: adjacent nodes should never have equal `block` after merge.
  - Track coordinate conversions carefully (`ordinal` ↔ `bytePos/bitPos`).
  - `OnesCount` is optimized to count repeated blocks without decompression.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/bitmap/sequence_test.go`
- **Purpose**: Comprehensive correctness/regression suite for sequence operations, allocation semantics, serialization compatibility, and range counting.
- **Important symbols/configuration**:
  - Dense table tests for `getAvailableBit`, `findSequence`, `checkIfAvailable`, `pushReservation`, `mergeSequences`.
  - Regression case in `TestSetAnyInRange` documents a prior `pushReservation` case-(B) bug.
  - Compatibility guard: JSON golden blob `goldenV0` in `TestMarshalJSON`.
  - Property testing: `rapid.Check` in `TestOnesCount`.
  - Fixture: `getTestSequence()` complex mixed RLE chain.
- **Dependencies**: `testing`, `errors`, `math/rand`, `time`, `gotest.tools/v3/assert`, `gotest.tools/v3/assert/cmp`, `pgregory.net/rapid`.
- **Integration role**: Acts as executable spec for allocator behavior (including serial vs non-serial `SetAny` behavior and partial-range semantics) and persistence backward compatibility.
- **Risks**:
  - Randomized tests seed with `time.Now()`; generally stable but can make failures non-reproducible without captured seed (seed is logged in failures).
  - Golden format test can fail on intentional encoding changes, requiring explicit migration/update discipline.
- **Study notes**:
  - Start with `TestPushReservation` + `TestSetAnyInRange` to understand sequence split/merge edge cases.
  - `TestOnesCount` is the best reference for expected inclusive range semantics and boundary handling.

