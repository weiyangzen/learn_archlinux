# Research: sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/matchalgorithm.go

Source group: `group-037426-aaa7bdb38ee6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/bintree.go`
- **Purpose:** Binary-tree matcher for encoder lookahead; indexes rolling 4-byte keys (`x`) to choose next LZMA op (`lit` vs `match`).
- **Important symbols/config:** `binTree`, `node`, `newBinTree(capacity)`, `WriteByte/Write`, `NextOp(rep)`, `matchParams` (`check=32`, `nAccept=maxMatchLen`, optional `stopShorter`), `null` sentinel.
- **Dependencies/integration:** Uses `encoderDict` buffer (`Peek`, `matchLen`) and `operation` types; selected through `MatchAlgorithm.BinaryTree`.
- **Risks/study notes:** Tree is unbalanced (pathological input can degrade speed); circular overwrite removal logic is subtle (`hoff/front/remove`); matching has early-prune heuristics that trade ratio vs CPU.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/bitops.go`
- **Purpose:** Bit primitives, mainly `nlz32` (leading-zero count) used for distance slot math.
- **Important symbols/config:** De Bruijn constant/table (`ntz32Const`, `ntz32Table`), `nlz32`.
- **Dependencies/integration:** `distcodec.go` calls `nlz32` to derive `posSlot`/bit width.
- **Risks/study notes:** Correctness is critical for distance coding interoperability; small and performance-oriented, so edge-case tests (`x=0`, powers of two) are key.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/breader.go`
- **Purpose:** Adapter to provide `io.ByteReader` from generic `io.Reader` with minimal buffering.
- **Important symbols/config:** `ByteReader(r)`, `breader.ReadByte`.
- **Dependencies/integration:** Used by range decoder initialization paths (`newRangeDecoder` via `Reader`/`Reader2`).
- **Risks/study notes:** Returns custom error if `Read` yields `n<1` with nil error; behavior depends on upstream `Reader` contract quality.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/buffer.go`
- **Purpose:** Core circular byte buffer used by encoder/decoder dictionaries.
- **Important symbols/config:** `buffer` (`front/rear`), `Buffered`, `Available`, `Read/Peek/Write/WriteByte/Discard`, `ErrNoSpace`, `matchLen`.
- **Dependencies/integration:** Embedded by `encoderDict` and `decoderDict`; `matchLen` supports matcher implementations.
- **Risks/study notes:** One-slot-empty ring invariant is easy to misuse; wraparound math (`addIndex`) underpins correctness/perf; typo in error message text only cosmetic.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/bytewriter.go`
- **Purpose:** Write limiter wrapper for byte-level outputs.
- **Important symbols/config:** `LimitedByteWriter{BW,N}`, `ErrLimit`, `WriteByte`.
- **Dependencies/integration:** Used by `rangeEncoder`; writer-side chunking/stream termination logic depends on `ErrLimit`.
- **Risks/study notes:** Only enforces byte count, not framing semantics; callers must handle partial-progress states correctly.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/decoder.go`
- **Purpose:** Raw LZMA operation decoder and dictionary applicator.
- **Important symbols/config:** `decoder`, `newDecoder`, `readOp`, `decodeLiteral`, `decompress`, `errEOS`, `errSize`, `errDataAfterEOS`.
- **Dependencies/integration:** Uses `rangeDecoder`, `state` probability models/codecs, `decoderDict`; wrapped by `Reader` and `Reader2`.
- **Risks/study notes:** EOS/size validation branches are subtle; must keep `rep` history/state transitions consistent with encoder for compatibility.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/decoderdict.go`
- **Purpose:** Decoder-side dictionary with readable output window.
- **Important symbols/config:** `decoderDict{buf,head}`, `WriteByte`, `writeMatch`, `byteAt`, `dictLen`, `Reset`.
- **Dependencies/integration:** Consumed by `decoder` and `uncompressedReader`; `writeMatch` enforces match constraints.
- **Risks/study notes:** `Reset` keeps buffered unread bytes (intentional for pipeline behavior); `writeMatch` copying across wrap boundaries is correctness-sensitive.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/directcodec.go`
- **Purpose:** Fixed-bit direct encoding/decoding (equiprobable bits).
- **Important symbols/config:** `directCodec` (`Bits`, `Encode`, `Decode`).
- **Dependencies/integration:** Used by `distCodec` for high-distance direct bits.
- **Risks/study notes:** Simple loop-based bit order (MSB-first) must match spec precisely.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/distcodec.go`
- **Purpose:** LZMA distance encoder/decoder.
- **Important symbols/config:** distance constants (`minDistance`, `maxDistance`, `startPosModel`, `endPosModel`, `alignBits`), `distCodec.init/Encode/Decode`, `lenState`.
- **Dependencies/integration:** Uses `treeCodec`, `treeReverseCodec`, `directCodec`, `nlz32`; called from `state` in encoder/decoder paths.
- **Risks/study notes:** Slot computation and split between modeled/direct bits is interoperability-critical; EOS marker is encoded as `0xffffffff` distance offset.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/encoder.go`
- **Purpose:** Raw LZMA operation encoder over dictionary buffer.
- **Important symbols/config:** `encoder`, `newEncoder`, `writeLiteral`, `writeMatch`, `writeOp`, `compress`, `Close`, `eosMatch`, `opLenMargin`.
- **Dependencies/integration:** Uses `encoderDict` + matcher, `state`, `rangeEncoder`, optional `eosMarker`.
- **Risks/study notes:** `margin`/`ErrLimit` logic protects stream closeability under output caps; rep-distance state updates must mirror decoder exactly.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/encoderdict.go`
- **Purpose:** Encoder dictionary + lookahead buffer wrapper, feeding matcher state.
- **Important symbols/config:** `matcher` interface, `encoderDict`, `Discard` (advances head and writes into matcher), `Available`, `ByteAt`, `CopyN`.
- **Dependencies/integration:** Bridges input buffering to match-finder (`hashTable`/`binTree`) and encoder state queries.
- **Risks/study notes:** Separation between buffered input and committed dictionary (`head`) is subtle; `Discard` assumes `n<=MaxMatchLen` contract from caller.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/fox.lzma`
- **Purpose:** Binary sample artifact (likely fixture/vector) in classic `.lzma` format.
- **Important symbols/config:** Not source code; contains compressed bytes only.
- **Dependencies/integration:** Typically used by tests/examples (not visible in provided set).
- **Risks/study notes:** Opaque binary in vendor tree; provenance/expected plaintext should be verified via nearby tests if auditing.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/hashtable.go`
- **Purpose:** Hash-chain match finder (alternative to binary tree).
- **Important symbols/config:** `hashTable`, `newHashTable`, `WriteByte`, `Matches`, `NextOp`, limits `maxMatches=16`, `shortDists=8`, table exponent bounds.
- **Dependencies/integration:** Depends on `internal/hash` rolling hash; uses `encoderDict`/`buffer.matchLen`; selected via `MatchAlgorithm.HashTable4`.
- **Risks/study notes:** Fixed match caps favor speed over ratio; chained deltas can drop references when distance exceeds `uint32`/buffered window.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/header.go`
- **Purpose:** Classic LZMA 13-byte header encode/decode and sanity helpers.
- **Important symbols/config:** `Header{Properties,DictSize,Size}`, `marshalBinary/unmarshalBinary`, `HeaderLen`, `noHeaderSize`, `ValidHeader`.
- **Dependencies/integration:** Used by `Reader`/`Writer`; depends on `Properties` codec.
- **Risks/study notes:** `ValidHeader` explicitly documented as non-authoritative; size/dict validation policy is strengthened in `ReaderConfig`.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/header2.go`
- **Purpose:** LZMA2 chunk header/state machine and dictionary-capacity code mapping.
- **Important symbols/config:** `chunkType` constants (`cEOS...cLRND`), `chunkHeader` marshal/unmarshal, `chunkState.next/defaultChunkType`, `DecodeDictCap/EncodeDictCap`.
- **Dependencies/integration:** Used by `Reader2`/`Writer2` for chunk framing, resets, and transitions.
- **Risks/study notes:** State machine correctness is essential to reject malformed chunk sequences; header bit packing combines type and size high bits.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/lengthcodec.go`
- **Purpose:** LZMA match-length entropy codec.
- **Important symbols/config:** `minMatchLen=2`, `maxMatchLen=273`, `lengthCodec` (`choice`, `low/mid/high` trees), `Encode/Decode`.
- **Dependencies/integration:** Used as `lenCodec` and `repLenCodec` in `state`, then by encoder/decoder op paths.
- **Risks/study notes:** Pos-state-indexed low/mid models impact compression efficiency; offset conventions (`length-minMatchLen`) must stay consistent.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/literalcodec.go`
- **Purpose:** Literal byte entropy codec with context by state/match/literal state.
- **Important symbols/config:** `literalCodec.probs`, `init(lc,lp)`, `Encode/Decode`, LC/LP bounds (`maxLC=8`, `maxLP=4`).
- **Dependencies/integration:** Driven from `state.litState`, used in both encoder and decoder literal paths.
- **Risks/study notes:** Dual path (normal vs matched literal when `state>=7`) is nuanced and crucial for LZMA conformance.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/matchalgorithm.go`
- **Purpose:** Public enum/selector for matcher backend.
- **Important symbols/config:** `MatchAlgorithm` values `HashTable4`, `BinaryTree`, `verify()`, `new(dictCap)`.
- **Dependencies/integration:** Consumed by `WriterConfig`/`Writer2Config` validation and matcher construction.
- **Risks/study notes:** Unknown enum returns explicit error; default zero-value maps to `HashTable4`.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/operation.go`
- **Purpose:** Operation model shared by match finders, encoder, decoder.
- **Important symbols/config:** `operation` interface (`Len`), concrete `match{distance,n}` and `lit{b}`, `String` helpers.
- **Dependencies/integration:** Core data contract across `NextOp`, `writeOp`, `apply`.
- **Risks/study notes:** `match.distance` uses `int64` to include EOS pseudo-distance; semantic interpretation handled elsewhere.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/prob.go`
- **Purpose:** Adaptive binary probability primitive for range coding.
- **Important symbols/config:** `prob` type, `probInit`, `inc/dec`, `bound`, `Encode/Decode`.
- **Dependencies/integration:** Building block for all model codecs (`literal`, `length`, `tree`, state flags).
- **Risks/study notes:** Update rates (`movebits=5`) govern adaptation speed; small arithmetic errors would globally corrupt streams.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/properties.go`
- **Purpose:** LZMA properties (`LC/LP/PB`) validation and byte-code translation.
- **Important symbols/config:** `Properties`, `PropertiesForCode`, `verify`, `Code`, bounds (`maxPropertyCode`).
- **Dependencies/integration:** Used in headers and state initialization for both LZMA and LZMA2 reset chunks.
- **Risks/study notes:** Invalid property codes are hard-fail; `LC+LP` extra constraint is enforced by `Writer2Config` (LZMA2-specific).

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/rangecodec.go`
- **Purpose:** Core arithmetic range encoder/decoder for bit-level entropy coding.
- **Important symbols/config:** `rangeEncoder` (`low`, `nrange`, cache), `rangeDecoder` (`code`, `nrange`), `EncodeBit/DecodeBit`, `Direct*`, `shiftLow`, `possiblyAtEnd`.
- **Dependencies/integration:** Foundation for all higher-level codecs and stream read/write paths.
- **Risks/study notes:** Normalization and carry/cache handling are the most fragile logic; decoder validates first byte and initial code-range invariants.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/reader.go`
- **Purpose:** Public classic LZMA reader with header parsing and safety checks.
- **Important symbols/config:** `ReaderConfig{DictCap}`, `maxStreamSize`, `ErrDictSize`, `Header()`, `EOSMarker()`, `NewReader`.
- **Dependencies/integration:** Parses `Header`, allocates `decoderDict`, builds `state` + `decoder`.
- **Risks/study notes:** Security-hardening around malformed headers and large allocations is central; header may be valid-looking on non-LZMA data due to format limits.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/reader2.go`
- **Purpose:** Public LZMA2 chunk-stream reader (compressed and uncompressed chunks).
- **Important symbols/config:** `Reader2Config`, `Reader2.startChunk/Read`, `chunkState`, `uncompressedReader`.
- **Dependencies/integration:** Uses `header2` framing/state machine, shared `decoder`/`decoderDict`, `ByteReader`, `io.LimitReader`.
- **Risks/study notes:** Chunk transition/reset handling is subtle; persistent `r.err` turns reader terminal after first hard error.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/state.go`
- **Purpose:** Unified LZMA coding state (probability models + FSM + reps).
- **Important symbols/config:** `state` struct, `Reset`, `newState`, `updateState*`, `states(dictHead)`, `litState`.
- **Dependencies/integration:** Referenced by both encoder and decoder; owns codecs (`literal/length/dist`) and rep distances.
- **Risks/study notes:** Symmetry between encode/decode state evolution is mandatory; `PB` controls pos-state mask and model selection granularity.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/treecodecs.go`
- **Purpose:** Tree-structured probability codecs for fixed-width integers (normal and reverse bit order).
- **Important symbols/config:** `treeCodec`, `treeReverseCodec`, `probTree`, `make*`, `Encode/Decode`, `Bits`.
- **Dependencies/integration:** Used by length and distance codecs; backed by `prob` + `range` coder.
- **Risks/study notes:** Bit-order differences (`MSB-first` vs `LSB-first`) are intentional; mixing them would break decoding.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/writer.go`
- **Purpose:** Public classic LZMA writer with header emission and stream finalization.
- **Important symbols/config:** `WriterConfig` (properties/dict/buffer/matcher/size/EOS), `Verify`, `NewWriter`, `Write`, `Close`.
- **Dependencies/integration:** Builds matcher + `encoderDict` + `encoder`; writes `Header` bytes first.
- **Risks/study notes:** Size-limited mode enforces exact uncompressed size on close; EOS marker requirements differ by `SizeInHeader`.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzma/writer2.go`
- **Purpose:** Public LZMA2 writer with chunking, optional uncompressed fallback, and EOS chunk.
- **Important symbols/config:** `Writer2Config`, `Writer2.flushChunk/writeChunk`, limits (`maxCompressed`, `maxUncompressed`), chunk type/state transitions.
- **Dependencies/integration:** Uses `encoder`, `encoderDict`, `chunkHeader`/`chunkState`, `LimitedByteWriter` into internal chunk buffer.
- **Risks/study notes:** Compression-vs-uncompressed chunk decision (`u < c`) can impact ratio/speed; close path currently returns `nil` on flush error (`if err := w.Flush(); err != nil { return nil }`) which is a likely bug worth deeper review.

