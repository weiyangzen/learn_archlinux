# Research: sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/matchalgorithm.go

Source group: `group-035512-43b46d69fd96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/bintree.go`
- **Purpose:** Implements `BinaryTree` matcher backend for LZMA encoding; stores rolling 4-byte keys in a BST over a ring of node slots to find match candidates.
- **Important symbols/config:** `binTree`, `node`, `wordLen=4`, `null`, `newBinTree(capacity)`, `WriteByte`, `NextOp`, `matchParams`, traversal helpers (`pred/succ/search`), `xval`.
- **Dependencies:** `encoderDict` buffer APIs (`Peek`, `matchLen`, raw `buf` access), `match`/`lit` operation types, LZMA constants (`maxMatchLen`, `minDistance`).
- **Integration role:** Plugged via `MatchAlgorithm.BinaryTree`; called by `encoder.compress()` through `matcher.NextOp`.
- **Risks:** Unbalanced BST can degrade lookup performance; correctness is sensitive in `remove()` rewiring and ring overwrite handling; `NextOp` panics if lookahead buffer unexpectedly empty.
- **Study notes:** Candidate selection is two-phase: quick short-distance probes, then BST-bracketed successor/predecessor scans with bounded checks (`check=32`).

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/bitops.go`
- **Purpose:** Bit utility primitives for leading-zero counting.
- **Important symbols/config:** `nlz32`, de Bruijn constants/table (`ntz32Const`, `ntz32Table`).
- **Dependencies:** Used by distance/hash sizing logic (`distcodec`, `hashTableExponent`).
- **Integration role:** Enables fast position-slot computation without `math/bits`.
- **Risks:** Low-level arithmetic assumptions; errors here would corrupt distance coding.
- **Study notes:** `ntz32` is commented out; only `nlz32` currently active.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/breader.go`
- **Purpose:** Adapts generic `io.Reader` to `io.ByteReader`.
- **Important symbols/config:** `breader`, `ByteReader`, `ReadByte`.
- **Dependencies:** `rangeDecoder` requires `io.ByteReader`.
- **Integration role:** Used when creating decoders from stream readers.
- **Risks:** If underlying `Read` returns `(0,nil)`, returns synthetic error; behavior differs from strict EOF-only readers.
- **Study notes:** Single-byte scratch buffer avoids per-call allocation.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/buffer.go`
- **Purpose:** Core circular byte buffer used by encoder/decoder dictionaries.
- **Important symbols/config:** `buffer`, `Cap/Buffered/Available`, `Read/Peek/Write/WriteByte/Discard`, `ErrNoSpace`, `matchLen`.
- **Dependencies:** Used by `encoderDict`, `decoderDict`, matcher internals.
- **Integration role:** Provides dictionary window semantics and byte-history matching.
- **Risks:** Wrap-around index arithmetic (`addIndex`) is critical; off-by-one full/empty invariants are easy failure points.
- **Study notes:** Capacity is `len(data)-1` to disambiguate full vs empty.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/bytewriter.go`
- **Purpose:** Byte-writer wrapper with hard byte budget.
- **Important symbols/config:** `LimitedByteWriter`, `ErrLimit`, `WriteByte`.
- **Dependencies:** Used by `rangeEncoder` and LZMA2 chunk staging.
- **Integration role:** Enforces output limits for chunk sizing and bounded streams.
- **Risks:** Budget bookkeeping (`N`) must stay consistent on upstream write errors.
- **Study notes:** Decrements `N` only on successful write.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/decoder.go`
- **Purpose:** Raw (headerless) LZMA operation decoder.
- **Important symbols/config:** `decoder`, `newDecoder`, `readOp`, `decodeLiteral`, `decompress`, `apply`, `errEOS`, `errDataAfterEOS`, `errSize`.
- **Dependencies:** `rangeDecoder`, `state` probability models, `decoderDict`.
- **Integration role:** Engine behind classic `Reader` and compressed chunks in `Reader2`.
- **Risks:** EOS/size validation paths are subtle; malformed streams can trigger `io.ErrUnexpectedEOF` or size mismatch logic.
- **Study notes:** Decodes op-by-op (literal/match/rep variants), applies to dictionary, then serves output via dict reads.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/decoderdict.go`
- **Purpose:** Decoder dictionary with circular history and readable output buffer.
- **Important symbols/config:** `decoderDict`, `newDecoderDict`, `writeMatch`, `byteAt`, `dictLen`, `head`.
- **Dependencies:** Wraps `buffer`; used by `decoder` and `Reader2` uncompressed path.
- **Integration role:** Stores decoded bytes, supports match copy-back and downstream reads.
- **Risks:** `writeMatch` overlap-copy logic is correctness-critical; invalid distance/length rejected.
- **Study notes:** `Reset` keeps buffered unread output intact but resets logical head.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/directcodec.go`
- **Purpose:** Fixed-bit direct coding/decoding (no adaptive model).
- **Important symbols/config:** `directCodec`, `Encode`, `Decode`, `Bits`.
- **Dependencies:** `rangeEncoder.DirectEncodeBit`, `rangeDecoder.DirectDecodeBit`.
- **Integration role:** Used in high-distance branches of `distCodec`.
- **Risks:** Bit-order must match spec (MSB-first).
- **Study notes:** Simple loop over configured bit count.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/distcodec.go`
- **Purpose:** Encodes/decodes match distance offsets including EOS marker offset.
- **Important symbols/config:** distance constants (`minDistance`, `maxDistance`), slot constants (`startPosModel`, `endPosModel`, `alignBits`), `distCodec.Encode/Decode`.
- **Dependencies:** `treeCodec`, `treeReverseCodec`, `directCodec`, `nlz32`.
- **Integration role:** Invoked from encoder/decoder match paths.
- **Risks:** Slot/bits math errors would silently desynchronize streams; EOS value shares max offset space.
- **Study notes:** Three regimes: tiny distances direct slot, medium with per-slot trees, large with direct bits + align tree.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/encoder.go`
- **Purpose:** Raw LZMA encoder from dictionary operations to range-coded stream.
- **Important symbols/config:** `encoder`, `newEncoder`, `compress`, `writeOp`, `writeLiteral`, `writeMatch`, `eosMatch`, `opLenMargin`.
- **Dependencies:** `encoderDict` + matcher output, `state`, `rangeEncoder`.
- **Integration role:** Core engine used by classic writer and LZMA2 chunk writer.
- **Risks:** Size-limit interactions (`ErrLimit`) and required closing margin are subtle; rep-distance state transitions must mirror decoder exactly.
- **Study notes:** Pulls `NextOp` from matcher, writes op, then discards consumed bytes from dict.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/encoderdict.go`
- **Purpose:** Encoder-side dictionary plus lookahead buffer and matcher feed.
- **Important symbols/config:** `encoderDict`, `newEncoderDict`, `Discard`, `Len/DictLen/Available`, `ByteAt`, `CopyN`.
- **Dependencies:** `buffer`, `matcher` interface (`Write`, `NextOp`, `SetDict`).
- **Integration role:** Bridge between raw input buffering and match-finder state updates.
- **Risks:** `Discard` assumes `n<=MaxMatchLen` and panics on under-read; correctness ties matcher history to consumed bytes.
- **Study notes:** Matcher only advances when bytes are discarded (committed), not on raw writes.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/fox.lzma`
- **Purpose:** Binary sample asset (`.lzma` payload), likely for tests/examples.
- **Important symbols/config:** Not source code; opaque compressed bytes.
- **Dependencies:** Consumed externally by tests or fixtures (not visible in this item).
- **Integration role:** Regression/reference compressed stream.
- **Risks:** None in runtime code; fixture drift can break tests if expected output changes.
- **Study notes:** Treat as immutable test data.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/hashtable.go`
- **Purpose:** Hash-chain matcher (`HashTable4`) for fast candidate distance retrieval.
- **Important symbols/config:** `hashTable`, `maxMatches=16`, `shortDists=8`, `newHashTable`, `Matches`, `NextOp`, rolling hash (`newRoller`).
- **Dependencies:** `internal/hash` roller, `encoderDict`/`buffer`, `nlz32`.
- **Integration role:** Alternate `matcher` implementation selected by `MatchAlgorithm`.
- **Risks:** Match quality vs speed tradeoff; bounded candidates may miss optimal matches; ring delta bookkeeping sensitive.
- **Study notes:** Always seeds short distances 1..8, then hash candidates; uses one-byte precheck before full `matchLen`.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/header.go`
- **Purpose:** Classic `.lzma` 13-byte header encode/decode and validation helpers.
- **Important symbols/config:** `Header{Properties,DictSize,Size}`, `HeaderLen`, `marshalBinary`, `unmarshalBinary`, `ValidHeader`, endianness helpers.
- **Dependencies:** `Properties` codec/validation, dict size bounds (`MaxDictCap`).
- **Integration role:** Used by classic `Reader` and `Writer`.
- **Risks:** `ValidHeader` comments note real-world headers may violate constraints; strict checks can reject valid-in-practice files.
- **Study notes:** Unknown size encoded as `0xFFFF...` (`noHeaderSize`).

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/header2.go`
- **Purpose:** LZMA2 chunk header formats, chunk-state machine, dict-capacity code mapping.
- **Important symbols/config:** `chunkType` enum (`cEOS/cU/cL/...`), `chunkHeader` marshal/unmarshal, `chunkState.next`, `EncodeDictCap/DecodeDictCap`, chunk size limits.
- **Dependencies:** `Properties`, IO helpers, used by `Reader2`/`Writer2`.
- **Integration role:** Governs legal chunk transitions and per-chunk metadata parsing/emission.
- **Risks:** State-machine violations surface as `errChunkType`; incorrect header bits break interoperability.
- **Study notes:** Encoded uncompressed/compressed sizes are stored as `size-1` fields.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/lengthcodec.go`
- **Purpose:** Encodes match length offsets with low/mid/high probability trees.
- **Important symbols/config:** `minMatchLen=2`, `maxMatchLen=273`, `lengthCodec{choice,low,mid,high}`, `Encode/Decode`.
- **Dependencies:** `treeCodec`, `prob`, range coder.
- **Integration role:** Used for both normal match lengths and rep lengths.
- **Risks:** Range checks on length offset are strict; encoder/decoder branch symmetry is mandatory.
- **Study notes:** Position state (`posState`) selects low/mid trees.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/literalcodec.go`
- **Purpose:** Context-model literal byte codec (with optional match-byte guided path).
- **Important symbols/config:** `literalCodec.probs`, `init(lc,lp)`, `Encode/Decode`, LC/LP bounds.
- **Dependencies:** `state` (`litState`, main state), range coder, `prob`.
- **Integration role:** Handles literal ops during compression/decompression.
- **Risks:** Large probability table size scales with `lc+lp`; wrong context indexing desyncs streams.
- **Study notes:** Uses 0x300 probs per literal state; high half used for match-conditioned decoding.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/matchalgorithm.go`
- **Purpose:** Selects and validates matcher strategy.
- **Important symbols/config:** `MatchAlgorithm` enum (`HashTable4`, `BinaryTree`), `verify`, `new`.
- **Dependencies:** constructor calls `newHashTable`/`newBinTree`.
- **Integration role:** Writer config surface for speed/compression tradeoff.
- **Risks:** Unsupported value returns explicit error.
- **Study notes:** String mapping used for diagnostics/config readability.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/operation.go`
- **Purpose:** Common operation model for encode/decode pipeline.
- **Important symbols/config:** `operation` interface, `match{distance,n}`, `lit{b}`, `Len`, `String`.
- **Dependencies:** Consumed by matcher, encoder, decoder.
- **Integration role:** Unifies literal and back-reference actions.
- **Risks:** `match.distance` includes EOS pseudo-distance support; misuse can panic in encoder checks.
- **Study notes:** Debug `String` helpers provide compact op traces.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/prob.go`
- **Purpose:** Adaptive binary probability primitive for range coding.
- **Important symbols/config:** `prob`, `probInit`, `inc/dec`, `bound`, `Encode/Decode`.
- **Dependencies:** `rangeEncoder`/`rangeDecoder`.
- **Integration role:** Foundation for all modeled bits (match flags, trees, literals, lengths).
- **Risks:** Parameter constants (`movebits`, `probbits`) define adaptation dynamics globally.
- **Study notes:** `prob` is mutable state shared across coding contexts.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/properties.go`
- **Purpose:** Encodes/validates LZMA properties triplet `(LC, LP, PB)`.
- **Important symbols/config:** `Properties`, `PropertiesForCode`, `Code`, `verify`, bounds (`maxLC/maxLP/maxPB`).
- **Dependencies:** Header/chunk handling, state initialization.
- **Integration role:** Controls literal context and position modeling behavior.
- **Risks:** Invalid settings rejected early; mismatched properties between encoder/decoder are fatal.
- **Study notes:** Property code packing is `(PB*5+LP)*9+LC`.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/rangecodec.go`
- **Purpose:** Core arithmetic range encoder/decoder for bitwise coding.
- **Important symbols/config:** `rangeEncoder` (`low`, `nrange`, cache), `rangeDecoder` (`code`, `nrange`), `EncodeBit/DirectEncodeBit`, `DecodeBit/DirectDecodeBit`, `shiftLow`.
- **Dependencies:** Uses `LimitedByteWriter`, `prob`, `io.ByteReader`.
- **Integration role:** Lowest-level bitstream engine for all codecs.
- **Risks:** Very sensitive normalization/carry logic; `newRangeDecoder` enforces first-byte-zero invariant and may reject malformed streams.
- **Study notes:** Encoder `Available()` reserves bytes needed for final flush.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/reader.go`
- **Purpose:** Public classic LZMA stream reader with header parsing and safety checks.
- **Important symbols/config:** `ReaderConfig{DictCap}`, `Reader`, `NewReader`, `Header()`, `EOSMarker()`, `ErrDictSize`, `maxStreamSize`.
- **Dependencies:** `Header` parsing, `newState`, `newDecoderDict`, `newDecoder`, `ByteReader`.
- **Integration role:** Main API for `.lzma` decoding.
- **Risks:** Format lacks magic; mitigations cap dict allocation and stream size but malformed prefix data can still cause parse confusion.
- **Study notes:** Stores both original header and adjusted effective header (`headerOrig` vs `header`).

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/reader2.go`
- **Purpose:** Public LZMA2 chunk-sequence reader.
- **Important symbols/config:** `Reader2Config`, `Reader2`, `startChunk`, `Read`, `EOS`, `uncompressedReader`.
- **Dependencies:** `chunkHeader`/`chunkState`, `decoder`, `decoderDict`, `ByteReader`, `xlog`.
- **Integration role:** Handles mixed compressed/uncompressed chunks, resets, and EOS chunk.
- **Risks:** Invalid chunk transition/order fails fast; truncated chunk bodies become `io.ErrUnexpectedEOF`.
- **Study notes:** Reuses decoder/state across chunks according to chunk type reset semantics.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/state.go`
- **Purpose:** Encapsulates full adaptive model state and FSM transitions.
- **Important symbols/config:** `state` struct (`rep`, `isMatch`, `isRep*`, codecs), `Reset`, `states`, `litState`, `updateState*`.
- **Dependencies:** `Properties`, literal/length/dist codecs.
- **Integration role:** Shared logic ensuring encoder/decoder evolve identically.
- **Risks:** Any transition mismatch causes immediate stream divergence.
- **Study notes:** `posBitMask` derived from `PB` controls pos-state granularity.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/treecodecs.go`
- **Purpose:** Bit-tree codecs for fixed-width modeled integers.
- **Important symbols/config:** `treeCodec`, `treeReverseCodec`, `probTree`, constructors `makeTreeCodec/makeTreeReverseCodec`.
- **Dependencies:** `prob`, range coder.
- **Integration role:** Used heavily in distance and length subcodecs.
- **Risks:** Bit order (normal vs reverse) must match format spec usage site.
- **Study notes:** `probTree` allocates `2^bits` probabilities with `probInit`.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/writer.go`
- **Purpose:** Public classic LZMA writer with header emission.
- **Important symbols/config:** `WriterConfig`, defaults/validation, `NewWriter`, `Write`, `Close`, dict bounds (`MinDictCap/MaxDictCap`).
- **Dependencies:** `Header`, `state`, matcher creation, `newEncoderDict`, `newEncoder`.
- **Integration role:** Main API for producing `.lzma` streams.
- **Risks:** Size-constrained mode requires exact byte count; mismatch returns `errSize`; matcher must be explicitly valid.
- **Study notes:** If no explicit size, config forces EOS marker for decodability.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/lzma/writer2.go`
- **Purpose:** Public LZMA2 writer with chunking and adaptive chunk-type transitions.
- **Important symbols/config:** `Writer2Config`, `Writer2`, `flushChunk`, `writeChunk`, `writeCompressedChunk`, `writeUncompressedChunk`, `Close`.
- **Dependencies:** `encoder`, `encoderDict`, `LimitedByteWriter`, `chunkHeader/chunkState`.
- **Integration role:** Produces LZMA2 chunk streams with automatic compressed-vs-uncompressed choice per chunk.
- **Risks:** `Close` currently returns `nil` when `Flush` fails (`return nil` bug pattern); chunk size/accounting limits must hold (`maxCompressed`, `maxUncompressed`).
- **Study notes:** Maintains rolling encoder state snapshots between chunks; writes single-byte EOS chunk (`0x00`) on close.

