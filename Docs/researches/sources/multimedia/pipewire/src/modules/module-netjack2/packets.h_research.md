# Research: sources/multimedia/pipewire/src/modules/module-netjack2/packets.h

Source group: `group-025635-15270621246c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-netjack2/packets.h`

**Purpose**
- Defines the on-wire protocol primitives for PipeWire’s NetJACK2 module: session negotiation, packet headers, and MIDI payload container layout.
- Provides inline host/network byte-order conversion helpers and debug dump helpers.

**Important symbols / configuration**
- Size constants: `JACK_CLIENT_NAME_SIZE`, `JACK_SERVER_NAME_SIZE`, `UDP_HEADER_SIZE`, `MIDI_INLINE_MAX`.
- Session protocol IDs:
  - `NJ2_NETWORK_PROTOCOL` (version)
  - Control packet IDs `NJ2_ID_*` (`FOLLOWER_AVAILABLE`, `FOLLOWER_SETUP`, `START_DRIVER`, etc.).
- Encoder enum-like constants: `NJ2_ENCODER_FLOAT`, `NJ2_ENCODER_INT`, `NJ2_ENCODER_CELT`, `NJ2_ENCODER_OPUS`.
- Core wire structs (`__attribute__((packed))`):
  - `struct nj2_session_params`
  - `struct nj2_packet_header`
  - `struct nj2_midi_event`, `struct nj2_midi_buffer` (`MIDI_BUFFER_MAGIC`).
- Conversion helpers:
  - `nj2_session_params_ntoh/hton`
  - `nj2_midi_buffer_ntoh/hton`
- Utility:
  - `PACKET_AVAILABLE_SIZE(mtu)` to compute max payload space after headers.

**Dependencies**
- Relies on network-endian conversion (`htonl`, `ntohl`) and memory/string ops (`memcpy`, string termination handling).
- Uses PipeWire logging (`pw_log_info`) in dump helpers.

**Integration role**
- Shared protocol contract consumed by runtime sender/receiver code (e.g., `peer.c`), ensuring both ends parse identical binary layout.
- Conversion helpers centralize endian handling so packet-processing code can work with host-order fields.

**Risks**
- `packed` structs are ABI-sensitive; any field change breaks wire compatibility.
- Fixed-size string fields can be non-null-terminated on wire; helper terminates only final byte, so truncation semantics matter.
- `PACKET_AVAILABLE_SIZE` assumes conservative fixed UDP/IP overhead; MTU edge cases can still underflow payload expectations if misconfigured.

**Study notes**
- Track which fields are always network-order on wire and when code converts in-place vs copy.
- Confirm all negotiation participants use the same protocol version and encoder IDs.
- Validate MIDI buffer size assumptions against `period_size` and event growth behavior.

---

## `sources/multimedia/pipewire/src/modules/module-netjack2/peer.c`

**Purpose**
- Implements NetJACK2 peer runtime data-path:
  - initialization/cleanup of buffers/codec state
  - per-cycle sync exchange
  - MIDI/audio encode, packetization, send
  - receive, reassembly, decode, and fill of output buffers.

**Important symbols / configuration**
- Capacity limits: `MAX_CHANNELS`, `MAX_MIDI`, `MAX_PORTS`, `MAX_RECV_PACKETS`.
- Runtime state:
  - `struct netjack2_peer` (socket fd, session params/header state, volumes, midi/encoded buffers, opus state, `fix_midi` flag).
  - `struct data_info` (`id`, `data`, `filled`) maps logical port IDs to buffers.
- Volume/sample conversion:
  - `do_volume`, `do_volume_to_s16`, `do_volume_from_s16`, endian-aware float swap for big-endian.
- MIDI serialization path:
  - `n2j_midi_buffer_reserve/write`, `midi_to_netjack2`, `netjack2_to_midi`, `fix_midi_event`.
- Send path:
  - `netjack2_send_sync`, `netjack2_send_midi`, `netjack2_send_float`, `netjack2_send_int`, `netjack2_send_opus`, dispatcher `netjack2_send_data`.
- Receive path:
  - sync wait (`netjack2_driver_sync_wait`, `netjack2_manager_sync_wait`)
  - payload decode (`netjack2_recv_midi/float/int/opus`)
  - dispatcher/recovery `netjack2_recv_data`.

**Dependencies**
- SPA utilities: endian + overflow guards (`spa_overflow_*`), POD MIDI parsing/building (`spa_pod_*`), pointer helpers/macros.
- Socket APIs: `send`, `recv`, `MSG_PEEK`.
- Math functions for float packet subperiod sizing (`powf`, `logf`).
- Optional Opus Custom (`HAVE_OPUS_CUSTOM`) for compressed audio mode.
- Protocol structs/constants from `packets.h`.

**Integration role**
- Core transport engine bridging PipeWire graph buffers to NetJACK2 UDP packets.
- Enforces negotiated session parameters (`mtu`, channels, period, encoder) and handles cross-end synchronization via cycle headers.
- Supplies robustness fallback behavior: zero-fill missing audio, emit empty MIDI sequence when absent.

**Risks**
- UDP loss/reordering handling is bounded but basic; packet-count thresholds can abort cycles.
- In-place assumptions and variable-length stack buffers (`uint8_t buffer[packet_size]`) depend on trustworthy packet sizes and compiler support for VLAs.
- Potential protocol mismatch hazards if peer sends inconsistent `active_ports`, `num_packets`, or encoded lengths.
- Opus mode is compile-time optional; runtime config requesting OPUS without support returns `-ENOTSUP`.
- Sync offset logic (`manager_sync_wait`) may intentionally drop/skip cycles when latency window not met; behavior is timing-sensitive.

**Study notes**
- Trace one full cycle: sync packet → MIDI fragments → audio fragments → `is_last` termination.
- Verify how `info[].id` maps to channel index and volume arrays to avoid misrouting.
- Review overflow checks in each receive path; these are critical trust boundaries for network input.
- Compare INT vs FLOAT vs OPUS packet layout differences to understand interoperability constraints.

