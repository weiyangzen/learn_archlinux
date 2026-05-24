# Research: sources/multimedia/pipewire/doc/dox/pulse-modules.inc

Source group: `group-025522-8f544a5d3c9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/doc/dox/index.dox`
- **Purpose**: Doxygen main page (`\mainpage`) for PipeWire; establishes project scope, component map, and doc navigation entry points.
- **Important symbols/config**:
  - Doxygen anchors: `\ref page_overview`, `\ref page_design`, `\ref page_config`, `\ref page_programs`, `\ref page_modules`, `\ref page_pulse_modules`, `\ref page_api`.
  - Component taxonomy: daemon, session manager, tools/programs, library, SPA.
- **Dependencies**:
  - Internal dependency on existence of referenced Doxygen pages.
  - External informational links (wiki, papers, talks, blog posts).
- **Integration role**: Acts as top-level documentation index; readers and generated docs depend on this for discoverability and conceptual orientation.
- **Risks**:
  - Link rot in external resources.
  - Drift between listed components/docs and actual codebase evolution.
- **Study notes**:
  - Use this file as the “table of contents” before deep-diving into modules/API docs.
  - Cross-check referenced pages during doc maintenance to catch broken refs early.

---

### `sources/multimedia/pipewire/doc/dox/modules.dox`
- **Purpose**: Defines PipeWire module model and lists known built-in modules for server/client extension.
- **Important symbols/config**:
  - Config key: `context.modules = [ ... ]` with examples (`protocol-native`, `profiler`, `metadata`, `spa-device-factory`).
  - Runtime artifact pattern: `libpipewire-module-*.so`.
  - Module entrypoint: `pipewire__module_init(struct pw_impl_module *module, const char *args)` and `PIPEWIRE_SYMBOL_MODULE_INIT`.
  - Extensive `\subpage` module index.
- **Dependencies**:
  - Shared `pw_context` semantics.
  - Doxygen subpages per module.
  - Runtime presence of matching `.so` libraries.
- **Integration role**: Bridges configuration-time module loading to runtime extension behavior and documentation of module capabilities.
- **Risks**:
  - Doc examples may age (paths/version suffixes like `pipewire-0.3`).
  - Typo/format issue in signature snippet (trailing ``.`) may affect clarity.
  - Large module list can desync from installed module set.
- **Study notes**:
  - Pair this with actual `pipewire.conf` and module `.so` inventory to understand active graph features.
  - Trace specific `\subpage` entries for module-specific args/behavior.

---

### `sources/multimedia/pipewire/doc/dox/overview.dox`
- **Purpose**: Conceptual architecture guide for PipeWire graph model, client/server responsibilities, object model, permissions, and context/config loading.
- **Important symbols/config**:
  - Core concepts: nodes, ports, links, devices, factories, modules, clients, core.
  - Interop note: `pw-jack` and `LD_LIBRARY_PATH` redirection.
  - Session managers named: `pipewire-media-session`, WirePlumber.
  - API semantics: object parameters/properties/methods/events/permissions (`Read/Write/eXecute/Metadata/Link`).
  - `pw_context` parses configuration per load rules.
- **Dependencies**:
  - Relies on PipeWire object model and session manager behavior.
  - References tooling (`pw-dump`) and adjacent ecosystems (ALSA, JACK, PulseAudio, bluez, libcamera, v4l2).
- **Integration role**: Canonical mental model for understanding how daemon, clients, policy manager, and negotiation interact.
- **Risks**:
  - Version-sensitive statements (“known as of today”) can become stale.
  - Minor doc typo (“session manager.c”) may confuse readers.
  - Overgeneralization risk if runtime policy differs by deployment.
- **Study notes**:
  - Treat this as prerequisite reading before API/module docs.
  - Map each object type here to concrete CLI inspection output (`pw-dump`) for practical understanding.

---

### `sources/multimedia/pipewire/doc/dox/pulse-modules.dox`
- **Purpose**: Doxygen page for PipeWire’s PulseAudio emulation modules; provides module catalog and includes shared prose from `pulse-modules.inc`.
- **Important symbols/config**:
  - `\include{doc} pulse-modules.inc` for shared content.
  - `\subpage` list of built-in Pulse modules (ALSA, RTP, ROC, tunnel, virtual, zeroconf, etc.).
- **Dependencies**:
  - Depends on `pulse-modules.inc` content and each referenced `page_pulse_module_*` subpage.
- **Integration role**: Entry index for Pulse compatibility layer docs; organizes user-facing module documentation.
- **Risks**:
  - Module list can drift from implementation.
  - Broken/missing subpages reduce navigability in generated docs.
- **Study notes**:
  - Use this as a quick inventory; then inspect per-module subpages for options and behavior.

---

### `sources/multimedia/pipewire/doc/dox/pulse-modules.inc`
- **Purpose**: Shared documentation text describing constraints and usage of PulseAudio-emulation modules in PipeWire.
- **Important symbols/config**:
  - Explicit limitation: only built-in modules supported; no external PulseAudio modules.
  - Load/unload/list commands via `pactl` (`load-module`, `unload-module`, `list modules`).
  - Persistent config path/pattern: `~/.config/pipewire/pipewire-pulse.conf.d/*.conf` with `pulse.cmd`.
  - Common options: `sink_name`, `source_name`, `format`, `rate`, `channels`, `channel_map`, `sink_properties`, `source_properties`.
  - Detailed PCM and compressed format identifiers (e.g., `ac3-iec61937`, `dts-iec61937`, `pcm`, `any`).
- **Dependencies**:
  - PipeWire Pulse server (`pipewire-pulse`) config parsing.
  - Pulse-compatible tooling (`pactl`).
- **Integration role**: Operational reference for runtime module management and audio format/channel configuration in Pulse emulation mode.
- **Risks**:
  - Typo/format inconsistency: `##channels` (missing space) may affect rendering clarity.
  - Some format notes already marked as practically non-working; behavior may vary by version.
  - Command example duplicates `load-module` in “unload” section context; readers may misread workflow.
- **Study notes**:
  - Validate supported formats/options against runtime (`pactl list modules`, module load tests) because compatibility details are version-dependent.
  - Pay attention to naming constraints (1–128 chars, allowed charset) when scripting module provisioning.

