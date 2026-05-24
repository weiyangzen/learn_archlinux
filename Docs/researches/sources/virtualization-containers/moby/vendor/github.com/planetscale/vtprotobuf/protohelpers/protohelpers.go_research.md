# Research: sources/virtualization-containers/moby/vendor/github.com/planetscale/vtprotobuf/protohelpers/protohelpers.go

Source group: `group-033885-2f4a616990a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/planetscale/vtprotobuf/protohelpers/protohelpers.go`

**Purpose**
- Low-level protobuf wire-format helpers used by generated/runtime code for fast encode/decode primitives.
- Focuses on varint sizing/encoding and skipping unknown fields while unmarshaling.

**Important symbols / configuration**
- `ErrInvalidLength`: signals negative/invalid decoded length.
- `ErrIntOverflow`: signals varint decode overflow past 64 bits.
- `ErrUnexpectedEndOfGroup`: signals malformed group termination.
- `EncodeVarint(dAtA []byte, offset int, v uint64) int`:
  - Back-fills varint bytes into an existing buffer.
  - Assumes caller precomputed size and provides end-offset.
- `SizeOfVarint(x uint64) int`:
  - Uses `bits.Len64(x|1)` trick for branch-light size computation.
- `SizeOfZigzag(x uint64) int`:
  - Computes varint size after zigzag transform (signed-int packing behavior).
- `Skip(dAtA []byte) (int, error)`:
  - Parses one wire record (including nested groups) and returns byte count to next record.
  - Handles wire types `0,1,2,3,4,5`; errors on illegal wire type.

**Dependencies**
- Standard library only: `fmt`, `io`, `math/bits`.
- No external runtime dependency inside this file, making it portable and performance-oriented.

**Integration role**
- Lives under vendored `vtprotobuf` helpers, so it likely supports generated fast-path marshaling/unmarshaling in Moby’s vendored protobuf stack.
- `Skip` is especially important for forward compatibility (unknown fields) during decode.

**Risks / edge cases**
- `EncodeVarint` relies on correct caller buffer sizing and offset discipline; misuse can corrupt memory slice contents.
- `Skip`’s length accumulation uses `int`; extremely large malformed lengths can pressure bounds logic (guarded by overflow/negative checks, but still a fuzz target).
- Group wire types (`3/4`) are deprecated in modern protobuf usage; code must still correctly track `depth` to avoid parse desync.
- Returns generic `fmt.Errorf("proto: illegal wireType %d", wireType)` for unknown wire types; callers should treat as malformed input.

**Study notes**
- Backward varint writing (`offset -= size`) is a common protobuf optimization to avoid realloc during marshal.
- `SizeOfVarint` formula: `(bitlen+6)/7` is the canonical byte-count conversion for base-128 varints.
- `Skip` is effectively a minimal wire scanner; understanding its switch by wire type is key to debugging unknown-field parsing issues.

