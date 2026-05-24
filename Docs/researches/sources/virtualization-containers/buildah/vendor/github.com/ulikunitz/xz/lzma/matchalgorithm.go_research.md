# Research: sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/matchalgorithm.go

Source group: `group-027851-c8af01087eee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/bintree.go`
- **Purpose:** Binary-tree matcher for LZMA encoder lookups; finds next `operation` (`lit` or `match`) from dictionary history.
- **Important symbols/config:** `binTree`, `node`, `null`, `wordLen=4`, `matchParams` (`check`, `nAccept`, `stopShorter`), `NextOp`.
- **Dependencies:** `encoderDict`, `buffer.matchLen`, `operation`/`match`/`lit`, `minDistance`, `maxMatchLen`.
- **Integration role:** One `matcher` implementation selected via `MatchAlgorithm.BinaryTree`; fed by `encoderDict.Discard`.
- **Risks:** Tree is not balanced; adversarial/structured data can degrade lookup performance. Correctness depends on careful ring-index/remove logic.
- **Study notes:** `NextOp` pipeline is: short distances -> key (`xval`) neighborhood in tree -> successor/predecessor walk with early pruning.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/bitops.go`
- **Purpose:** Bit-twiddling helper (`nlz32`) used in distance slot math.
- **Important symbols/config:** `ntz32Const`, `ntz32Table`, `nlz32`.
- **Dependencies:** Consumed by `distcodec.go`, `hashtable.go`.
- **Integration role:** Keeps hot-path math branch-light and allocation-free.
- **Risks:** De Bruijn tricks are compact but non-obvious; easy to break if constants change.
- **Study notes:** `nlz32` smears MSB rightward then reuses trailing-zero table trick.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/breader.go`
- **Purpose:** Adapts `io.Reader` to `io.ByteReader`.
- **Important symbols/config:** `ByteReader`, `breader.ReadByte`.
- **Dependencies:** `io`; used by range decoder initialization.
- **Integration role:** Prevents over-reading when byte-granular decode is needed.
- **Risks:** If underlying reader returns `(0,nil)`, this wraps it as error `"no data"`.
- **Study notes:** Minimal wrapper with 1-byte scratch buffer.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/buffer.go`
- **Purpose:** Core circular byte buffer abstraction for both encoder and decoder dictionaries.
- **Important symbols/config:** `buffer{data,front,rear}`, `ErrNoSpace`, `Read/Peek/Write/Discard`, `matchLen`.
- **Dependencies:** Internal only; relied on heavily by dict types.
- **Integration role:** Shared primitive for streaming, copy-back references, and match checking.
- **Risks:** Off-by-one/full-vs-empty invariants are subtle; `Cap()` is `len(data)-1` by design.
- **Study notes:** `matchLen` handles wraparound explicitly and is performance critical.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/bytewriter.go`
- **Purpose:** Byte-writer limiter used by range encoder to enforce output ceilings.
- **Important symbols/config:** `LimitedByteWriter`, `ErrLimit`, `N` remaining bytes.
- **Dependencies:** `io.ByteWriter`; consumed by `rangeEncoder`.
- **Integration role:** Enables bounded chunk encoding (notably LZMA2 chunk limits).
- **Risks:** Caller must keep `N` accurate across reuse/reopen cycles.
- **Study notes:** Decrements `N` only on successful underlying write.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/decoder.go`
- **Purpose:** Raw LZMA operation decoder (no container/header parsing).
- **Important symbols/config:** `decoder`, `readOp`, `decodeLiteral`, `decompress`, `errEOS`, `errSize`, `errDataAfterEOS`.
- **Dependencies:** `decoderDict`, `state`, `rangeDecoder`, codecs (`len`, `dist`, literal).
- **Integration role:** Engine used by classic `Reader` and compressed-chunk path in `Reader2`.
- **Risks:** State/rep updates must stay exactly spec-aligned; malformed streams can trigger size/EOS edge paths.
- **Study notes:** `decompress` enforces both EOS semantics and declared size consistency.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/decoderdict.go`
- **Purpose:** Decoder-side dictionary with history and read buffer semantics.
- **Important symbols/config:** `decoderDict{buf,head}`, `writeMatch`, `byteAt`, `dictLen`.
- **Dependencies:** `buffer`, `ErrNoSpace`.
- **Integration role:** Stores decoded literals/matches and serves bytes to caller via `Read`.
- **Risks:** `writeMatch` copy loop depends on careful overlap handling; range checks guard invalid distances/lengths.
- **Study notes:** `Reset` clears logical head but preserves buffered readable bytes.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/directcodec.go`
- **Purpose:** Fixed-bit direct coder for high distance bits.
- **Important symbols/config:** `directCodec` (`Bits`, `Encode`, `Decode`).
- **Dependencies:** `rangeEncoder.DirectEncodeBit`, `rangeDecoder.DirectDecodeBit`.
- **Integration role:** Used by `distCodec` for large position slots.
- **Risks:** Bit-count must stay within `[1,32]` by construction.
- **Study notes:** MSB-first coding for deterministic slot reconstruction.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/distcodec.go`
- **Purpose:** LZMA match-distance entropy coding/decoding.
- **Important symbols/config:** distance constants (`minDistance`, `maxDistance`, slot ranges), `distCodec` trees, `lenState`.
- **Dependencies:** `treeCodec`, `treeReverseCodec`, `directCodec`, `nlz32`.
- **Integration role:** Called from encoder/decoder match paths.
- **Risks:** Slot math and EOS (`0xffffffff` offset) handling are correctness-critical.
- **Study notes:** Three regimes: tiny slots direct, middle slots reverse trees, large slots direct+align.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/encoder.go`
- **Purpose:** Raw LZMA operation encoder.
- **Important symbols/config:** `encoder`, `compress`, `writeLiteral`, `writeMatch`, `eosMatch`, `opLenMargin`.
- **Dependencies:** `encoderDict`, `state`, `rangeEncoder`, matcher output `operation`.
- **Integration role:** Back-end for classic writer and LZMA2 writer chunk compression.
- **Risks:** Margin/limit accounting (`ErrLimit`) impacts stream closability; rep-state mutation must mirror decoder.
- **Study notes:** `compress(all)` drains buffer; otherwise leaves lookahead (`maxMatchLen-1`) for better matching.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/encoderdict.go`
- **Purpose:** Encoder dictionary + lookahead buffer; feeds matcher and tracks position.
- **Important symbols/config:** `encoderDict`, `matcher` interface, `Discard`, `Available`, `ByteAt`, `CopyN`.
- **Dependencies:** `buffer`, `matcher` implementations (`hashTable`/`binTree`).
- **Integration role:** Central staging area between input writes and operation selection.
- **Risks:** `Discard` assumes `n <= MaxMatchLen`; mismatch would panic.
- **Study notes:** `head` advances only when bytes are discarded (i.e., committed to compressed stream).

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/fox.lzma`
- **Purpose:** Binary fixture/sample LZMA payload.
- **Important symbols/config:** Not source code; likely used by tests/examples elsewhere.
- **Dependencies:** N/A in this snippet.
- **Integration role:** Provides known compressed bytes for decode validation/regression.
- **Risks:** Opaque binary in vendor tree; hard to audit without context.
- **Study notes:** Treat as test artifact, not runtime logic.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/hashtable.go`
- **Purpose:** Hash-chain matcher implementation for encoder.
- **Important symbols/config:** `hashTable`, `maxMatches=16`, `shortDists=8`, table exponent bounds, `newRoller`.
- **Dependencies:** `encoderDict`, internal `hash.Roller` (`github.com/ulikunitz/xz/internal/hash`).
- **Integration role:** Default/faster match finder (`MatchAlgorithm.HashTable4`).
- **Risks:** Potential match quality tradeoff due to bounded candidates; chain delta truncation may miss older matches.
- **Study notes:** Always seeds short distances 1..8, then appends hashed candidates and validates via `matchLen`.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/header.go`
- **Purpose:** Classic `.lzma` 13-byte header encoding/decoding and validation helpers.
- **Important symbols/config:** `Header{Properties,DictSize,Size}`, `HeaderLen=13`, `noHeaderSize`.
- **Dependencies:** `Properties`, `Min/MaxDictCap`.
- **Integration role:** Used by `Writer`/`Reader` container layer.
- **Risks:** `ValidHeader` is intentionally permissive/non-authoritative per comments.
- **Study notes:** Size `-1` maps to `0xffffffffffffffff` sentinel.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/header2.go`
- **Purpose:** LZMA2 chunk header model, parse/serialize logic, chunk-state transitions, dict-cap code conversions.
- **Important symbols/config:** `chunkType`, `chunkHeader`, `chunkState.next`, `DecodeDictCap`/`EncodeDictCap`, size limits.
- **Dependencies:** `Properties`, `io`.
- **Integration role:** Protocol layer for `Reader2`/`Writer2`.
- **Risks:** State-machine mistakes break interoperability; header-byte interpretation must align exactly with spec.
- **Study notes:** Distinguishes compressed/uncompressed chunk families and reset semantics.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/lengthcodec.go`
- **Purpose:** Entropy coding for match lengths.
- **Important symbols/config:** `minMatchLen=2`, `maxMatchLen=273`, `lengthCodec` with `low/mid/high` trees and `choice` probs.
- **Dependencies:** `treeCodec`, `rangeEncoder/Decoder`.
- **Integration role:** Used for both normal match lengths and rep lengths.
- **Risks:** `posState` indexing depends on external PB-derived mask.
- **Study notes:** Offset form (`length-minMatchLen`) with 3 buckets: `<8`, `<16`, `>=16`.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/literalcodec.go`
- **Purpose:** Contextual literal coder (with optional match-byte context in high states).
- **Important symbols/config:** `literalCodec.probs`, `init(lc,lp)`, `Encode`/`Decode`, `min/max LC/LP`.
- **Dependencies:** `state` (`litState`, `state>=7`), range coder.
- **Integration role:** Handles literal symbols in both encode/decode paths.
- **Risks:** Probability table sizing depends on `(lc+lp)`; wrong params would corrupt bitstream compatibility.
- **Study notes:** Uses separate 0x300-prob blocks per literal state.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/matchalgorithm.go`
- **Purpose:** Public enum and factory for matcher selection.
- **Important symbols/config:** `MatchAlgorithm` (`HashTable4`, `BinaryTree`), `verify`, `new`.
- **Dependencies:** `newHashTable`, `newBinTree`.
- **Integration role:** Wiring point in writer configs.
- **Risks:** Unknown value yields explicit error.
- **Study notes:** Keeps matcher choice pluggable without changing encoder core.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/operation.go`
- **Purpose:** Operation model shared by matcher/encoder/decoder.
- **Important symbols/config:** `operation` interface, `match{distance,n}`, `lit{b}`, `Len`, `String`.
- **Dependencies:** Used across encode/decode control flow.
- **Integration role:** Unifies “emit literal vs back-reference”.
- **Risks:** `match.distance` includes EOS pseudo-distance sentinel in some paths.
- **Study notes:** `String` helpers aid debugging/tracing.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/prob.go`
- **Purpose:** Adaptive binary probability primitive for range coding.
- **Important symbols/config:** `prob` type, `movebits=5`, `probbits=11`, `probInit`.
- **Dependencies:** `rangeEncoder`/`rangeDecoder`.
- **Integration role:** Fundamental model unit used by trees, literals, and state flags.
- **Risks:** Tiny arithmetic changes alter compression ratio and compatibility.
- **Study notes:** `inc/dec` are asymmetric EWMA-like updates.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/properties.go`
- **Purpose:** LZMA property triple (`LC/LP/PB`) validation and code-byte mapping.
- **Important symbols/config:** `Properties`, `PropertiesForCode`, `Code`, bounds (`maxPropertyCode`).
- **Dependencies:** Header/chunk handling and state initialization.
- **Integration role:** User-facing tuning and stream metadata contract.
- **Risks:** Invalid property codes rejected early.
- **Study notes:** Code packing formula: `(PB*5 + LP)*9 + LC`.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/rangecodec.go`
- **Purpose:** Core arithmetic/range coder implementation.
- **Important symbols/config:** `rangeEncoder`, `rangeDecoder`, `EncodeBit/DecodeBit`, `Direct*Bit`, `shiftLow`.
- **Dependencies:** `LimitedByteWriter`, `io.ByteReader`.
- **Integration role:** Lowest-level entropy engine backing all codecs.
- **Risks:** Overflow/cache handling is delicate; first decoder byte must be zero, else stream invalid.
- **Study notes:** `Available()` reserves bytes needed for finalization (`cacheLen+4`).

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/reader.go`
- **Purpose:** Classic `.lzma` container reader with header parsing and security bounds.
- **Important symbols/config:** `ReaderConfig.DictCap`, `ErrDictSize`, `maxStreamSize=1<<50`, `Header()`, `EOSMarker()`.
- **Dependencies:** `Header`, `decoder`, `decoderDict`, `ByteReader`.
- **Integration role:** Public high-level API for classic LZMA decode.
- **Risks:** Header has no magic marker (documented); mitigations cap dictionary/stream size but defaults may still be large for constrained hosts.
- **Study notes:** Keeps original header (`headerOrig`) and may clamp runtime dict size versus declared values.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/reader2.go`
- **Purpose:** LZMA2 chunk-sequence reader with reset/state handling.
- **Important symbols/config:** `Reader2`, `startChunk`, `chunkState`, `uncompressedReader`.
- **Dependencies:** `header2` chunk parsing/state machine, `decoder`, `decoderDict`, `xlog`.
- **Integration role:** Public high-level API for LZMA2 decoding.
- **Risks:** Chunk/state transition correctness is critical; malformed chunk sequences surface as state/header errors.
- **Study notes:** Reuses decoder/dict across chunks and applies resets based on chunk type.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/state.go`
- **Purpose:** Encodes full LZMA adaptive state (rep distances, prob tables, finite-state transitions).
- **Important symbols/config:** `state` struct, `Reset`, transition methods (`updateState*`), `litState`, `states`.
- **Dependencies:** `Properties`, codecs (`literal`, `length`, `dist`), probability init.
- **Integration role:** Shared mutable model for both encoder and decoder.
- **Risks:** Any transition mismatch between encode/decode causes stream divergence.
- **Study notes:** `posBitMask` derives from `PB`; `litState` mixes previous byte and position bits.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/treecodecs.go`
- **Purpose:** Bit-tree codecs (normal and reverse) built on probability trees.
- **Important symbols/config:** `treeCodec`, `treeReverseCodec`, `probTree`, `makeProbTree`.
- **Dependencies:** `prob`, range coder.
- **Integration role:** Building block for length and distance subcoders.
- **Risks:** Bit-order differences (`treeCodec` MSB-first vs reverse LSB-first) are easy to misuse.
- **Study notes:** `probTree` allocates `1<<bits` probs initialized to `probInit`.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/writer.go`
- **Purpose:** Classic `.lzma` container writer.
- **Important symbols/config:** `WriterConfig` defaults/validation, `SizeInHeader`, `EOSMarker`, `NewWriter`, `Close`.
- **Dependencies:** `Header`, `encoder`, matcher factory, `bufio`.
- **Integration role:** Public high-level API for classic LZMA encode.
- **Risks:** If fixed `Size` is set, writes can truncate with `ErrNoSpace`; `Close` enforces exact size match.
- **Study notes:** Header emitted up front; compression runs incrementally via encoder dictionary buffering.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/lzma/writer2.go`
- **Purpose:** LZMA2 writer with chunk buffering, compression decision, and EOS chunk emission.
- **Important symbols/config:** `Writer2`, `flushChunk`, `writeChunk`, chunk-size caps (`maxCompressed`, `maxUncompressed`).
- **Dependencies:** `encoder`, `chunkHeader/chunkState`, `LimitedByteWriter`, `bytes.Buffer`.
- **Integration role:** Public high-level API for LZMA2 encode.
- **Risks:** `Close()` currently returns `nil` when `Flush()` errors (`if err := w.Flush(); err != nil { return nil }`), which can hide failures.
- **Study notes:** Chooses compressed vs uncompressed chunk per chunk-size overhead comparison and preserves/reset state across chunks.

