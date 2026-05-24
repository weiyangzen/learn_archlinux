# Research: sources/virtualization-containers/moby/contrib/wireshark/moby-networkdb.lua

Source group: `group-032384-75df968a170e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/contrib/wireshark/README.md`

- **Purpose**: Operator-facing setup and usage guide for two Wireshark Lua dissectors: `memberlist.lua` (memberlist transport/messages) and `moby-networkdb.lua` (NetworkDB gossip payloads).
- **Important configuration**:
  - Requires Wireshark **4.5+** (or nightly) due to msgpack dissector limitations in 4.4.
  - Must load both Lua plugins.
  - Must configure ProtoBuf preferences and search paths so NetworkDB and protobuf stdlib `.proto` trees resolve correctly.
  - Must set `memberlist.userdata_dissector=networkdbgossip` to chain dissection from memberlist user messages into NetworkDB gossip.
  - Optional `memberlist.ports` override for captures outside default port(s).
  - Optional `memberlist.keylog` + `NETWORKDBKEYLOGFILE` flow for decrypting encrypted memberlist traffic.
- **Dependencies**:
  - Wireshark Lua/plugin system, Wireshark ProtoBuf dissector.
  - `moby/moby` and `protocolbuffers/protobuf` repos for `.proto` definitions and directory layout.
- **Integration role**: Acts as the contract between dissector code and analyst environment; without these exact preferences/path settings, code may load but decode incompletely.
- **Risks/limitations**:
  - Startup race/field registration issue (`Field_new ... must exist`) requiring Lua plugin reload.
  - Decryption support limited to memberlist encryption version 1 (AES-GCM no padding); v0 and labelled-message decryption unsupported.
  - Misconfigured proto path hierarchy silently degrades decoding quality.
- **Study notes**:
  - Preference names in README map directly to Lua prefs in `memberlist.lua`, useful for cross-checking behavior.
  - The documented pipeline is layered: memberlist framing -> optional decrypt/decompress -> NetworkDB protobuf -> subtype decode.

## `sources/virtualization-containers/moby/contrib/wireshark/memberlist.lua`

- **Purpose**: Full Wireshark dissector for Hashicorp memberlist over TCP/UDP, including recursive wrapper handling (`HasLabel`, `HasCRC`, `Encrypt`, `Compress`, `Compound`) and pluggable decoding of user payloads.
- **Important symbols/configuration**:
  - `memberlist_protocol = Proto("Memberlist", ...)` defines protocol and fields.
  - Preferences:
    - `userdata_dissector` (string name of sub-dissector for opcode `User` payloads).
    - `ports` (`Pref.range`) for TCP/UDP registration.
    - `keylog` path for symmetric AES-GCM keys.
  - Key functions:
    - `dissect_userdata(...)`: safe dispatch to configured sub-dissector with fallback/raw bytes.
    - `try_decrypt(...)`: AES-GCM decrypt loop across keys from keylog, optional AEAD for `Encrypt` wrapper.
    - `memberlist_protocol.dissector(...)`: opcode router and recursive decoder.
    - `prefs_changed()`: rebinds dissector tables when port prefs change.
  - Inlined libraries:
    - `crc32(...)` for `HasCRC` validation.
    - `lzw.decompress(...)` for compressed payload handling.
    - `msgpack.decode(...)` for parsing headers needed to locate variable-length sections.
- **Dependencies**:
  - Wireshark Lua APIs: `Proto`, `ProtoField`, `Dissector`, `DissectorTable`, `Field.new`, expert info APIs.
  - Wireshark built-in dissectors: `msgpack`.
  - Wireshark crypto bindings: `GcryptCipher`/`GCRY_*` constants.
  - Lua stdlib IO (`io.lines`) for keylog reads.
- **Integration role**:
  - Primary transport/framing dissector bound to memberlist ports.
  - Hands off user message bytes to configured upper-layer dissector (expected `networkdbgossip` from companion plugin).
  - Normalizes encrypted/compressed/compound wrappers so downstream dissectors see decoded payloads.
- **Risks**:
  - `io.lines(path)` on invalid/unreadable keylog may raise runtime errors (no guarded `pcall` around file read).
  - `Dissector.get("msgpack"):call(...)` assumes msgpack dissector availability/behavior; version mismatch can break parsing offsets.
  - Recursive re-entry for nested wrappers could be stressed by malformed packets (depth not explicitly bounded).
  - Decrypt path intentionally reloads keys each packet; operationally simple but may be costly on very high traffic.
  - Compression parsing depends on Wireshark field ordering (`msgpack.string` + positional lookup), which is somewhat brittle.
- **Study notes**:
  - Opcode handling pattern is a good reference for layered protocol wrappers in Lua dissectors.
  - `pinfo.port_type ~= 2` is used as UDP check; TCP path has specific msgpack header parsing for `User` opcode.
  - AEAD construction for opcode `Encrypt` (`0a` + ciphertext length bytes) is protocol-specific and critical for valid tag checks.

## `sources/virtualization-containers/moby/contrib/wireshark/moby-networkdb.lua`

- **Purpose**: Wireshark Lua dissector plugin for Moby NetworkDB gossip payloads, built on top of Wireshark’s ProtoBuf dissector using dynamic `pb_msg_type` switching.
- **Important symbols/configuration**:
  - `gossip_proto = Proto("networkdbgossip", ...)` decodes `networkdb.GossipMessage`, then decodes embedded `data` by `type`.
  - `msgtype_map` maps gossip type enum to protobuf message names (`NetworkEvent`, `TableEvent`, `BulkSyncMessage`, etc.).
  - `tableevent_proto` performs second-stage decode for `TableEvent.value` based on `table_name` via `tableevent_msgtype_map`.
  - `last_fieldinfo(field)` helper picks most recent field occurrence from Wireshark field extractor results.
  - Registration via `DissectorTable.get("protobuf_field"):add(...)` hooks nested protobuf fields to custom dissectors.
- **Dependencies**:
  - Wireshark ProtoBuf dissector (`Dissector.get("protobuf")`).
  - Correctly loaded `.proto` definitions for `networkdb.*`, `overlay.*`, `libnetwork.*`.
  - Upstream memberlist dissector routing user payloads into `networkdbgossip`.
- **Integration role**:
  - Serves as semantic decoder for NetworkDB bytes after memberlist framing is stripped.
  - Extends generic protobuf parsing with context-aware decode-as decisions for embedded polymorphic payloads.
- **Risks**:
  - Strong reliance on field names (`pbf.networkdb...`) and offsets; proto/schema drift breaks extraction silently.
  - Uses `pcall` around protobuf dissector calls, preventing crashes but potentially masking repeated decode failures as soft errors.
  - Table-event subtype support is selective (`overlay_peer_table`, `endpoint_table`); unknown tables remain undecoded payload blobs.
- **Study notes**:
  - `pinfo.private["pb_msg_type"]` is the key mechanism for steering Wireshark protobuf decode dynamically.
  - Field-table hooks are crucial for nested payload recursion (`CompoundMessage.SimpleMessage.Payload`, `BulkSyncMessage.payload`, `TableEvent.value`).

