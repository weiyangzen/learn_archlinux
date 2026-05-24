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
