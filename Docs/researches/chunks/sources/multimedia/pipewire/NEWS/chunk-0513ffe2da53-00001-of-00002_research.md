## `sources/multimedia/pipewire/NEWS` (chunk `chunk-0513ffe2da53-00001-of-00002`)

### Purpose
This file is the upstream release changelog for PipeWire. It documents feature additions, API/ABI compatibility claims, bug fixes, regressions, and behavioral changes across versions (here: ~`0.3.28` through `1.6.0`), serving as a primary source for upgrade impact analysis.

### Important symbols and configuration surfaced in this chunk
- Stream/node behavior and policy keys: `node.exclusive`, `port.exclusive`, `node.reliable`, `node.passive`, `node.lock-quantum`, `node.force-rate`, `node.sync-group`.
- Negotiation/format keys and params: `audio.layout`, capability params/peer capabilities, metadata features, `SPA_PARAM_PeerFormats`, tag/latency/process-latency related params.
- Runtime/env controls: `PIPEWIRE_QUANTUM`, `PIPEWIRE_RATE`, `PIPEWIRE_LATENCY`, `PIPEWIRE_AUTOCONNECT`, `PIPEWIRE_PROPS`, `PIPEWIRE_DLCLOSE`, `PIPEWIRE_PULSE_NOTIFICATION_FD`.
- Config/override evolution: `client-rt.conf` removal (migrate to `client.conf`), `conf.d` fragment loading, `properties.rules`, `device.rules`, `node.rules`, config conditionals, `rlimit.<resource>` config support.
- Compatibility/migration markers: v0 protocol/client support removal in newer series, shift from `NODE_TARGET` to `TARGET_OBJECT` semantics in older series, periodic defaults/latency policy updates.

### Dependencies and external interfaces repeatedly referenced
- Audio/video stack: ALSA, JACK, PulseAudio protocol server, GStreamer, V4L2, libcamera.
- Bluetooth/media codecs: BlueZ, LC3, LDAC, AAC, OPUS, ASHA, BAP, SCO/HFP/HSP, vendor codec quirks.
- Network/media transport: RTP/SAP, ROC, RAOP/AirPlay, AVB, NETJACK2, VBAN, snapcast.
- DSP/ML/plugins: ffmpeg filter integration, ONNX filter support, webrtc AEC, SOFA/LV2/LADSPA, tinycompress/compress-offload.
- System/runtime: systemd/logind, RTKit/portal realtime, Avahi/zeroconf, udev, memfd/DMABUF.

### Integration role in the repository
- Acts as a version-by-version evidence log for packaging and system integration decisions.
- Useful for mapping distro upgrade risks: protocol behavior, default latency/rate tuning, module behavior, and feature toggles.
- Helps correlate downstream bugs with known upstream fixes/regressions and issue IDs noted in entries.

### Risks and upgrade-sensitive areas highlighted by this chunk
- Frequent scheduler/latency/quantum/rate changes can alter real-time behavior and expose regressions.
- Bluetooth and ALSA behavior depends heavily on device quirks and kernel/userspace combinations.
- API is often claimed compatible, but behavior/defaults and module semantics shift materially.
- Deprecated/removed compatibility paths (notably old protocol/client support) can break legacy consumers.
- Large refactors (audioconvert, filter-graph, negotiation, pulse-server buffering) have repeated follow-up fixes.

### Study notes
- Major arc: `0.3.x` stabilization and compatibility work -> `1.0` stable -> `1.2/1.4/1.6` feature expansion (negotiation, channel/layout scaling, safer POD parsing, richer DSP/plugins, transport reliability).
- Recurrent hot spots to track in code: scheduler/loop locking, POD parsing/building safety, ALSA timing/rate matching, pulse-server buffering semantics, JACK callback/threading correctness.
- This chunk ends mid-history (truncated near `0.3.28` module list), so complete historical interpretation needs chunk `00002-of-00002`.
