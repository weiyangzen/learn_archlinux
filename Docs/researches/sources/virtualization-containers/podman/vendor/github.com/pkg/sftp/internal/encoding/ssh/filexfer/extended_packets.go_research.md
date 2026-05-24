# Research: sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/internal/encoding/ssh/filexfer/extended_packets.go

Source group: `group-035446-c01781cef992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `attrs.go`
- **Purpose:** Implements SFTP `ATTRS`-family wire structs for v3-era drafts: `Attributes`, `ExtendedAttribute`, and `NameEntry`, plus binary marshal/unmarshal helpers.
- **Important symbols/config:** `AttrSize`, `AttrUIDGID`, `AttrPermissions`, `AttrACModTime`, `AttrExtended` bitmask flags govern field presence; `Len()` computes encoded size from flags.
- **Dependencies:** Relies on local `Buffer` encoder/decoder and `FileMode`; used by request/response packet types that carry attrs (`OPEN`, `SETSTAT`, `NAME`, `ATTRS`, etc.).
- **Integration role:** Core schema layer for file metadata exchange; convenience getters/setters maintain `Flags` coherence for encoders.
- **Risks:** If callers set fields without corresponding flag bits (or vice versa), wire output becomes semantically inconsistent; `XXX_UnmarshalByFlags` is explicitly an internal compatibility shim and easy to misuse; undefined fields remain stale unless caller treats flags strictly.
- **Study notes:** `AttrExtended` handling includes count + repeated entries; `NameEntry` is marked incompatible with SFTP v4+ longname semantics.

## `buffer.go`
- **Purpose:** Provides low-level SSH/SFTP binary codec (`Buffer`) with big-endian primitive/string encoding, packet header helpers, and safe error propagation.
- **Important symbols/config:** `ErrShortPacket`, `ErrLongPacket`; `StartPacket`/`Packet` framing; `Consume*` methods set sticky `Err`; aliasing vs copying split (`ConsumeByteSlice` vs `ConsumeByteSliceCopy`).
- **Dependencies:** Uses `encoding/binary`, `errors`; foundational dependency for all packet/attrs types.
- **Integration role:** Shared transport serialization core; nearly every marshaller/unmarshaller in this package routes through it.
- **Risks:** Alias-returning APIs can create lifetime bugs if buffer reused too early; `ConsumeCount` casts `uint32` to `int` (platform/size edge cases); `PutLength` assumes 32-bit length envelope.
- **Study notes:** Design favors reuse and low allocations, with explicit docs about ownership and reuse boundaries.

## `extended_packets.go`
- **Purpose:** Implements `SSH_FXP_EXTENDED` and `SSH_FXP_EXTENDED_REPLY` packets and extension-type registration/dispatch.
- **Important symbols/config:** `ExtendedData` interface alias, `ExtendedDataConstructor`, global registry with `sync.RWMutex`, `RegisterExtendedPacketType`, `newExtendedPacket`.
- **Dependencies:** `encoding` interfaces, local `Buffer`, `PacketType`.
- **Integration role:** Extension hook point for vendor/custom SFTP operations where payload type depends on extension string.
- **Risks:** Duplicate registration panics; global mutable registry can be order-sensitive in init flows; unknown extensions fall back to raw `Buffer`, pushing decode responsibility downstream.
- **Study notes:** Marshal path can return two-part packet (`header` + payload) to avoid copies for already-serialized extension data.

## `extensions.go`
- **Purpose:** Models version/feature negotiation extension key-value pairs (`ExtensionPair`) and wire encoding.
- **Important symbols/config:** `Name`, `Data`; fixed wire shape `string + string`.
- **Dependencies:** Local `Buffer`; consumed by `InitPacket`/`VersionPacket`.
- **Integration role:** Carries advertised/negotiated protocol capabilities during session setup.
- **Risks:** No validation of extension names or semantics; treats payload as opaque strings.
- **Study notes:** Backward-compatible with both older (`-02`) and later (`-13`) draft extension forms.

## `filexfer.go`
- **Purpose:** Defines package-level protocol abstractions: `PacketMarshaller`, `Packet`, packet composition utility, and default size constants.
- **Important symbols/config:** `MarshalPacket(reqid, b)` contract, `Type()`, `UnmarshalPacketBody`; `DefaultMaxPacketLength=34000`, `DefaultMaxDataLength=32768`.
- **Dependencies:** Interface-level dependency anchor used by all concrete packet structs.
- **Integration role:** Contract boundary between transport loop and concrete request/response packet implementations.
- **Risks:** Extended packets intentionally don’t fully fit generic `Packet` decoding model; callers must respect this split to avoid incorrect parsing.
- **Study notes:** Two-part encode API (`header`,`payload`) is a deliberate allocation/perf pattern across package.

## `fx.go`
- **Purpose:** Defines SFTP status/error code enum (`Status`) across multiple draft versions and maps to symbolic strings.
- **Important symbols/config:** `Status*` constants (v3 through v6-era additions), `Error()`, `Is(error)`, `String()`.
- **Dependencies:** `fmt`; interacts with `StatusPacket` error handling.
- **Integration role:** Canonical error taxonomy used in status responses and Go error matching.
- **Risks:** Unknown numeric codes stringify as `SSH_FX_UNKNOWN(n)`; cross-version meaning depends on negotiated server behavior.
- **Study notes:** `Status.Is` supports matching either raw `Status` or `*StatusPacket` for ergonomic `errors.Is` style checks.

## `fxp.go`
- **Purpose:** Defines packet type enum (`PacketType`), symbolic names, and request-packet factory (`newPacketFromType`).
- **Important symbols/config:** request/response/extended constant ranges; string mapping for diagnostics; `newPacketFromType` whitelist.
- **Dependencies:** `fmt`; depends on concrete packet structs defined in sibling files.
- **Integration role:** Central dispatch table for decoding incoming request bodies in `RequestPacket`.
- **Risks:** Factory currently supports core request set + `EXTENDED`; unsupported/new types return error and must be handled by caller.
- **Study notes:** Includes some later-draft request constants (`V6Link`, `V6Block`, `V6Unblock`) even if not factory-decoded yet.

## `handle_packets.go`
- **Purpose:** Implements handle-oriented request packet structs: `CLOSE`, `READ`, `WRITE`, `FSTAT`, `FSETSTAT`, `READDIR`.
- **Important symbols/config:** Each type provides `Type`, `MarshalPacket`, `UnmarshalPacketBody`; `WRITE` and `READ` carry offset/length; attrs embedded where needed.
- **Dependencies:** Local `Buffer`, `Attributes`, `PacketType`.
- **Integration role:** Core file-handle operation encoding/decoding for server request intake and client request emission.
- **Risks:** `WritePacket` uses copy-on-unmarshal to avoid aliasing, but callers may assume zero-copy; length fields are trusted from wire until `Buffer` bounds checks fail.
- **Study notes:** Marshal size preallocation consistently excludes payload body when returned separately (`WRITE` data path).

## `init_packets.go`
- **Purpose:** Implements special handshake packets `SSH_FXP_INIT` and `SSH_FXP_VERSION` as full binary packets (not generic request/response body packets).
- **Important symbols/config:** `Version` + repeated `Extensions`; explicit length prefix handling (`PutLength`).
- **Dependencies:** `ExtensionPair`, `Buffer`, `PacketType`.
- **Integration role:** Session bootstrap path before normal request-id based packet flow.
- **Risks:** `VersionPacket.UnmarshalBinary` returns `nil` instead of `buf.Err` at end, unlike `InitPacket` (possible inconsistency); extension parsing loops until buffer exhaustion.
- **Study notes:** Code assumes outer transport already consumed length/type when unmarshalling body bytes.

## `open_packets.go`
- **Purpose:** Implements `SSH_FXP_OPEN` and `SSH_FXP_OPENDIR` requests plus open flag constants.
- **Important symbols/config:** `FlagRead/Write/Append/Create/Truncate/Exclusive`; `OpenPacket` fields `Filename`, `PFlags`, `Attrs`.
- **Dependencies:** `Attributes`, `Buffer`, `PacketType`.
- **Integration role:** Entry point for obtaining handles for files/directories; feeds into handle-based operations in other packet files.
- **Risks:** `PFlags` is raw `uint32` (no type safety); invalid flag combinations are not validated here.
- **Study notes:** Attributes are serialized even for create/open variants where server semantics may ignore some bits.

## `packets.go`
- **Purpose:** Provides transport-level generic packet containers and stream readers: `RawPacket`, `RequestPacket`, `readPacket`, `ReadFrom`.
- **Important symbols/config:** `smallBufferSize=64`; length-prefixed read logic with min packet-size check; max-length enforcement for DoS resistance.
- **Dependencies:** `io`, `errors`, `Buffer`, packet factory in `fxp.go`.
- **Integration role:** Main decode/encode path for runtime I/O loops (client-side generic response handling via `RawPacket`, server-side request decoding via `RequestPacket`).
- **Risks:** Aliasing is intentional for perf and requires strict `Reset`/buffer-lifetime discipline; unknown request types fail early; `readPacket` error behavior depends on provided max length policy.
- **Study notes:** `RequestPacket` only auto-decodes request-type packets; response decoding remains explicit via concrete response types or `RawPacket`.

## `path_packets.go`
- **Purpose:** Implements path-oriented request packets: `LSTAT`, `SETSTAT`, `REMOVE`, `MKDIR`, `RMDIR`, `REALPATH`, `STAT`, `RENAME`, `READLINK`, `SYMLINK`.
- **Important symbols/config:** Uniform request struct pattern with `Type/Marshal/Unmarshal`; `SymlinkPacket` explicitly preserves OpenSSH historical argument reversal.
- **Dependencies:** `Attributes`, `Buffer`, `PacketType`.
- **Integration role:** Metadata/path management operations complementing handle-oriented file ops.
- **Risks:** No path normalization/validation at this layer; symlink argument reversal is compatibility-critical and easy to break if refactored.
- **Study notes:** Marshal preallocation comments document exact wire field formulas, useful for auditing future packet additions.

## `permissions.go`
- **Purpose:** Defines POSIX-style file mode/permission bit constants and helpers for SFTP attrs.
- **Important symbols/config:** `FileMode` type; permission bits (`ModePerm`, read/write/exec), special bits (`SetUID/SetGID/Sticky`), file type bits (`ModeType`, `ModeDir`, etc.); `String()` outputs `ls -l` style mode.
- **Dependencies:** Used by `Attributes.Permissions`; no external imports.
- **Integration role:** Normalized cross-platform representation for wire-level UNIX-like mode fields.
- **Risks:** POSIX-centric semantics may not map cleanly to non-POSIX backends; string rendering depends on bit accuracy from remote server.
- **Study notes:** `String()` handles suid/sgid/sticky substitutions (`s/S/t/T`) correctly based on execute bits.

## `response_packets.go`
- **Purpose:** Implements response packet types: `STATUS`, `HANDLE`, `DATA`, `NAME`, `ATTRS`, including status-to-error behavior.
- **Important symbols/config:** `StatusPacket` (`StatusCode`, `ErrorMessage`, `LanguageTag`) with `Error`/`Is`; `DataPacket` copy-on-unmarshal; `NamePacket` repeated `NameEntry`; `AttrsPacket`.
- **Dependencies:** `fmt`, plus `Status`, `Attributes`, `NameEntry`, `Buffer`, `PacketType`.
- **Integration role:** Client-facing decode targets for server replies and server-facing encode types for replying to requests.
- **Risks:** `NamePacket` count-driven allocation could be large if peer sends extreme counts (bounded indirectly by packet length limits); status language tag is opaque and unvalidated.
- **Study notes:** Error matching is symmetric with `Status.Is`, enabling flexible `errors.Is` checks by code or packet.

