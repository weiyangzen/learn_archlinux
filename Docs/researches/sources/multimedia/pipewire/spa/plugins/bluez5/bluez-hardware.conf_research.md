# Research: sources/multimedia/pipewire/spa/plugins/bluez5/bluez-hardware.conf

Source group: `group-025586-21de5cf999b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/bluez5/bap-codec-lc3.c`

- **Purpose**
  - Implements PipeWire’s BlueZ5 BAP LC3 codec plugin end-to-end: capability advertisement, PAC parsing, configuration selection, QoS/metadata generation, and LC3 encode/decode/PLC runtime.
  - Exports `bap_codec_lc3` via `MEDIA_CODEC_EXPORT_DEF("lc3", &bap_codec_lc3)`.

- **Important symbols/configuration**
  - Core state/config structs: `impl`, `settings`, `pac_data`, `bap_qos`, `bap_lc3_t`, `config_data`.
  - QoS policy tables: `bap_qos_configs` (unicast) and `bap_bcast_qos_configs` (broadcast/BIS), with explicit priority ordering and preset names (`"48_2_1"`, etc.).
  - Capability/config parsing: `parse_rates`, `parse_durations`, `parse_channel_counts`, `parse_conf`, `parse_bluez_pacs[_data]`.
  - Selection logic: `select_bap_qos`, `select_channels`, `select_config`, `conf_cmp`, `pac_cmp`.
  - Runtime path: `codec_init`, `codec_encode`, `codec_decode`, `codec_produce_plc`, `codec_get_qos`, `codec_get_metadata`.
  - Tunables from settings dict include `bluez5.bap.*` and `bluez5.bap-server-capabilities.*`.

- **Dependencies**
  - External codec lib: `lc3.h` (`lc3_setup_encoder/decoder`, `lc3_encode/decode`, `lc3_frame_samples`).
  - SPA/PipeWire infrastructure: audio format POD builders, JSON parsing, dict parsing, logging, cleanup helpers.
  - Bluetooth/BAP helpers/constants from local headers: `media-codecs.h`, `bap-codec-caps.h`.

- **Integration role**
  - Acts as negotiation bridge between BlueZ PAC/ASE data and PipeWire raw audio params.
  - Converts chosen LC3 transport config into SPA audio format (`S24_32`, channel positions, sample rate).
  - Computes ISO QoS defaults and metadata context for stream setup, including BIS preset mapping.

- **Risks / edge cases**
  - Hardcoded policy biases (duplex prefers 16/32 kHz; fixed priority tables) may not match all device firmware behavior.
  - Only one frame block per SDU supported (`n_blks == 1` path); multiblock peers are rejected.
  - 44.1 kHz encode path uses 48 kHz codec samplerate workaround; fidelity/interoperability implications depend on liblc3 expectations.
  - `parse_durations` uses float equality checks for `7.5`/`10`; potentially brittle if input formatting changes.
  - `codec_start_decode` condition `if (*seqnum) *seqnum = this->seqnum;` gates assignment on value, not pointer nullness.

- **Study notes**
  - Good entry flow for understanding behavior: `codec_select_config` -> `select_config` -> `select_bap_qos` -> `codec_get_qos` -> `codec_init`.
  - PAC handling supports BlueZ multi-PAC delimiter (`len==0`) and per-PAC metadata pairing.
  - Context selection (`get_wanted_context`) intentionally conservative around TMAP/CAP interoperability issues.

---

## `sources/multimedia/pipewire/spa/plugins/bluez5/bluez-hardware.conf`

- **Purpose**
  - Static feature-quirk database for Bluetooth hardware/kernel cases that cannot be auto-detected reliably.
  - Defines feature enable/disable decisions through rule matching on device, adapter, and kernel properties.

- **Important symbols/configuration**
  - Rule groups: `bluez5.features.device`, `bluez5.features.adapter`, `bluez5.features.kernel`.
  - Feature tags include `msbc`, `msbc-alt1`, `msbc-alt1-rtl`, `hw-volume`, `hw-volume-mic`, `sbc-xq`, `faststream`, `a2dp-duplex`, `lc3-a127`.
  - Control key: `no-features = [ ... ]`.
  - Matching fields: names, BT addresses, USB IDs, kernel `sysname/release/version`; regex-style matching with `~...`.

- **Dependencies**
  - Consumed by PipeWire BlueZ5 policy/matching layer (not shown here), which applies first-match semantics per group.
  - Operationally tied to BlueZ behavior, kernel Bluetooth stack quirks, and specific adapter/headset firmware variants.

- **Integration role**
  - Gates advanced codec/features to prevent known-bad combinations.
  - Encodes practical compatibility history (many entries reference PipeWire issue IDs), reducing runtime regressions for affected hardware.

- **Risks / maintenance concerns**
  - Rule order is critical because matching is first-hit; broad patterns can shadow specific ones.
  - Address-prefix and model-name matching can over/under-match as vendors reuse identifiers.
  - Kernel-version disables can age out and become stale as distros backport fixes.
  - One entry appears syntactically suspicious (`"PMK True Wireless Earbuds"` line lacks a comma between properties); verify parser tolerance.

- **Study notes**
  - Treat this as a curated denylist/quirk layer, not a capability source of truth.
  - When adding rules, keep them as narrow as possible and place specific matches before generic USB/kernel catch-alls.
  - Keep issue references in comments: they are key provenance for future cleanup decisions.

