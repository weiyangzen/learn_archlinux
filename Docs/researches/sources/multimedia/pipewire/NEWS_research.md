# Research: sources/multimedia/pipewire/NEWS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/pipewire/NEWS`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/pipewire/NEWS/chunk-0513ffe2da53-00001-of-00002_research.md` |
| 2 | 262144-334589 | `Docs/researches/chunks/sources/multimedia/pipewire/NEWS/chunk-0513ffe2da53-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0513ffe2da53-00001-of-00002`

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

### Chunk 2: `chunk-0513ffe2da53-00002-of-00002`

## CHUNK Notes — `sources/multimedia/pipewire/NEWS` (`chunk-0513ffe2da53-00002-of-00002`)

### Purpose
This chunk is a long release-history segment (mostly PipeWire `0.3.27` down to `0.1.9`, plus tail of prior entry) documenting bugfixes, compatibility work, feature additions, and migration milestones across core daemon, session manager, PulseAudio/JACK/ALSA compatibility, Bluetooth, and GStreamer.

### Important Symbols / Configuration Surface
Frequent user/admin-facing knobs and interfaces appear repeatedly:

- Environment vars: `PIPEWIRE_LATENCY`, `PIPEWIRE_NODE`, `PIPEWIRE_AUTOCONNECT`, `PIPEWIRE_REMOTE`, `PIPEWIRE_PROPS`, `NO_COLOR`.
- Modules/protocols/tools: `pipewire-pulse`, `pw-cli`, `pw-dump`, `pw-link`, `pw-loopback`, `pw-top`, `pw-metadata`, `pw-reserve`, `module-loopback`, `module-remap-sink/source`, `module-native-protocol-tcp`, `module-simple-protocol-tcp`.
- Session/policy config evolution: move toward per-client config, JSON-based config/state, metadata-driven default routing, save/restore of routes/profiles/volumes.
- Compatibility layers: PulseAudio protocol server matures from experimental to preferred path; JACK and ALSA plugin behavior repeatedly tuned.
- Security/runtime controls: permission model hardening, Flatpak/portal integration, DBus handling, systemd unit/sandbox updates, reduced unsafe FD exposure (notably v4l2).

### Dependencies and External Systems
The text shows tight coupling with:

- Linux audio stack: ALSA/ACP/UCM, PulseAudio semantics, JACK client expectations.
- Bluetooth stack: BlueZ, codec backends (AAC/LDAC/AptX/mSBC/HFP/HSP), optional ofono/hsphfpd paths.
- Multimedia frameworks: GStreamer (pipewiresrc/sink behavior, DMABUF negotiation).
- Desktop/system services: DBus, logind, RTKit, systemd, Flatpak portal permissions.

### Integration Role in Repo Research
This file acts as provenance for behavior changes and regressions:
- Explains why current defaults/config keys exist.
- Identifies when compatibility shims were introduced or deprecated (notably `pipewire-libpulse` removal and `pipewire-pulse` adoption).
- Provides release-by-release context for routing, latency, channel-map, codec, and policy behavior that may affect downstream docs or packaging decisions in this repo.

### Risks / Watchpoints
- High behavioral churn in early `0.3.x`: routing, default device logic, channel mapping, and latency semantics changed often.
- Compatibility layers may diverge from “real” PulseAudio/JACK edge behavior despite explicit mimic goals.
- Security-sensitive transitions (metadata permissions, portal tagging, v4l2 FD handling, module access) imply regression risk if assumptions are outdated.
- Bluetooth stability/codec support is iterative; feature flags and default profile choices changed multiple times.
- Session manager assumptions in older entries may not match newer policy managers (e.g., WirePlumber adoption context not detailed here).

### Study Notes
- Treat this chunk as a timeline of subsystem maturation:
  1. `0.2.90` marks incompatible rewrite start.
  2. `0.3.0` marks stable API + mandatory session manager milestone.
  3. `0.3.1–0.3.27` shows rapid hardening of PulseAudio/JACK/ALSA/Bluetooth interoperability.
- For root-cause analysis, correlate a bug area (latency, drain, channel map, profile switching, Bluetooth codec) to first mentioned release here before inspecting code.
