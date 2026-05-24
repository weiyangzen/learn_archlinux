# Research: sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/gelf/tcpreader.go

Source group: `group-032889-51b96e96dee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/gelf/message.go`
- **Purpose**: Defines GELF message model, JSON encode/decode behavior, and helper for constructing log messages from raw bytes.
- **Important symbols/configuration**:
  - `type Message`: GELF core fields (`version`, `host`, `short_message`, `full_message`, `timestamp`, `level`, `facility`) plus `Extra` and `RawExtra`.
  - Syslog severity constants `LOG_EMERG`..`LOG_DEBUG` (0..7).
  - `MarshalJSONBuf`: custom merge of base JSON + `Extra` + `RawExtra`.
  - `UnmarshalJSON`: routes keys prefixed `_` into `Extra`; validates known field types.
  - `constructMessage`: trims input, splits short/full at first newline, sets default GELF metadata and `_file`/`_line`.
- **Dependencies**: `bytes`, `encoding/json`, `fmt`, `time`.
- **Integration role**: Core serialization contract used by both UDP and TCP writers/readers across this package.
- **Risks**:
  - `UnmarshalJSON` assumes non-empty keys (`k[0]`), can panic on empty key.
  - `RawExtra` insertion assumes object-like JSON slice (`[1:len-1]`), malformed raw bytes can break output.
  - Type assertions are strict; non-float JSON numbers for numeric fields can fail.
- **Study notes**: This file is the schema boundary. Any GELF extension or compatibility fix likely starts here.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/gelf/reader.go`
- **Purpose**: UDP GELF reader that handles chunk reassembly, decompression (gzip/zlib/plain), and JSON decode to `Message`.
- **Important symbols/configuration**:
  - `Reader{conn net.Conn}` with `NewReader(addr)` using UDP bind.
  - `ReadMessage`: receives up to 128 chunks, enforces same chunk ID, reassembles payload, auto-detects compression.
  - `Read`: convenience API returning `Full` or `Short` text into provided buffer.
- **Dependencies**: `bytes`, `compress/gzip`, `compress/zlib`, `encoding/json`, `io`, `net`, `strings`, `sync`.
- **Integration role**: Inbound GELF transport path for UDP senders; counterpart to `udpwriter.go`.
- **Risks**:
  - `Read` can truncate silently if caller buffer too small (explicit FIXME).
  - Chunk loop may discard/abort on out-of-band packets under packet interleaving.
  - No use of `mu` currently; concurrency assumptions are implicit.
- **Study notes**: Reassembly/compression detection logic is protocol-critical; verify behavior under packet loss/reordering.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/gelf/tcpreader.go`
- **Purpose**: TCP GELF reader/listener with connection lifecycle control and message framing by null byte terminator.
- **Important symbols/configuration**:
  - `TCPReader`: `listener`, current `conn` (unused in snippet), buffered `messages` channel (size 100).
  - `newTCPReader`: starts accept loop goroutine and close/drop signaling channels.
  - `handleConnection`: reads `ReadBytes(0)` frames, pushes to `messages`, supports async drop with deadlines.
  - `readMessage`: JSON-unmarshals frame minus trailing `\0`.
- **Dependencies**: `bufio`, `encoding/json`, `fmt`, `net`, `time`.
- **Integration role**: TCP ingestion path complementary to `TCPWriter`; enables framed GELF-over-TCP consumption.
- **Risks**:
  - `listenUntilCloseSignal` uses busy `select { default: }` loops (CPU spin risk).
  - Connection slice mutation during iteration (`append(conns[:0], conns[1:]...)`) is fragile.
  - Deadline/error/drop logic is timing-sensitive and may behave inconsistently under slow senders.
- **Study notes**: Connection management is the hardest part here; worth targeted tests for stop/drop races and goroutine cleanup.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/gelf/tcpwriter.go`
- **Purpose**: GELF sender over TCP with reconnect attempts and mutex-protected socket writes.
- **Important symbols/configuration**:
  - `TCPWriter` embeds `GelfWriter`; has `MaxReconnect` and `ReconnectDelay`.
  - Defaults: `DefaultMaxReconnect=3`, `DefaultReconnectDelay=1` (second).
  - `WriteMessage`: serializes message, appends `\0` frame delimiter, writes with reconnection.
  - `writeToSocketWithReconnectAttempts`: retries dial/write in lock scope.
- **Dependencies**: `fmt`, `net`, `os`, `sync`, `time`.
- **Integration role**: Reliable-ish alternative to UDP writer for environments preferring TCP transport.
- **Risks**:
  - Lock held across sleep/reconnect attempts can block concurrent writers for full retry window.
  - Partial write handling only checks length after single write call; no loop for short writes.
  - Reconnect failure error message combines old/new errors but may obscure root cause order.
- **Study notes**: Framing (`\0`) must match reader expectations; reconnection policy tuning affects backpressure and latency.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/gelf/udpwriter.go`
- **Purpose**: GELF UDP sender with compression, chunking, and pooled buffers for reduced allocations.
- **Important symbols/configuration**:
  - `UDPWriter` with `CompressionLevel` and `CompressionType` (`CompressGzip`, `CompressZlib`, `CompressNone`).
  - Chunking constants: `ChunkSize=1420`, `chunkedHeaderLen=12`, `chunkedDataLen=1408`.
  - `numChunks`, `writeChunked` implement GELF chunk protocol (`0x1e 0x0f` magic, 8-byte msg ID, seq/total).
  - `bufPool` + `newBuffer` reuse `bytes.Buffer`.
  - `NewUDPWriter` defaults to `flate.BestSpeed`, facility from `os.Args[0]`.
- **Dependencies**: `bytes`, `compress/flate`, `compress/gzip`, `compress/zlib`, `crypto/rand`, `fmt`, `io`, `net`, `os`, `path`, `sync`.
- **Integration role**: Main outbound GELF path for log streaming (likely default transport in many deployments).
- **Risks**:
  - `numChunks` overestimates exact-multiple sizes (`len/chunkedDataLen + 1`), causing extra empty chunk behavior.
  - `writeChunked` hard-fails if >128 chunks; large messages dropped.
  - UDP semantics: no delivery guarantee, ordering, or retransmission.
- **Study notes**: Protocol constants and chunk framing should be treated as compatibility-sensitive; changes require interoperability tests.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/gelf/utils.go`
- **Purpose**: Stack-frame inspection helpers to capture file/line metadata while skipping wrapper frames.
- **Important symbols/configuration**:
  - `getCaller(callDepth, suffixesToIgnore...)`: walks callers until non-ignored filename suffix.
  - `getCallerIgnoringLogMulti`: skips `/pkg/log/log.go` and `/pkg/io/multi.go`.
- **Dependencies**: `runtime`, `strings`.
- **Integration role**: Supports `constructMessage` callers so GELF `_file`/`_line` reflect user code location.
- **Risks**:
  - Suffix-based ignore is path-format dependent; portability changes could break filtering.
  - Caller depth assumptions can drift with refactors/wrappers.
- **Study notes**: Useful for attribution quality; verify with tests when logging stack wrappers change.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/gelf/writer.go`
- **Purpose**: Shared writer interface and base transport state for GELF writers.
- **Important symbols/configuration**:
  - `type Writer` interface: `Close`, `Write`, `WriteMessage`.
  - `type GelfWriter`: shared fields `addr`, `conn`, `hostname`, `Facility`, `proto`.
  - `(*GelfWriter).Close`: safe no-op on nil connection.
- **Dependencies**: `net`.
- **Integration role**: Common abstraction used by UDP/TCP writer implementations and callers expecting `io.Writer`-like behavior.
- **Risks**:
  - Minimal abstraction; transport-specific guarantees (retries, framing, compression) are outside interface contract.
- **Study notes**: Good anchor for understanding package API surface before diving into transport-specific files.

