# Research: sources/multimedia/pipewire/spa/plugins/bluez5/backend-hsphfpd.c

Source group: `group-025585-52051135c742`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/bluez5/backend-hsphfpd.c`
- **Purpose:** Implements the BlueZ5 HSP/HFP backend that delegates call/audio control to the external `hsphfpd` service over D-Bus.
- **Important symbols/config:**
  - `struct impl`: backend state, endpoint registry, pending D-Bus calls, `msbc_supported`, sender authorization ID.
  - D-Bus interfaces/paths: `HSPHFPD_*_INTERFACE`, `APPLICATION_OBJECT_MANAGER_PATH`, agent paths for CVSD/mSBC.
  - `struct hsphfpd_endpoint` and `struct hsphfpd_transport_data`: endpoint metadata and runtime transport/volume control state.
  - `backend_hsphfpd_new()`: registers object paths, adds filters, probes availability, sets `exclusive=true`.
- **Dependencies:** `libdbus`, SPA Bluetooth monitor/transport APIs, HFP codec tables (`media-codecs.h`, `hfp-codec-caps.h`), PipeWire loop/log support.
- **Integration role:** One of the mutually exclusive HFP backends. It discovers `hsphfpd` endpoints, maps them to `spa_bt_transport`, handles `ConnectAudio`/`NewConnection`, and syncs volume control state through D-Bus properties.
- **Risks/observations:**
  - Uses blocking D-Bus calls in several paths (`RegisterApplication`, `Set`, `Introspect`), which can stall if service is slow/unresponsive.
  - Single `pending_acquire` limits concurrent acquire operations.
  - `hsphfpd_parse_transport_properties()` has suspicious “duplicate property” warnings even on first-seen values, and one TX soft-volume log prints `rx_soft_volume` (likely typo).
  - Strong sender checks reduce spoofing risk but require stable unique-name handling.
- **Study notes:** Focus on `hsphfpd_filter_cb()` signal flow, `hsphfpd_parse_endpoint_properties()` transport lifecycle logic, and `hsphfpd_new_audio_connection()` validation path.

## `sources/multimedia/pipewire/spa/plugins/bluez5/backend-native.c`
- **Purpose:** Full in-process HSP/HFP backend using BlueZ Profile API + RFCOMM AT state machines + SCO socket handling, with optional telephony/modem/battery integration.
- **Important symbols/config:**
  - `struct impl`: profile enablement, default HFP volumes, NREC toggle, SCO datapath offload, modem/upower/telephony hooks.
  - Runtime config keys: `bluez5.roles`, `bluez5.headset-roles`, `bluez5.hfp-hf.disable-nrec`, default volume keys, `bluez5.hw-offload-datapath`, PTS flag.
  - `struct rfcomm`: per-connection state machine, command queue, codec negotiation flags, call/volume state, timers.
  - `rfcomm_hfp_ag()` and `rfcomm_hfp_hf()`: core AT command parsers/state transitions.
  - `sco_*` functions: SCO create/connect/listen/readiness and MTU/volume sync logic.
- **Dependencies:** BlueZ kernel sockets (`bluetooth/sco.h`), D-Bus Profile1, PipeWire SPA bt core, optional `libusb` (ALT6 capability checks), modemmanager/upower/telephony helpers.
- **Integration role:** Default non-exclusive backend for HSP/HFP when external daemons are not used; owns Profile registration, creates transports, negotiates codecs (CVSD/mSBC/LC3 variants where available), and exposes telephony control/events.
- **Risks/observations:**
  - Very high state-machine complexity across many feature flags/compile-time paths (`HAVE_BLUEZ_5_BACKEND_*`), raising regression risk.
  - Extensive manual AT parsing (`sscanf`, token splitting) can be brittle on non-conforming peers.
  - Multiple async timers/queues (codec switch, volume sync, ring) require careful sequencing; race-like behavior is possible under rapid reconnects.
  - Fallback/recovery paths for codec negotiation failures are present but fragmented.
- **Study notes:** Trace end-to-end path: `profile_new_connection()` → `rfcomm_*` handshake → `rfcomm_new_transport()` → `sco_acquire_cb()/sco_ready()`. Separately map AG vs HF logic; they are intentionally asymmetric.

## `sources/multimedia/pipewire/spa/plugins/bluez5/backend-ofono.c`
- **Purpose:** Exclusive HFP backend that integrates with `oFono` HandsfreeAudio interfaces for transport/card management.
- **Important symbols/config:**
  - `struct impl`: pending `GetCards`, activation timer, `msbc_supported`, filter state.
  - `struct transport_data`: SCO source, negotiated codec tracking, `broken/activated` flags.
  - D-Bus API glue: `Register`, `GetCards`, `CardAdded/CardRemoved`, agent `NewConnection`.
  - `_audio_acquire()` and `ofono_audio_acquire()`: synchronous acquire and codec verification.
- **Dependencies:** `libdbus`, BlueZ SCO sockets, SPA bt monitor/transport, loop-utils timers, codec tables.
- **Integration role:** Alternative to native/hsphfpd for telephony-centric setups. It discovers oFono cards, creates HFP transports, and activates profiles with delay/rate-limit logic to reduce connect contention.
- **Risks/observations:**
  - Acquire path is synchronous and explicitly notes possible indefinite wait if remote negotiation misbehaves.
  - Codec mismatch marks transport broken and triggers deferred recreation; recovery exists but can churn under unstable peers.
  - Less feature-rich than native backend (no local RFCOMM AT engine), so behavior depends heavily on oFono correctness.
- **Study notes:** Key lifecycle is `ofono_register()` → `ofono_getcards_reply()/CardAdded` → `_transport_create()` → acquire/release; review `activate_transport()` for delayed connect strategy.

## `sources/multimedia/pipewire/spa/plugins/bluez5/bap-codec-caps.h`
- **Purpose:** Shared constant/struct header for LE Audio BAP codec capabilities, LC3 params, metadata/context IDs, channel allocation, and QoS structures.
- **Important symbols/config:**
  - LC3 capability/config constants (`LC3_TYPE_*`, `LC3_FREQ_*`, `LC3_CONFIG_*`, duration/channel constants).
  - Context/metadata enums (`BAP_CONTEXT_*`, `BAP_META_TYPE_*`).
  - Channel bitmask definitions (`BAP_CHANNEL_*`) and `bap_channel_bits[]` mapping to `spa_audio_channel`.
  - Service UUIDs and role/feature macro lists for ASCS/TMAP/GMAP.
  - QoS structs: `bap_endpoint_qos`, `bap_codec_qos`, `bap_codec_qos_full`.
- **Dependencies:** SPA audio format/channel definitions (`spa/param/audio/format.h`).
- **Integration role:** Foundational schema used by BAP/LE audio code paths for capability negotiation, channel mapping, and QoS parameter exchange.
- **Risks/observations:**
  - Static mapping choices can be semantically contentious; file itself flags uncertainty for `LS/RS` mapping.
  - Any constant mismatch with spec impacts interoperability widely because this header is central/shared.
- **Study notes:** Keep separate mental buckets for capability bitmasks, negotiated config IDs, metadata/context tags, and runtime QoS structs; they look similar but are used in different protocol stages.

