# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/conn/aes128gcmrekey.go

Source group: `group-034416-b467fea0c540`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `aeadrekey.go`
**Purpose**
- Implements `rekeyAEAD`, an AEAD wrapper for AES-GCM that derives per-window AES keys from nonce bytes and XOR-masks nonces before GCM use.

**Important symbols/configuration**
- `newRekeyAEAD(key []byte)`: requires 44-byte key material (`32-byte kdfKey + 12-byte nonceMask`), else `KeySizeError`.
- `rekeyIfRequired(nonce)`: rekeys when `nonce[2:8]` changes (`kdfCounterOffset=2`, `kdfCounterLen=6`).
- `hkdfExpand(key, info)`: HMAC-SHA256 based HKDF-expand-like step, truncates to `aeadKeyLen=16`.
- `maskNonce(dst, nonce, mask)`: XOR via little-endian `uint64+uint32` split.

**Dependencies**
- Go crypto (`aes`, `cipher`, `hmac`, `sha256`), `encoding/binary`, constants from `aes128gcmrekey.go`.

**Integration role**
- Backing primitive for `aes128gcmRekey` inbound/outbound AEADs; enables periodic key rotation tied to sequence/nonce progression.

**Risks**
- `Seal` panics if rekeying fails; unlike `Open`, it does not return error.
- Assumes nonce length/layout correctness (slicing/indexing without explicit bounds checks in helpers).
- Not concurrency-safe; internal mutable state (`kdfCounter`, `gcmAEAD`, `nonceBuf`) is shared.

**Study notes**
- Rekey granularity is 6-byte window in nonce middle bytes, not per-message.
- Masking nonce plus rekeying reduces direct nonce/key reuse risk across long streams.

---

## `aes128gcm.go`
**Purpose**
- Provides non-rekeying ALTS record crypto using plain AES-128-GCM with monotonic 96-bit counters as nonces.

**Important symbols/configuration**
- `overflowLenAES128GCM = 5`: counter invalidates after `2^(5*8)` increments.
- `aes128gcm` with `inCounter`, `outCounter`, `aead`.
- `Encrypt`/`Decrypt` use counter bytes directly as GCM nonce; increments counter after success.
- `EncryptionOverhead() = GcmTagSize` (16 bytes).

**Dependencies**
- `crypto/aes`, `crypto/cipher`, `core.Side`, local `Counter`, `SliceForAppend`, `ErrAuth`.

**Integration role**
- One selectable ALTS record algorithm implementation behind `ALTSRecordCrypto`.

**Risks**
- Counter exhaustion invalidates channel for further operations.
- `Decrypt` maps all AEAD open failures to `ErrAuth`, losing detailed error diagnostics.
- Stateful and order-dependent; out-of-order use breaks decrypt progression.

**Study notes**
- Uses allocation-avoidant pattern (`SliceForAppend`, in-place copy/Seal) for throughput.

---

## `aes128gcmrekey.go`
**Purpose**
- ALTS record crypto variant using AES-128-GCM with nonce-driven rekeying (`rekeyAEAD`) for both directions.

**Important symbols/configuration**
- Rekey constants: `overflowLenAES128GCMRekey=8`, `nonceLen=12`, `aeadKeyLen=16`, `kdfKeyLen=32`, `kdfCounterOffset=2`, `kdfCounterLen=6`.
- `NewAES128GCMRekey`: builds separate `inAEAD` and `outAEAD` from same 44-byte key input.
- `Encrypt`/`Decrypt` logic mirrors non-rekey version but delegates AEAD ops to rekey wrapper.

**Dependencies**
- `crypto/cipher`, `core.Side`, local counter utilities, `newRekeyAEAD`, shared framing helpers/constants.

**Integration role**
- Higher-lifetime/expanded-counter ALTS record mode with periodic key derivation rather than fixed session AEAD key.

**Risks**
- Same ordering/statefulness constraints as base mode.
- Bad key length fails construction; no fallback logic here.
- Inherits panic behavior in `rekeyAEAD.Seal` path.

**Study notes**
- Overflow window expanded to 8 bytes, aligning with long-lived rekeying approach.

---

## `common.go`
**Purpose**
- Shared utilities/constants for framing and buffer management in ALTS record processing.

**Important symbols/configuration**
- `GcmTagSize = 16`.
- `ErrAuth`: canonical auth failure error.
- `SliceForAppend(in, n)`: append-with-capacity utility returning `head` and writable `tail`.
- `ParseFramedMsg(b, maxLen)`: parses `4-byte length + payload`; handles incomplete-frame buffering.
- `parseMessageLength`: little-endian uint32 length decode.

**Dependencies**
- `encoding/binary`, `errors`, `fmt`; `MsgLenFieldSize` from `record.go`.

**Integration role**
- Core parsing/allocation primitives used by `record.go` and crypto implementations.

**Risks**
- Parsing trusts framing format; malformed streams can trigger repeated buffering/work until limits reject.
- Caller must enforce max length correctly (done in `record.Read`).

**Study notes**
- `ParseFramedMsg` returns `(nil, remaining, nil)` for incomplete data, enabling incremental network reads.

---

## `counter.go`
**Purpose**
- Defines ALTS sequence counter abstraction: 96-bit little-endian nonce/counter with overflow invalidation.

**Important symbols/configuration**
- `Counter` fields: `value [12]byte`, `invalid`, `overflowLen`.
- `Value()`: returns current nonce bytes or `errInvalidCounter`.
- `Inc()`: increments low `overflowLen` bytes; marks invalid on wraparound.

**Dependencies**
- `errors` only.

**Integration role**
- Nonce source and replay/order boundary mechanism for both `aes128gcm` variants.

**Risks**
- Silent no-op increment when already invalid; caller only discovers via `Value()` failure later.
- Not thread-safe; shared use across goroutines would race/corrupt progression.

**Study notes**
- `overflowLen` is protocol-tunable safety bound rather than full 12-byte space usage.

---

## `record.go`
**Purpose**
- Implements ALTS secure `net.Conn` wrapper: frame parsing, encrypt-on-write, decrypt-on-read, protocol registry.

**Important symbols/configuration**
- Interfaces: `ALTSRecordCrypto`, factory type `ALTSRecordFunc`.
- Framing constants: `MsgLenFieldSize=4`, `msgTypeFieldSize=4`, `altsRecordMsgType=0x06`.
- Limits/buffers: `altsRecordLengthLimit=1MiB`, default record `4KiB`, max write buffer `512KiB`, initial read buffer `32.5KiB`.
- Global `protocols` map and pooled writer buffers via `mem.NewDirtyBinaryTieredBufferPool(...)`.
- `NewConn`: resolves protocol, instantiates crypto, computes payload limit (`defaultRecord - framing/encryption overhead`).

**Dependencies**
- `net.Conn`, `encoding/binary`, `math`, gRPC `core.Side`, gRPC `internal/mem`, local parsing/crypto interfaces.

**Integration role**
- Central ALTS record transport layer connecting handshake-selected crypto to stream I/O and framing semantics.

**Risks**
- `RegisterProtocol`/`protocols` map has no synchronization for concurrent registration.
- `Read` dynamically reallocates `protected` based on frame header; hostile peer can push toward max frame size frequently (bounded by 1MiB).
- `Write` partial-write error accounting approximates completed plaintext via frame count; edge cases with short/non-frame-aligned writes are subtle.
- Message type check only validates low byte (`msgType & 0xff`), intentionally permissive but worth auditing.

**Study notes**
- Read path has careful aliasing fix (`ciphertext[:0]`) to satisfy Go AEAD aliasing rules and avoid extra copies.
- Write path batches frames into pooled buffers for throughput and lower GC pressure.

---

## `utils.go`
**Purpose**
- Side-aware counter initialization and inspection helpers.

**Important symbols/configuration**
- `NewOutCounter(side, overflowLen)`: sets high bit on last byte for server-side outgoing counters.
- `NewInCounter(side, overflowLen)`: expects peer’s side marker (client expects server-bit-set incoming).
- `CounterFromValue(value, overflowLen)`: seed counter from external bytes.
- `CounterSide(c []byte)`: infers side from high bit of last counter byte.

**Dependencies**
- `core.Side` from ALTS internal package, local `Counter` layout (`counterLen=12`).

**Integration role**
- Encodes ALTS convention that server counters set top bit; ensures each direction starts from expected nonce domain.

**Risks**
- Functions assume `c`/`value` length adequacy; short inputs can panic or partially initialize.
- Side-marking convention is implicit; misconfiguration causes immediate decrypt/auth failures.

**Study notes**
- Directional counter initialization is key to nonce-space separation between client/server without exchanging explicit nonce prefixes.

