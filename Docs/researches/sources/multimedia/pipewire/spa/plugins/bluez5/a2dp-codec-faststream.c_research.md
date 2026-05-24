# Research: sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-faststream.c

Source group: `group-025584-49f66d071836`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/bluez5/README-MIDI.md`
- Purpose: documents a Fedora SELinux workaround for BLE MIDI access via `bluetoothd` D-Bus paths.
- Important symbols/configuration: example `blemidi.te` module; `allow` rules between `bluetooth_t`, `unconfined_t`, and `system_dbusd_t`; build/install with `selinux-policy-devel`, `make ... blemidi.pp`, `semodule -i/-r`.
- Dependencies: SELinux toolchain and policy module support on system.
- Integration role: operational note for users/admins when BLE MIDI fails due policy denial, not runtime codec code.
- Risks: broadening `bluetooth_t` socket permissions can increase attack surface; distro policy drift can invalidate or supersede this workaround.
- Study notes: trace AVC denials first; prefer least-privilege policy updates if adapting this snippet.

### `sources/multimedia/pipewire/spa/plugins/bluez5/README-OPUS-A2DP.md`
- Purpose: defines “OPUS-A2DP-0.5” vendor codec capability/config and RTP packetization for A2DP.
- Important symbols/configuration: vendor ID `0x05F1`, codec ID `0x1005`; little-endian packed fields; channel/coupled-stream semantics; audio-location bitfield ordering; limits (frame duration + max bitrate); optional return-direction channel block.
- Dependencies: AVDTP capability exchange, RTP (`RFC3550`), Opus multistream behavior (`RFC7845`), Bluetooth assigned audio-location numbers.
- Integration role: normative spec backing `a2dp-codec-opus.c` and `a2dp-codec-caps.h` structures/macros.
- Risks: return channel is explicitly nonstandard A2DP extension; compatibility depends on peers following same interpretation (especially channel ordering/mapping).
- Study notes: compare spec tables directly with `a2dp_opus_05_*` structs/macros and fragmentation flags in codec implementation.

### `sources/multimedia/pipewire/spa/plugins/bluez5/README-SBC-XQ.md`
- Purpose: rationale and parameter guidance for high-bitrate SBC (“SBC XQ”) targeting aptX-like transparency.
- Important symbols/configuration: bitpool-focused tuning (`~76` stereo or `~38/channel` dual), A2DP mandatory mode/subband/block/allocation constraints, transport bitrate tables.
- Dependencies: A2DP SBC negotiation behavior and Bluetooth EDR throughput limits.
- Integration role: design context for `sbc_xq` profile behavior in `a2dp-codec-sbc.c`.
- Risks: high bitpool increases packet pressure; real radios/headsets vary despite spec-level capability claims.
- Study notes: validate against negotiated sink `max_bitpool` and link stability under movement/interference.

### `sources/multimedia/pipewire/spa/plugins/bluez5/README-Telephony.md`
- Purpose: specifies PipeWire Bluetooth HFP telephony D-Bus service and ofono-compat interfaces.
- Important symbols/configuration: service names `org.pipewire.Telephony`/optional `org.ofono`; object model (Manager, AudioGateway, Call); call-control methods (`Dial`, `SwapCalls`, `HoldAndAnswer`, etc.); state/property contract.
- Dependencies: D-Bus (session/system bus), HFP backend, GSM/27.007 call state constraints.
- Integration role: API contract for clients controlling Bluetooth voice calls through PipeWire.
- Risks: “drop-in ofono” is partial (Bluetooth calls only); modem/vendor behavior around held/waiting/multiparty operations is inconsistent.
- Study notes: treat ObjectManager as primary event channel; compatibility signals/methods exist for legacy ofono apps.

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-aac.c`
- Purpose: AAC/AAC-ELD A2DP codec plugin using FDK-AAC encoder/decoder.
- Important symbols/configuration: `DEFAULT_AAC_BITRATE=320000`, `MIN_AAC_BITRATE=64000`; `eld_supported()` probe; setting key `bluez5.a2dp.aac.bitratemode`; RTP payload type 96; LATM/LOAS-related FDK params (`AACENC_TRANSMUX`, signaling, header period).
- Dependencies: FDK-AAC (`aacenc_lib`, `aacdecoder_lib`), SPA media codec framework, RTP header structs.
- Integration role: registers `a2dp_codec_aac` and `a2dp_codec_aac_eld`; handles caps negotiation, encode/decode, bitrate stepping.
- Risks: fragmentation not implemented, so bitrate is clamped by MTU-derived peak; tolerant handling of spec-invalid multi-bit object/frequency fields may hide peer bugs; ABR path is `-ENOTSUP`.
- Study notes: follow negotiation flow `fill_caps -> select_config -> validate_config -> init`; inspect delay reporting via encoder `nDelay` and decoder `outputDelay`.

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-aptx.c`
- Purpose: aptX family plugin: aptX, aptX HD, aptX LL, and LL duplex return-channel mSBC decode.
- Important symbols/configuration: codec identity helpers (`codec_is_hd`, `codec_is_ll`), LL level tuning (`LL_LEVEL_ADJUSTMENT`), extended LL caps handling (`a2dp_aptx_ll_ext_t`), duplex metadata `duplex.boost=true`.
- Dependencies: `freeaptx`, `libsbc` (for mSBC), SPA codec framework, RTP for HD path.
- Integration role: exports multiple endpoints (`aptx`, `aptx_hd`, `aptx_ll_*`, `aptx_ll_duplex_*`) with shared/common ops.
- Risks: LL behavior relies on vendor-specific caps semantics; non-HD/LL framing differences can be easy to mis-handle; duplex mSBC decoder uses sync scanning and may skip bad payload aggressively.
- Study notes: track `codec_select_config_ll` for Sprint/LL extended attributes; inspect `max_frames` logic (including 7.5 ms target for LL packets).

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-caps.h`
- Purpose: central constants, bitmasks, packed structs, and accessor macros for A2DP/ASHA codec capabilities.
- Important symbols/configuration: codec IDs/vendor IDs; SBC/AAC/aptX/LDAC/FastStream/LC3plus/Opus(0.5 and G) masks; endian-aware packed bitfield struct definitions; helpers like `AAC_GET/SET_*`, `OPUS_05_GET/SET_*`.
- Dependencies: compile-time endianness (`__BYTE_ORDER`), consumers across all codec C files.
- Integration role: wire-format contract shared between negotiation and runtime codec implementations.
- Risks: bitfield packing/endian assumptions are ABI-sensitive; misuse of helpers can silently corrupt capability encoding.
- Study notes: when debugging negotiation, decode raw caps against these structs first before checking higher-level policy.

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-faststream.c`
- Purpose: FastStream A2DP codec (forward SBC stereo) plus duplex return-channel SBC decode path.
- Important symbols/configuration: FastStream direction flags; fixed forward SBC params (`JOINT_STEREO`, `bitpool=29`, `max_frames=3`); duplex output normalized to stereo at 16 kHz.
- Dependencies: `libsbc`, SPA format builders, endian helpers.
- Integration role: exports `faststream` and `faststream_duplex`; duplex sidecar codec handles headset-to-host mic stream.
- Risks: decode relies on syncword scanning/padding heuristics; mixed mono/stereo return streams are normalized by duplication, which may mask device quirks.
- Study notes: `do_decode()` and channel conversion helpers are key for robustness analysis.

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-lc3plus.c`
- Purpose: LC3plus HR A2DP vendor codec with bitrate control and packet fragmentation support.
- Important symbols/configuration: bitrate bounds (`96k..512k`, default `160k` per channel logic), frame durations (2.5/5/10 ms), MTU validation, RTP payload fragmentation state.
- Dependencies: LC3plus API (`lc3plus.h` or compat `lc3.h`), SPA codecs, RTP structs.
- Integration role: full encode/decode plugin with caps preference comparator and runtime bitrate up/down controls.
- Risks: only 10 ms frames are allowed to fragment; other frame durations must fit single MTU; bitrate fallback loop may reduce quality substantially on small MTU links.
- Study notes: inspect `check_mtu_vs_frame_dms`, `codec_update_bitrate`, and fragment reassembly fields in `dec_data`.

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-ldac.c`
- Purpose: LDAC A2DP codec with optional ABR and optional decode support.
- Important symbols/configuration: quality prop `bluez5.a2dp.ldac.quality` (`auto/hq/sq/mq`), `LDACBT_EQMID_*`, ABR thresholds/interval/socket buffer size, RTP payload frame counting.
- Dependencies: `ldacBT`, optional `ldacBT_abr` and optional decoder symbols (`ENABLE_LDAC_ABR`, `ENABLE_LDAC_DEC`).
- Integration role: exports configurable codec with property enumeration/set/update hooks into SPA props API.
- Risks: behavior differs by compile flags (decode/ABR may be absent); “auto” maps to SQ + dynamic ABR, not strict HQ; error surfaces from vendor library are numerous.
- Study notes: property flow is `init_props -> enum_props -> set_props -> update_props`; ABR adapts based on queued unsent bytes.

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-opus-g.c`
- Purpose: Opus vendor codec implementation for Google-style A2DP vendor format (`OPUS_G_*`).
- Important symbols/configuration: fixed capability frequency bit (48 kHz), duration bits (10/20 ms encoded as 100/200 dms), channel modes including `MONO_2`, RTP payload expects exactly 1 frame and no fragmentation.
- Dependencies: `libopus` (single-stream), SPA codec framework, RTP header/payload structs.
- Integration role: simpler Opus path compared to Opus 0.5 multistream codec.
- Risks: ABR and bitrate scaling hooks are effectively no-op; strict packet assumptions reject fragmented/multi-frame packets.
- Study notes: validate config path vs runtime rate (caps specify 48k domain while SPA enum allows lower rates for Opus API operation).

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-opus.c`
- Purpose: primary Opus A2DP 0.5 implementation: stereo, 5.1, 7.1, duplex, and pro-audio variants with optional return channel.
- Important symbols/configuration: channel location tables and surround mappings; settings keys `bluez5.a2dp.opus.pro.*`; bitrate profiles (`INITIAL/MIN/MAX` per mode); fragmentation/reassembly machinery; ABR controller tracking buffer pressure.
- Dependencies: `libopus` + `opus_multistream`, RTP, capability macros in `a2dp-codec-caps.h`, SPA dict parsing.
- Integration role: richest Bluetooth Opus integration in this plugin set; exports multiple codec descriptors sharing common logic.
- Risks: complex mapping logic depends on Opus surround encoder mapping stability (asserted invariant); duplex detection via sentinel `id==0` is subtle; fragmentation state machine is error-prone under packet loss/reorder.
- Study notes: high-value functions for deep review are `set_channel_conf`, `get_mapping`, `codec_init`, `codec_encode/decode`, and `codec_abr_process`.

### `sources/multimedia/pipewire/spa/plugins/bluez5/a2dp-codec-sbc.c`
- Purpose: baseline SBC codec plus SBC-XQ variant.
- Important symbols/configuration: capability defaults; XQ-specific selection tables; `default_bitpool()` policy; runtime bitpool adaptation via `reduce_bitpool`/`increase_bitpool`; RTP payload `frame_count`.
- Dependencies: `libsbc`, SPA codec infrastructure, RTP structs.
- Integration role: mandatory/ubiquitous fallback codec and quality-enhanced `sbc_xq` endpoint.
- Risks: bitpool floor is forced to at least 12 in init (stricter than raw spec minimum 2), which can affect degraded-link behavior; ABR callback is unsupported.
- Study notes: compare negotiation choices for `sbc` vs `sbc_xq` (`frequencies` and `channel_mode` priorities).

### `sources/multimedia/pipewire/spa/plugins/bluez5/asha-codec-g722.c`
- Purpose: ASHA (hearing-aid profile) G.722 encoder codec path.
- Important symbols/configuration: fixed packet model (`ASHA_HEADER_SZ=1`, `ASHA_ENCODED_PKT_SZ=160`), expected PCM block size `640` bytes (4:1 compression), mono 16 kHz S16 format.
- Dependencies: local `g722/g722_enc_dec.h`, SPA codec interface.
- Integration role: non-A2DP codec (`MEDIA_CODEC_ASHA`) for ASHA transport.
- Risks: `codec_deinit()` currently does not free allocated `impl`, implying a likely memory leak; encode path only (no decode), ABR/bitpool APIs unsupported.
- Study notes: sequence number byte is intentionally placeholder (`0`) and expected to be set by sink path before flush.

