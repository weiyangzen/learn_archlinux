# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Sdp/MIKEYPayloadSPParam.cs

Source group: `group-025196-9c83658dd43c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Constants.cs`
- **Purpose & integration:** Central generated constants for SDP/MIKEY string tokens and version values used by higher-level wrappers.
- **Key symbols/config:** `MIKEY_VERSION=1`, SDP bandwidth type strings (`AS`, `CT`, `RR`, `RS`, `TIAS`, `X-` prefix).
- **Dependencies / risks / study notes:** No runtime deps beyond `System`; low risk, but values are protocol-sensitive and regenerated (manual edits lost).

## `Global.cs`
- **Purpose & integration:** Static P/Invoke helper surface for SDP message/media creation/parsing and utility conversions that mirror core `gstsdp` C APIs.
- **Key symbols/config:** Wrappers like `SdpMessageNewFromText`, `SdpMessageParseUri`, `SdpMediaSetMediaFromCaps`, `SdpMakeKeymgmt`, `SdpAddressIsMulticast`.
- **Dependencies / risks / study notes:** Depends on `gstsdp-1.0-0.dll`, `GLib.Marshaller`, `Gst.Caps/Structure`; primary risk is native lifetime/ownership correctness and null handle usage.

## `MIKEYCacheType.cs`
- **Purpose & integration:** Enum for MIKEY PKE caching behavior.
- **Key symbols/config:** `None`, `Always`, `ForCsb`.
- **Dependencies / risks / study notes:** Used by MIKEY payload/message methods; risk is semantic misuse of enum value when composing key management payloads.

## `MIKEYDecryptInfo.cs`
- **Purpose & integration:** Opaque holder for decrypt context passed into MIKEY message decode constructors.
- **Key symbols/config:** Inherits `GLib.Opaque`; empty ABI field map (native-owned structure details hidden).
- **Dependencies / risks / study notes:** Native layout intentionally opaque; callers must trust C side lifecycle/contracts.

## `MIKEYEncAlg.cs`
- **Purpose & integration:** Enum of MIKEY encryption algorithms for KEMAC payload configuration.
- **Key symbols/config:** `Null`, `AesCm128`, `AesKw128`, `AesGcm128`.
- **Dependencies / risks / study notes:** Consumed by `MIKEYPayload.KemacSet`; interoperability depends on peer support.

## `MIKEYEncryptInfo.cs`
- **Purpose & integration:** Opaque holder for encryption context used when serializing MIKEY messages (`ToBytes`).
- **Key symbols/config:** `GLib.Opaque` with empty exposed ABI fields.
- **Dependencies / risks / study notes:** Wrong/absent info can make serialization fail at native layer (`GException` path).

## `MIKEYKVType.cs`
- **Purpose & integration:** Enum for key validity parameter representation in key-data payloads.
- **Key symbols/config:** `Null`, `Spi`, `Interval`.
- **Dependencies / risks / study notes:** Consumed by `MIKEYPayloadKeyData`; ensure selection aligns with chosen keying scheme.

## `MIKEYKeyDataType.cs`
- **Purpose & integration:** Enum describing key material type.
- **Key symbols/config:** `Tgk`, `Tek`.
- **Dependencies / risks / study notes:** Used in `KeyDataSetKey`; mismatch can break negotiated security expectations.

## `MIKEYMacAlg.cs`
- **Purpose & integration:** Enum for MAC algorithm in KEMAC payloads.
- **Key symbols/config:** `Null`, `HmacSha1160`.
- **Dependencies / risks / study notes:** Drives authentication parameter encoding; limited options reflect upstream bindings.

## `MIKEYMapSRTP.cs`
- **Purpose & integration:** Struct representing SRTP crypto-session mapping entries.
- **Key symbols/config:** `Policy`, `Ssrc`, `Roc`; `New(IntPtr)` marshals from native.
- **Dependencies / risks / study notes:** Value-type snapshot of native data; `GType.Pointer` indicates pointer-level interop, so stale pointer assumptions are a risk.

## `MIKEYMapType.cs`
- **Purpose & integration:** Enum for MIKEY map info type.
- **Key symbols/config:** `MikeyMapTypeSrtp` only.
- **Dependencies / risks / study notes:** Indicates binding currently exposes SRTP map path only.

## `MIKEYMessage.cs`
- **Purpose & integration:** Main managed wrapper around native `GstMIKEYMessage` miniobject for constructing, mutating, serializing, and parsing MIKEY key management content.
- **Key symbols/config:** Field accessors (`Version`, `Type`, `PrfFunc`, `CSBId`, `MapType`), payload/session map mutators, constructors from bytes/data/caps, `ToBytes`, `ToCaps`, `Base64Encode`.
- **Dependencies / risks / study notes:** Heavy dependency on ABI offsets (`GLib.AbiStruct`) and ownership toggles (`payload.Owned=false`); high-risk area for alignment drift, ownership bugs, and unsafe field writes if native ABI changes.

## `MIKEYPRFFunc.cs`
- **Purpose & integration:** Enum for MIKEY PRF function.
- **Key symbols/config:** `MikeyPrfMikey1`.
- **Dependencies / risks / study notes:** Minimal surface; compatibility tied to native library support.

## `MIKEYPayload.cs`
- **Purpose & integration:** Generic MIKEY payload miniobject wrapper with subtype-specific mutators (KEMAC, PKE, RAND, SP, T, KeyData).
- **Key symbols/config:** `Type`, `Len`; methods like `KemacSet`, `KeyDataSetKey/Salt/Interval`, `SpSet/AddParam`, `PkeSet`, `RandSet`, `TSet`.
- **Dependencies / risks / study notes:** Depends on many MIKEY enums and native allocations; ownership handoff and length fields (`byte`/`ushort`) can truncate large buffers.

## `MIKEYPayloadKEMAC.cs`
- **Purpose & integration:** Struct view for KEMAC payload internals.
- **Key symbols/config:** `Pt`, `EncAlg`, `MacAlg`, null-terminated `Subpayloads`.
- **Dependencies / risks / study notes:** Pointer-backed arrays require careful lifetime handling; equality/hash use pointer identity, not deep payload content.

## `MIKEYPayloadKeyData.cs`
- **Purpose & integration:** Struct view for key-data payload internals.
- **Key symbols/config:** Key/salt lengths and pointers, `KvType`, fixed-size `KvLen`/`KvData`.
- **Dependencies / risks / study notes:** Raw pointers (`_key_data`, `_salt_data`) are opaque; no safe managed accessor, so this is mostly an interop transport shape.

## `MIKEYPayloadPKE.cs`
- **Purpose & integration:** Struct view for PKE payload content.
- **Key symbols/config:** `Pt`, cache type `C`, `DataLen`, `_data` pointer.
- **Dependencies / risks / study notes:** Same pointer-lifetime caveat; deep payload bytes not directly exposed in managed struct.

## `MIKEYPayloadRAND.cs`
- **Purpose & integration:** Struct view for RAND payload.
- **Key symbols/config:** `Len`, `Rand` byte plus parent payload pointer.
- **Dependencies / risks / study notes:** Only one `Rand` byte field shown despite length metadata; likely reflects native pointer-based/random blob representation not fully materialized here.

## `MIKEYPayloadSP.cs`
- **Purpose & integration:** Struct view for Security Policy payload.
- **Key symbols/config:** `Policy`, `Proto`, null-terminated `Params`.
- **Dependencies / risks / study notes:** `Params` pointer array marshaling is sensitive to null-termination and native ownership.

## `MIKEYPayloadSPParam.cs`
- **Purpose & integration:** Struct for single SP parameter entry.
- **Key symbols/config:** `Type`, `Len`, `_val` pointer.
- **Dependencies / risks / study notes:** Value bytes remain pointer-backed; equality/hash include pointer address, not pointed content.

## `MIKEYPayloadT.cs`
- **Purpose & integration:** Struct view for timestamp payload.
- **Key symbols/config:** `Type` (`MIKEYTSType`), `TsValue` byte.
- **Dependencies / risks / study notes:** Timestamp payload value appears byte-sized in wrapper; confirm native expectations before assuming larger encoded forms.

## `MIKEYPayloadType.cs`
- **Purpose & integration:** Enum of MIKEY payload kinds.
- **Key symbols/config:** Includes `Kemac`, `Pke`, `Sp`, `Rand`, `KeyData`, etc.
- **Dependencies / risks / study notes:** Core discriminator used by `MIKEYPayload` constructor/find APIs.

## `MIKEYSecProto.cs`
- **Purpose & integration:** Enum for MIKEY security protocol family.
- **Key symbols/config:** `MikeySecProtoSrtp`.
- **Dependencies / risks / study notes:** Narrow scope indicates SRTP-oriented binding exposure.

## `MIKEYSecSRTP.cs`
- **Purpose & integration:** Enum of SRTP security policy parameter IDs.
- **Key symbols/config:** Includes encryption/auth/key sizes and flags (`EncAlg`, `AuthTagLen`, `AeadAuthTagLen`, etc.).
- **Dependencies / risks / study notes:** Used when building SP params; wrong numeric tag breaks peer interpretation.

## `MIKEYTSType.cs`
- **Purpose & integration:** Enum for timestamp encoding type.
- **Key symbols/config:** `NtpUtc`, `Ntp`, `Counter`.
- **Dependencies / risks / study notes:** Consumed by `AddT`/`TSet`; ensure payload bytes match selected type format.

## `MIKEYType.cs`
- **Purpose & integration:** Enum of MIKEY exchange message types.
- **Key symbols/config:** `PskInit`, `PkInit`, `DhInit`, verify/resp variants, `Error`, `Invalid`.
- **Dependencies / risks / study notes:** Drives top-level message semantics; incorrect type undermines negotiation flow.

## `SDPAttribute.cs`
- **Purpose & integration:** Value struct for SDP `a=` attributes with native clear/set helpers.
- **Key symbols/config:** `Key`, `Value`, methods `Set`, `Clear`, `New(IntPtr)`.
- **Dependencies / risks / study notes:** Uses allocate-copy-readback pattern per call; potential perf overhead and null-sensitive `Equals` if fields unset.

## `SDPBandwidth.cs`
- **Purpose & integration:** Value struct for SDP bandwidth lines (`b=`).
- **Key symbols/config:** `Bwtype`, `Bandwidth`, methods `Set`, `Clear`.
- **Dependencies / risks / study notes:** Ties into media/message bandwidth collections; string type should align with constants (`AS`, `TIAS`, etc.).

## `SDPConnection.cs`
- **Purpose & integration:** Value struct for SDP connection data (`c=`).
- **Key symbols/config:** `Nettype`, `Addrtype`, `Address`, `Ttl`, `AddrNumber`; methods `Set`, `Clear`.
- **Dependencies / risks / study notes:** Interacts with multicast helpers and message/media connection setters; malformed addressing breaks stream routing.

## `SDPKey.cs`
- **Purpose & integration:** Value struct for SDP key descriptor (`k=`).
- **Key symbols/config:** `Type`, `Data`.
- **Dependencies / risks / study notes:** No mutator methods here; likely set through message/media APIs. Key fields may be sensitive data.

## `SDPMedia.cs`
- **Purpose & integration:** Large struct wrapper for media-level SDP sections (`m=` block) with full CRUD over formats, attrs, bandwidths, connections, and key management parsing.
- **Key symbols/config:** Core setters (`SetMedia`, `SetPortInfo`, `SetProto`, `SetKey`), collection ops (`Add/Insert/Replace/Remove*`), conversions (`AsText`, `AttributesToCaps`, `GetCapsFromMedia`), MIKEY bridge (`ParseKeymgmt`).
- **Dependencies / risks / study notes:** Depends on `Gst.Caps`, `Gst.Structure`, MIKEY types, and many marshal round-trips; high risk for copy-vs-reference confusion and native memory churn due repeated struct marshal copies.

## `SDPMessage.cs`
- **Purpose & integration:** Primary session-level SDP wrapper around native message object with properties and extensive mutation/query APIs.
- **Key symbols/config:** Session fields (`Version`, `Origin`, `SessionName`, `Connection`, `Key`), collection CRUD for emails/phones/times/zones/bandwidths/attrs/medias, parse/new/from-text/from-uri helpers, `AsText`/`AsUri`, `ParseKeymgmt`.
- **Dependencies / risks / study notes:** Central integration node between SDP and MIKEY; risks include ownership semantics (`GetOpaque` with owned flag), unsafe property setters writing raw pointers, and ABI offset fragility.

## `SDPOrigin.cs`
- **Purpose & integration:** Value struct for SDP origin (`o=`) tuple.
- **Key symbols/config:** `Username`, session IDs/versions, network/address fields.
- **Dependencies / risks / study notes:** Used by `SDPMessage.Origin` and `SetOrigin`; correctness critical for SDP identity/versioning.

## `SDPResult.cs`
- **Purpose & integration:** Common result enum for SDP C API wrappers.
- **Key symbols/config:** `Ok=0`, `Einval=-1`.
- **Dependencies / risks / study notes:** Very small status surface; callers should still expect richer failure detail only through other channels (e.g., exceptions in specific APIs).

## `SDPTime.cs`
- **Purpose & integration:** Value struct for SDP timing entries (`t=` and repeats).
- **Key symbols/config:** `Start`, `Stop`, `Repeat[]`; methods `Set`, `Clear`.
- **Dependencies / risks / study notes:** Uses null-terminated string array marshalling; repeat formatting validity is caller responsibility.

## `SDPZone.cs`
- **Purpose & integration:** Value struct for SDP timezone adjustments (`z=`).
- **Key symbols/config:** `Time`, `TypedTime`; methods `Set`, `Clear`.
- **Dependencies / risks / study notes:** Simple wrapper; correctness depends on RFC-compliant time strings.

## Cross-file study notes (binding-wide)
- Generated by Gtk# codegen; edits should be made in generator inputs, not generated outputs.
- The dominant architectural pattern is thin P/Invoke plus marshalling; most correctness risks are native ABI drift, pointer lifetime, ownership flags, and nullable field handling in autogenerated `Equals`/`GetHashCode`.
- MIKEY and SDP are tightly linked here through `ParseKeymgmt` and message/media conversion helpers, making this namespace the interop boundary between negotiation metadata and GStreamer caps/media descriptions.

