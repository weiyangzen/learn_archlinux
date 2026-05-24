# Research: sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/media-role-nodes.conf

Source group: `group-026373-e6d33c871120`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/access.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/access.conf)
- **Purpose:** Example policy for client/object permission control in WirePlumber.
- **Important symbols/config:** `access.permission-managers`, manager fields (`name`, `default_permissions`, `core_permissions`, `rules`), rule actions like `set-permissions`, `permission_manager_name`, `default_permissions`, `access`.
- **Dependencies:** PipeWire object metadata/props (`media.class`, `application.name`, `pipewire.access`, `media.category`), WirePlumber access policy engine.
- **Integration role:** Sits in policy layer before linking/control operations; determines what clients can read/execute/manage.
- **Risks:** Over-restrictive rules can hide devices/streams; permissive defaults (`all`) can weaken sandboxing/isolation; precedence (`default_permissions` over `permission_manager_name`) can surprise operators.
- **Study notes:** File is mostly commented examples; defaults for flatpak/restricted/unrestricted are already built-in unless overridden.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/alsa.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/alsa.conf)
- **Purpose:** Template for ALSA device/node monitoring and tuning.
- **Important symbols/config:** `wireplumber.settings` reservation keys; `monitor.alsa.properties`; `monitor.alsa-midi.properties`; `monitor.alsa.rules` with `matches` + `update-props`; ACP/UCM flags, mixer/dB behavior, profile selection, channelmix/resample/audio format/rate/period/latency settings.
- **Dependencies:** ALSA stack, PipeWire ALSA monitor plugins (`api.alsa.enum.udev`), ACP/UCM configs.
- **Integration role:** Controls how ALSA hardware is discovered, profiled, and exposed as nodes for session policy/linking.
- **Risks:** Bad period/rate/format combos can cause glitches or unsupported-device failures; disabling mmap/batch or forcing software mixer may increase CPU/latency; aggressive suspend settings can cause frequent reopen churn.
- **Study notes:** Distinguish device-level vs node-level properties; regex matches (`~alsa_card.*`, `~alsa_input.*`) are broad and easy to over-apply.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/bluetooth.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/bluetooth.conf)
- **Purpose:** Bluetooth audio/MIDI policy template (BlueZ monitor behavior, profiles/codecs, per-node tuning).
- **Important symbols/config:** `bluetooth.use-persistent-storage`, `bluetooth.autoswitch-to-headset-profile`; `bluez5.roles`, `bluez5.codecs`, backend selection (`bluez5.hfphsp-backend`), hw-volume/msbc/sbc_xq toggles, LDAC/AAC/Opus params, `bluez5.media-source-role`; `monitor.bluez-midi.servers`.
- **Dependencies:** BlueZ DBus plugins (`api.bluez5.enum.dbus`, MIDI enum), optional ofono/ModemManager for HFP backend.
- **Integration role:** Governs BT profile negotiation, codec capability exposure, auto-connect, and BT node behavior inside session routing.
- **Risks:** Enabling incompatible role combinations can break some headsets; forcing codec/quality options can reduce compatibility; SCO offload requires custom scripting and platform routing.
- **Study notes:** Comments explicitly note some defaults already handled by hardware DB or WirePlumber; test per-headset behavior before global overrides.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/device.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/device.conf)
- **Purpose:** Device state persistence and default route volume policy template.
- **Important symbols/config:** `device.restore-profile`, `device.restore-routes`, `device.routes.default-sink-volume`, `device.routes.default-source-volume`; optional `device.profile.priority.rules` with ordered `priorities` list for Bluetooth profiles/codecs.
- **Dependencies:** WirePlumber state storage and device/profile selection logic.
- **Integration role:** Affects startup restoration and runtime defaulting for device profile and route choices.
- **Risks:** Persistence disabled can make user choices non-sticky; incorrect profile priority order can force lower-quality or unstable codecs.
- **Study notes:** Priority list semantics are inverted (“lower index = higher priority”).

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/filter-graph.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/filter-graph.conf)
- **Purpose:** Example of attaching filter graphs to matched nodes (here Audio/Source).
- **Important symbols/config:** `node.filter-graph.rules`, action `create-filter-graph`, graph `nodes` (`builtin copy`, `ladspa rnnoise`) and PipeWire filter-chain-like syntax.
- **Dependencies:** PipeWire filter graph support, optional LADSPA plugin (`librnnoise_ladspa`).
- **Integration role:** Inserts DSP processing stages into node signal path based on policy matching.
- **Risks:** Missing LADSPA plugins break graph creation; added filters increase CPU/latency; broad source matching can process unintended streams.
- **Study notes:** Demonstrates multiple graphs per matched node, not just one.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/libcamera.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/libcamera.conf)
- **Purpose:** Template for libcamera device/node monitor property overrides.
- **Important symbols/config:** `monitor.libcamera.properties`, `monitor.libcamera.rules`, regex matches for `device.name` and `node.name`, properties like `device.disabled`, `priority.*`, `node.pause-on-idle`.
- **Dependencies:** PipeWire libcamera monitor (`api.libcamera.enum.manager`), libcamera stack.
- **Integration role:** Enables policy-based naming/prioritization/enablement of camera devices and their nodes.
- **Risks:** Disabling nodes/devices can hide cameras globally; mis-prioritization can alter default selection.
- **Study notes:** Mirrors ALSA/V4L2 rule pattern, useful for consistent policy design.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/linking.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/linking.conf)
- **Purpose:** High-level linking behavior toggles.
- **Important symbols/config:** `linking.allow-moving-streams`, `linking.follow-default-target`, `linking.pause-playback`.
- **Dependencies:** WirePlumber linking policy and MPRIS integration for pause behavior.
- **Integration role:** Controls automatic stream retargeting and player reaction when sinks change/disappear.
- **Risks:** Auto-moving can surprise apps/users; pause-on-removal may affect non-media workflows.
- **Study notes:** `target.object` is canonical metadata key; `target.node` still observed.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/log.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/log.conf)
- **Purpose:** Logging verbosity/category configuration example.
- **Important symbols/config:** `context.properties.log.level` with global and per-category syntax (e.g., `"W,wp-core:I"`).
- **Dependencies:** WirePlumber logging subsystem categories.
- **Integration role:** Operational observability control for debugging vs noise reduction.
- **Risks:** Too high verbosity (`D`/`T`) can flood logs and impact performance; too low can hide actionable diagnostics.
- **Study notes:** Single-letter levels are compact and composable by category.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/media-role-nodes.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/media-role-nodes.conf)
- **Purpose:** Full example of role-based routing using loopback sink nodes per media role.
- **Important symbols/config:** profile requirement `policy.linking.role-based.loopbacks`; `node.stream.default-media-role`; component rules merging shared loopback args; virtual component requiring all role sinks; per-role loopbacks with `device.intended-roles`, `policy.role-based.priority`, and actions (`mix`, `duck`, `cork`), plus alert preferred target.
- **Dependencies:** `libpipewire-module-loopback`, PipeWire adapter factory, role-based linking policy components.
- **Integration role:** Creates policy-managed intermediate sinks so role priority/action logic is explicit and controllable.
- **Risks:** Misconfigured priorities/actions can mute/cork unintended streams; default-media-role can force all streams through loopbacks; dependency failures prevent role graph activation.
- **Study notes:** `node.passive=true` on playback side is key for proper suspend behavior; `media.role="Loopback"` avoids accidental loopback-to-loopback chaining.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/profile.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/profile.conf)
- **Purpose:** Force a fixed WirePlumber profile at config level.
- **Important symbols/config:** `context.properties.wireplumber.profile = main-embedded`.
- **Dependencies:** WirePlumber profile definitions and loader.
- **Integration role:** Overrides runtime profile selection from CLI.
- **Risks:** Makes `-p/--profile` ineffective; can break workflows relying on per-invocation profile switching.
- **Study notes:** Use only for permanently single-profile deployments.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/smart-equalizer.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/smart-equalizer.conf)
- **Purpose:** Example “smart filter” sink (2ch EQ) using PipeWire filter-chain.
- **Important symbols/config:** profile requirement `filter.sink.smart-equalizer`; component `libpipewire-module-filter-chain`; `filter.graph` with builtin EQ nodes and link; `filter.smart=true`, `filter.smart.name`, optional `filter.smart.target/before/after`; `node.passive`, `media.role="DSP"`.
- **Dependencies:** `libpipewire-module-filter-chain`, WirePlumber smart-filter policy/linking.
- **Integration role:** Exposes a virtual sink that auto-links in policy-controlled chain and can follow default/target sinks.
- **Risks:** Incorrect chaining metadata can create ordering issues; fixed stereo config may not fit multichannel setups; DSP adds latency/CPU.
- **Study notes:** `provides = filter.sink.smart-equalizer` ties component availability to profile requirement.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/stream.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/stream.conf)
- **Purpose:** Stream-level restore/default behavior configuration.
- **Important symbols/config:** `node.stream.restore-props`, `node.stream.restore-target`, default playback/capture volume keys; `stream.rules` with per-app overrides (`state.restore-props`, `state.restore-target`, `state.default-volume`).
- **Dependencies:** WirePlumber per-client stream state database and linking memory.
- **Integration role:** Determines whether app streams resume prior volume/mute/channel map/target or use fresh defaults.
- **Risks:** Disabling restore can frustrate users expecting sticky routing/volume; enabling restore can preserve undesirable past targets.
- **Study notes:** Global defaults and per-stream rule overrides coexist; rule matching by `application.name` enables targeted behavior.

### [sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/v4l2.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/config/wireplumber.conf.d.examples/v4l2.conf)
- **Purpose:** Template for V4L2 device/node monitor customization.
- **Important symbols/config:** `monitor.v4l2.properties`; `monitor.v4l2.rules` for `~v4l2_device.*`, `~v4l2_input.*`, `~v4l2_output.*`; updates like `device.nick`, `node.pause-on-idle`, priorities, disable flags.
- **Dependencies:** PipeWire V4L2 monitor plugin (`api.v4l2.enum.udev`) and Linux V4L2 subsystem.
- **Integration role:** Controls naming/prioritization/enablement of video capture/playback nodes in session graph.
- **Risks:** Overbroad matches can unintentionally affect all cameras/video nodes; disabling nodes can break dependent apps.
- **Study notes:** Same policy pattern as ALSA/libcamera, useful for shared rule authoring conventions.

