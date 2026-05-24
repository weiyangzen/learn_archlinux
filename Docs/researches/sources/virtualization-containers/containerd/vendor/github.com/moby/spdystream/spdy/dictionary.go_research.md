# Research: sources/virtualization-containers/containerd/vendor/github.com/moby/spdystream/spdy/dictionary.go

Source group: `group-028918-0cbda50fcc01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/moby/spdystream/spdy/LICENSE`
- **Purpose**: BSD-3-Clause-style license text governing this vendored SPDY implementation.
- **Important symbols/config**: Redistribution conditions (source/binary notice retention), no-endorsement clause (`Google Inc.`/contributors), broad warranty/liability disclaimer.
- **Dependencies**: Legal companion to code files and `PATENTS`.
- **Integration role**: Defines reuse obligations for containerd’s vendored copy.
- **Risks**: Compliance risk if notices/disclaimer are dropped in redistribution artifacts.
- **Study notes**: Treat as provenance metadata; track in third-party notices.

### `sources/virtualization-containers/containerd/vendor/github.com/moby/spdystream/spdy/PATENTS`
- **Purpose**: Additional Google patent grant for the Go implementation included here.
- **Important symbols/config**: Irrevocable royalty-free grant, limited to necessarily infringed claims; explicit termination on patent litigation initiation.
- **Dependencies**: Extends legal posture of `LICENSE`.
- **Integration role**: Clarifies patent rights for downstream use of this vendored code.
- **Risks**: Legal termination trigger if organization files covered patent claims.
- **Study notes**: Keep with OSS legal review docs; this is not runtime behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/moby/spdystream/spdy/dictionary.go`
- **Purpose**: Defines static SPDY header compression dictionary bytes for zlib.
- **Important symbols/config**: `headerDictionary []byte` (single critical constant).
- **Dependencies**: Used by `zlib.NewWriterLevelDict` (writer path) and `zlib.NewReaderDict` (reader path).
- **Integration role**: Enables SPDY/3-compatible header block compression/decompression and better compression ratio.
- **Risks**: Any byte change can break wire compatibility; hard-to-audit large literal.
- **Study notes**: This is protocol data, not business logic; validate only against SPDY spec/reference implementations.

### `sources/virtualization-containers/containerd/vendor/github.com/moby/spdystream/spdy/options.go`
- **Purpose**: Functional options API for parser hardening/tuning.
- **Important symbols/config**: `FramerOption`, `WithMaxControlFramePayloadSize`, `WithMaxHeaderFieldSize`, `WithMaxHeaderCount`.
- **Dependencies**: Mutates `Framer` fields consumed in `read.go`.
- **Integration role**: Caller-facing safety knobs via `NewFramerWithOptions`.
- **Risks**: `maxFrameLength` applies to control-frame payload path only; unclear expectations if callers assume data-frame cap control here.
- **Study notes**: Zero values mean defaults; nonzero overrides.

### `sources/virtualization-containers/containerd/vendor/github.com/moby/spdystream/spdy/read.go`
- **Purpose**: SPDY frame deserialization, control/data frame dispatch, header block decompression, validation.
- **Important symbols/config**:
  - `ReadFrame`, `parseControlFrame`, `parseDataFrame`
  - `parseHeaderValueBlock` (header limits/enforcement)
  - `uncorkHeaderDecompressor` (dictionary-backed zlib state)
  - `cframeCtor` map (frame-type factory)
- **Dependencies**: `encoding/binary`, `compress/zlib`, `io`, `net/http`, `strings`, `headerDictionary`, `Framer` limits, invalid header maps.
- **Integration role**: Core inbound wire path for vendored SPDY transport.
- **Risks**:
  - **Case-mismatch bug risk**: parsed header names are lowercased, but `invalidReqHeaders`/`invalidRespHeaders` keys are mixed-case in `types.go`; invalid-header filtering may never match.
  - **Length underflow risk**: `h.length-10` / `h.length-4` in header-reading paths lacks explicit minimum-length guard; malformed short lengths can underflow (`uint32`) and distort payload-boundary handling.
  - Large/complex parsing surface; malformed compressed headers remain an attack surface despite size checks.
- **Study notes**: Add targeted tests for malformed control lengths, mixed-case forbidden headers, and compressed payload boundary behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/moby/spdystream/spdy/types.go`
- **Purpose**: Protocol model/types/constants/errors and `Framer` construction.
- **Important symbols/config**:
  - Protocol constants: `Version`, frame types/flags, `MaxDataLength`
  - Limits: `defaultMaxHeaderFieldSize`, `defaultMaxHeaderCount`
  - Wire structs: control/data frame structs
  - Errors: `ErrorCode`, `Error`
  - `Framer`, `NewFramer`, `NewFramerWithOptions`, `newFramer`
- **Dependencies**: `bytes`, `compress/zlib`, `io`, `net/http`, `headerDictionary`, options from `options.go`.
- **Integration role**: Shared contract for both serializer (`write.go`) and parser (`read.go`).
- **Risks**:
  - Same invalid-header map casing issue source is here (`invalidReqHeaders`, `invalidRespHeaders`).
  - SPDY/3 is legacy protocol; maintenance/security expectations should be conservative.
- **Study notes**: This file is the best entry point for protocol shape and framer lifecycle.

### `sources/virtualization-containers/containerd/vendor/github.com/moby/spdystream/spdy/write.go`
- **Purpose**: SPDY frame serialization and header block encoding/compression.
- **Important symbols/config**:
  - Frame `write` methods and `Framer.WriteFrame`
  - `writeControlFrameHeader`, `writeHeaderValueBlock`
  - Frame-specific encoders (`writeSynStreamFrame`, `writeSynReplyFrame`, `writeHeadersFrame`, `writeDataFrame`)
- **Dependencies**: `encoding/binary`, `io`, `math`, `net/http`, `strings`, `Framer` compression state.
- **Integration role**: Core outbound wire path complementary to `read.go`.
- **Risks**:
  - `headerCompressor.Flush()` return value is ignored in multiple paths (potential silent compression/write issues).
  - `Framer` has mutable shared buffers/compressor; not safe for concurrent use without external synchronization.
  - Write path lowercases headers but does not block forbidden connection-specific headers.
- **Study notes**: Validate round-trip behavior with `read.go`; add tests for flush error propagation and forbidden-header policy.

