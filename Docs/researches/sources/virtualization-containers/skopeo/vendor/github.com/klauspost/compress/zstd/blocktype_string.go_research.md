# Research: sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/blocktype_string.go

Source group: `group-037328-c12ec9673d38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/README.md`

- **Purpose**: User-facing overview of the Go `zstd` package: capabilities, API patterns, performance claims, and operational guidance.
- **Important symbols/configuration**: `NewWriter`, `EncodeAll`, `NewReader`, `DecodeAll`, `WithEncoderConcurrency`, `WithDecoderConcurrency`, dictionary options (`WithEncoderDict`, `WithDecoderDicts`), ZIP registration guidance.
- **Dependencies**: External format/spec links (Facebook Zstd spec), package docs, benchmark datasets, cgo/comparison notes.
- **Integration role**: Defines intended usage patterns that match the code paths in `encoder.go`/`decoder.go` (streaming vs buffer, reuse, concurrency limits, dictionary behavior).
- **Risks**: Benchmarks are historical and may be stale; warns output bitstream stability is not guaranteed across versions; warns about cgo decoder behavior and ZIP global registration panics.
- **Study notes**: Treat as design contract for expected behavior/perf tradeoffs; cross-check claims with current code and tests before relying on exact guarantees.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/bitreader.go`

- **Purpose**: Reverse bitstream reader used by sequence/FSE decoding.
- **Important symbols/configuration**: `bitReader` fields (`value`, `cursor`, `bitsRead`), `init`, `get32BitsFast`, `fillFast`, `fill`, `finished`, `overread`, `close`.
- **Dependencies**: `internal/le` little-endian loads; `math/bits` for high-bit location.
- **Integration role**: Core low-level primitive for reading compressed sequence payloads after table setup.
- **Risks**: Heavy reliance on caller invariants (`get32BitsFast` has no safety checks); malformed streams can trigger EOF/overread paths; subtle off-by-one issues are high impact.
- **Study notes**: Understand bitstream direction and end-marker semantics first; then trace `prepareSequences` initialization and close-time validation.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/bitwriter.go`

- **Purpose**: Bit accumulator/emitter for sequence encoding.
- **Important symbols/configuration**: `bitWriter`, `bitMask16`, `bitMask32`, `addBits*` methods, `flush32`, `flushAlign`, `close` (writes end mark bit).
- **Dependencies**: None outside stdlib basics.
- **Integration role**: Used by block encoder when emitting entropy-coded sequence streams.
- **Risks**: Many methods are “NC” (no checks); correctness depends on disciplined flushing and valid bit widths.
- **Study notes**: Pair with `bitreader.go` to verify symmetry; confirm end-mark behavior against Zstd sequence bitstream rules.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/blockdec.go`

- **Purpose**: Block-level decoder for raw/RLE/compressed block types, literals parsing, sequence preparation/execution, and history updates.
- **Important symbols/configuration**: `blockDec`, `blockType`, `literalsBlockType`, limits (`maxCompressedBlockSize`, `maxOffsetBits`), pools (`huffDecoderPool`, `fseDecoderPool`), methods `reset`, `decodeLiterals`, `prepareSequences`, `decodeCompressed`, `decodeSequences`, `executeSequences`.
- **Dependencies**: `huff0`, internal FSE decoders, history/frame structures, `xxhash`, `crc32`.
- **Integration role**: Main per-block workhorse used by both sync and async decoder pipelines.
- **Risks**: Complex state transfer (`hist`, recent offsets, pooled decoders); malformed literal/sequence headers can fail in many branches; async fields (`async.*`) increase coupling risk.
- **Study notes**: Read in this order: `reset` → `decodeLiterals` → `prepareSequences` → `decodeSequences/executeSequences`; then compare sync path in `decoder.go`.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/blockenc.go`

- **Purpose**: Block-level encoder: literals/sequence modeling, entropy mode selection, header emission, and fallback to raw/RLE when beneficial.
- **Important symbols/configuration**: `blockEnc`, `blockHeader`, `literalsHeader`, `encode`, `encodeLits`, `encodeRaw`, `encodeRLE`, `genCodes`, offset management (`matchOffset`, `pushOffsets`, `popOffsets`).
- **Dependencies**: `huff0`, FSE encoders/state machines, bit writer.
- **Integration role**: Core compression output stage beneath higher-level encoder strategies (`enc_fast`, `enc_better`, etc.).
- **Risks**: High algorithmic complexity (mode heuristics, reverse sequence coding, table reuse); wrong size/header bookkeeping can corrupt streams; aggressive optimization may hide edge bugs.
- **Study notes**: Focus first on header structs and `encode` control flow; then inspect entropy mode decision (`chooseComp`) and final raw fallback checks.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/blocktype_string.go`

- **Purpose**: Generated `String()` implementations for enums (`blockType`, `literalsBlockType`, `seqCompMode`, `tableIndex`).
- **Important symbols/configuration**: `_name`/`_index` tables and compile-time constant checks.
- **Dependencies**: `strconv`; generated by `stringer`.
- **Integration role**: Debugging/log readability only.
- **Risks**: Drift if enum constants change without regenerating.
- **Study notes**: Do not hand-edit; regenerate via `go generate` when enum sets change.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/bytebuf.go`

- **Purpose**: Unified byte input abstraction for in-memory and streaming sources.
- **Important symbols/configuration**: `byteBuffer` interface; implementations `byteBuf` and `readerWrapper`; methods `readSmall`, `readBig`, `readByte`, `skipN`.
- **Dependencies**: `io`, `fmt`.
- **Integration role**: Shared input layer used by frame/block decoders to avoid duplicated I/O logic.
- **Risks**: EOF normalization behavior must stay consistent; `readBig` may allocate when destination capacity is insufficient.
- **Study notes**: Verify error semantics (`io.ErrUnexpectedEOF`) because upper decode logic depends on exact error types.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/bytereader.go`

- **Purpose**: Fast, mostly unchecked little-endian reader for parsing packed fields in byte slices.
- **Important symbols/configuration**: `byteReader` (`b`, `off`), `advance`, `overread`, `Uint32`, `Uint32NC`, `Int32`, `unread`, `remain`.
- **Dependencies**: None external.
- **Integration role**: Internal parser primitive for sequence table headers and dictionary parsing.
- **Risks**: Minimal bounds checks by design; caller discipline is mandatory.
- **Study notes**: Track where checked vs unchecked methods are used (`Uint32` fallback path vs `Uint32NC`).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/decodeheader.go`

- **Purpose**: Parses and re-encodes frame headers (including skippable frames) without full decode.
- **Important symbols/configuration**: `Header` struct, `HeaderMaxSize`, `Decode`, `DecodeAndStrip`, `AppendTo`, `FirstBlock` metadata.
- **Dependencies**: `encoding/binary`, `io`, frame/block constants.
- **Integration role**: Metadata inspection and preflight checks (window size, dict ID, block summary) for callers needing header introspection.
- **Risks**: Partial-input behavior (`FirstBlock.OK` false) can be misinterpreted; strict reserved-bit checks can reject nonconforming streams.
- **Study notes**: Useful entry point for tooling; map fields to Zstd spec sections referenced in comments.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/decoder.go`

- **Purpose**: Public decoder implementation supporting stream (`io.Reader`/`WriterTo`) and stateless buffer decode (`DecodeAll`), with sync/async pipelines.
- **Important symbols/configuration**: `Decoder`, `decoderState`, `NewReader`, `Reset`, `DecodeAll`, `nextBlock`, `startStreamDecoder`, `setDict`, checksum handling.
- **Dependencies**: `context`, `sync`, `xxhash`, block/frame/history components.
- **Integration role**: Central decompression API used by vendored consumers (here: Skopeo dependency tree).
- **Risks**: Concurrency/cancellation/channel lifecycle complexity; decoder pool reuse correctness is critical; checksum/frame-size checks must stay aligned across sync and async paths.
- **Study notes**: Study two execution modes separately (`nextBlockSync` vs async goroutine pipeline), then compare shared invariants (FCS, CRC, dict application).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/decoder_options.go`

- **Purpose**: Option model and validation for decoder construction/reset behavior.
- **Important symbols/configuration**: `decoderOptions`, `DOption`, defaults (`concurrent<=4`, lowMem true), options like `WithDecoderConcurrency`, `WithDecoderMaxMemory`, `WithDecoderMaxWindow`, `WithDecoderDicts`, `IgnoreChecksum`.
- **Dependencies**: `runtime`, `math/bits`, dict loader.
- **Integration role**: Safety/perf policy layer feeding `Decoder` behavior and resource limits.
- **Risks**: Some options are immutable across `ResetWithOptions`; misuse can silently alter memory/perf tradeoffs.
- **Study notes**: Pay attention to `resetOpt` guards and distinction between `maxDecodedSize` vs `maxWindowSize`.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/dict.go`

- **Purpose**: Dictionary parsing, inspection, and synthesis (`BuildDict`) for zstd dictionary workflows.
- **Important symbols/configuration**: `dict` struct (ID, literal/FSE tables, offsets, content), `loadDict`, `InspectDictionary`, `BuildDictOptions`, `BuildDict`.
- **Dependencies**: `huff0`, FSE decoders/encoders, sort/stats logic, binary I/O helpers.
- **Integration role**: Enables dictionary-backed compression/decompression via encoder/decoder options.
- **Risks**: Dictionary format strictness (ID cannot be 0, offset/content constraints); `BuildDict` is heuristic-heavy and can fail on weak training sets.
- **Study notes**: Separate “consume dictionary” path (`loadDict`) from “train dictionary” path (`BuildDict`) when reviewing.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/enc_base.go`

- **Purpose**: Shared encoder base state for fast-family encoders (history buffer, CRC, block ownership, dictionary setup).
- **Important symbols/configuration**: `fastBase`, `addBlock`, `ensureHist`, `matchlen`, `resetBase`, window sizing.
- **Dependencies**: `xxhash`, block encoder.
- **Integration role**: Common substrate reused by `enc_fast`, `enc_dfast`, `enc_better`, `enc_best`.
- **Risks**: History window maintenance and offset arithmetic are easy bug sources; reset behavior affects all derived encoders.
- **Study notes**: Understand `cur`, `maxMatchOff`, and history compaction first; most encoder correctness/perf hinges on these.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/enc_best.go`

- **Purpose**: Higher-compression “best” fast encoder variant using dual hash tables and richer match scoring.
- **Important symbols/configuration**: `bestFastEncoder`, `match` scoring (`estBits`), long/short table sizes, dictionary table initialization in `Reset`.
- **Dependencies**: `compress.ShannonEntropyBits`, shared match/hash helpers.
- **Integration role**: Implements higher-level compression mode (mapped to “best/better” encoder levels upstream).
- **Risks**: More complex heuristics and lazy matching increase maintenance and edge-case risk; large table memory footprint.
- **Study notes**: Key to read `improve`/cost model and repeat-offset handling to see why ratio improves over simpler modes.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/enc_better.go`

- **Purpose**: “Better” encoder variants (with and without dictionary) balancing speed/ratio using short+long match tables and shard-dirty reset optimization.
- **Important symbols/configuration**: `betterFastEncoder`, `betterFastEncoderDict`, table constants, `mark*ShardDirty`, `Reset` shard-copy logic.
- **Dependencies**: `fastBase`, table/hash helpers.
- **Integration role**: Mid/high compression strategy with optimized dictionary-table reuse.
- **Risks**: Dirty-shard bookkeeping correctness is critical; subtle bug in shard reset logic can poison future encodes.
- **Study notes**: Compare with `enc_fast` and `enc_best` to understand tradeoff ladder and dictionary-specific optimizations.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/enc_dfast.go`

- **Purpose**: Double-fast encoder variants using two hash tables (short+long) for faster match discovery, including dictionary-aware form.
- **Important symbols/configuration**: `doubleFastEncoder`, `doubleFastEncoderDict`, long-table shard dirty tracking, `Encode`/`EncodeNoHist`/`Reset`.
- **Dependencies**: `fastEncoder` and shared helpers.
- **Integration role**: Performance-oriented mode between basic fast and more compression-focused strategies.
- **Risks**: Many near-duplicate encode paths (hist vs nohist, dict vs nondict) raise divergence risk; wraparound/offset correctness remains sensitive.
- **Study notes**: Validate invariant parity across variants; ensure dict reset path and dirty-shard thresholds are tested.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/enc_fast.go`

- **Purpose**: Baseline fast encoder and dictionary variant, optimized for throughput with simpler matching.
- **Important symbols/configuration**: `fastEncoder`, `fastEncoderDict`, table constants (`tableBits`, `tableFastHashLen`), `Encode`/`EncodeNoHist`, shard-dirty reset strategy.
- **Dependencies**: `fastBase`, match/hash helpers.
- **Integration role**: Default speed-focused backend for low-latency compression levels.
- **Risks**: Fewer heuristics may reduce ratio; dictionary mode has extra state complexity (`allDirty`, shard copies); correctness depends on careful repeat-offset logic.
- **Study notes**: Start here before `dfast/better/best` since this is the simplest encoder core.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/encoder.go`

- **Purpose**: Public encoder API for streaming writes and stateless `EncodeAll`, with block pipeline, CRC, framing, and optional padding/skippable frame support.
- **Important symbols/configuration**: `Encoder`, internal `encoder` interface, `NewWriter`, `Reset`, `Write`, `ReadFrom`, `Flush`, `Close`, `EncodeAll`, `MaxEncodedSize`.
- **Dependencies**: selected backend encoders via options, frame/block encoding types, `xxhash`, `crypto/rand`.
- **Integration role**: Main compression entry point consumed by callers; orchestrates backend strategy + framing semantics.
- **Risks**: Async write pipeline (`wg`/`wWg`) must preserve ordering and errors; content-size enforcement and CRC/padding paths can fail late at `Close`.
- **Study notes**: Trace stream path (`Write`→`nextBlock`→`Close`) separately from one-shot path (`EncodeAll`); confirm dictionary and single-segment decisions per frame.

