# Research: sources/multimedia/pipewire/src/daemon/pipewire-vulkan.conf.in

Source group: `group-025609-ad9b8317c9c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/daemon/client.conf.in`
- **Purpose:** Default client-side PipeWire config template (`@...@` tokens filled at build/install), governing client context, module loading, stream defaults, and per-app ALSA tweaks.
- **Important symbols/config:** `context.properties` (`log.level`, optional clock/mem knobs), `context.spa-libs` factory→SPA lib mapping, `context.modules` (RT, protocol-native, client-node/device, adapter, metadata, session-manager), `stream.rules`, `alsa.rules`.
- **Dependencies:** Runtime module DSOs (`libpipewire-module-*`) and SPA plugins (`libspa-support`, `libspa-audioconvert`, `libspa-videoconvert`).
- **Integration role:** Baseline for regular clients connecting to daemon; supports drop-in overrides via `client.conf.d`.
- **Risks:** Over-aggressive latency/buffer edits can cause xruns; disabling critical modules via conditions can break app/device behavior; app-specific rules can become brittle.
- **Study notes:** Track how `condition = [ { key = !false } ]` gates modules; compare effective runtime values with `pw-dump` / verbose logs.

### `sources/multimedia/pipewire/src/daemon/filter-chain.conf.in`
- **Purpose:** Minimal config to run filter-chain-style workloads via `pipewire -c filter-chain.conf`.
- **Important symbols/config:** Reduced `context.spa-libs` (audio convert + support), minimal `context.modules` (RT, protocol-native, client-node, adapter).
- **Dependencies:** Same core PipeWire modules, but intentionally fewer components than full daemon config.
- **Integration role:** Specialized execution profile for filter processing, likely used for isolated DSP chains.
- **Risks:** Missing modules/factories compared to full daemon may surprise users expecting full desktop behavior.
- **Study notes:** Use as a contrast file to understand minimum module set needed for client-node + adapter pipelines.

### `sources/multimedia/pipewire/src/daemon/jack.conf.in`
- **Purpose:** JACK-compat client config for PipeWire JACK layer.
- **Important symbols/config:** `jack.properties` (quantum/rate/self-connect modes/limits), `jack.rules` with client-specific overrides (e.g., `jack_bufsize`, `qsynth`, `Mixxx`).
- **Dependencies:** `libpipewire-module-metadata` plus RT/protocol/client-node modules; SPA support lib mapping.
- **Integration role:** Global + per-client policy for JACK apps running on PipeWire.
- **Risks:** Misconfigured connect modes can block expected JACK patching; `jack.global-buffer-size` and latency settings can impact all clients.
- **Study notes:** Focus on how `jack.rules` acts as compatibility shim for known app quirks.

### `sources/multimedia/pipewire/src/daemon/meson.build`
- **Purpose:** Build-system driver for daemon binary, config-file templating, optional session-manager/vulkan handling, and executable aliases.
- **Important symbols/config:** `conf_config` substitutions (`VERSION`, paths, RT priorities), `conf_files` + `configure_file`, `validate-json-*` tests, session-manager selection (`media-session`/`wireplumber`), alias symlink creation (`pipewire-pulse`, `pipewire-avb`, `pipewire-aes67`, optional `pipewire-vulkan`).
- **Dependencies:** Meson options (`session-managers`, `vulkan`, `rtprio-*`), subprojects (`wireplumber`, `media-session`), `spa_json_dump_exe`, `ln`.
- **Integration role:** Central glue turning `.conf.in` templates into installed configs and wiring daemon variants.
- **Risks:** Mis-set `session-managers` can break uninstalled workflow; template substitutions affect runtime boot behavior; JSON validation guards syntax but not semantic correctness.
- **Study notes:** High-value file for understanding which configs are shipped and when optional variants appear.

### `sources/multimedia/pipewire/src/daemon/minimal.conf.in`
- **Purpose:** Lean daemon profile intended for simple/controlled setups, with optional udev, Pulse emulation, and JACK tunnel.
- **Important symbols/config:** `minimal.use-udev`, `minimal.use-pulse`, `minimal.use-jack-tunnel`; module list includes scheduler/profiler/access/link-factory; `context.objects` defines metadata, drivers, ALSA enumeration or hardcoded ALSA adapters.
- **Dependencies:** Core daemon modules plus protocol-pulse/jack-tunnel, ALSA SPA plugins, support/audioconvert/audiomixer/control.
- **Integration role:** Alternative to full `pipewire.conf` for minimal runtime with explicit object graph.
- **Risks:** Hardcoded ALSA paths (`hw:4`) can fail on many hosts; disabling udev without adjusting adapters breaks device discovery; enabling jack-tunnel adds coupling to JACK/ptp assumptions.
- **Study notes:** Useful reference for object-level graph construction (`context.objects`) and conditional topology switching.

### `sources/multimedia/pipewire/src/daemon/pipewire-aes67.conf.in`
- **Purpose:** AES67-oriented daemon profile with RTP send/receive and PTP-synced timing.
- **Important symbols/config:** PTP driver object (`clock.interface`, `resync.ms`, `object.export`), `libpipewire-module-rtp-sap` stream rules for announce/create, `libpipewire-module-rtp-sink` session/audio/packet timing parameters.
- **Dependencies:** RTP modules, RT/native/client-node/spa-node/adaptor modules, external PTP daemon socket (`/var/run/ptp4lro`).
- **Integration role:** Network-audio deployment profile for AES67 interoperability.
- **Risks:** Interface names and multicast addresses must match network reality; wrong PTP config causes drift/desync; low-latency packet settings can underperform on unstable networks.
- **Study notes:** Verify clock-source precedence (device/interface/id) and relationship between `node.group` and chosen driver.

### `sources/multimedia/pipewire/src/daemon/pipewire-avb.conf.in`
- **Purpose:** AVB-focused PipeWire profile.
- **Important symbols/config:** Loads `libpipewire-module-avb`; `avb.properties` (`ifname`, `milan`, `ptp.management-socket`) and rules scaffold.
- **Dependencies:** AVB module, RT/native/client-node/adapter modules, audio convert/support SPA libs.
- **Integration role:** Variant daemon config for AVB transport use-cases.
- **Risks:** Sample `ifname = "enp3s0"` is host-specific; header/comments mention PulseAudio/`pipewire-pulse.conf.d` paths (likely copy-paste inconsistency) and may mislead operators.
- **Study notes:** Confirm intended config drop-in directory and naming in install output; validate AVB module expectations against NIC/PTP environment.

### `sources/multimedia/pipewire/src/daemon/pipewire-pulse.conf.in`
- **Purpose:** PipeWire’s PulseAudio protocol server profile.
- **Important symbols/config:** `libpipewire-module-protocol-pulse`, `pulse.cmd` auto-load module commands, `pulse.properties` server addresses and latency knobs, `pulse.rules` app quirks (Teams/Skype, Firefox, speech-dispatcher).
- **Dependencies:** Pulse protocol module + metadata/client-node/adapter modules; filter-graph SPA plugin mappings (ladspa/builtin enabled).
- **Integration role:** Compatibility layer allowing Pulse clients/modules behavior atop PipeWire.
- **Risks:** Enabling broad module loading/scripts can expand attack surface; aggressive latency defaults may underrun; app-specific quirks can stale as app binaries rename.
- **Study notes:** Distinguish `context.exec` external commands vs `pulse.cmd` in-server commands.

### `sources/multimedia/pipewire/src/daemon/pipewire-vulkan.conf.in`
- **Purpose:** Specialized config to expose Vulkan compute/blit nodes as proxied/exported clients.
- **Important symbols/config:** SPA mapping for `api.vulkan.*`; exported `context.objects` for `api.vulkan.compute.source`, `api.vulkan.compute.filter`, `api.vulkan.blit.filter`, `api.vulkan.blit.dsp-filter`.
- **Dependencies:** Vulkan SPA plugin + videoconvert/support; core RT/native/spa-node/client-node/adapter modules.
- **Integration role:** Optional compute/video processing profile enabled only when Vulkan build option is on (per Meson).
- **Risks:** Hardcoded version string in comment (`"0.3.77"`) may drift from actual build version; GPU/Vulkan driver availability is required.
- **Study notes:** Cross-check with Meson `build_vk` gating and alias generation for `pipewire-vulkan`.

### `sources/multimedia/pipewire/src/daemon/pipewire.c`
- **Purpose:** Main daemon entrypoint executable (`pipewire`), handling CLI/options, context creation, and lifecycle.
- **Important symbols/config:** `do_quit` signal handler, `show_help`, CLI options (`-c`, `-v`, `-P`, `--version`), default config name derived from executable basename (`argv[0] + ".conf"`), `pw_properties_update_string_checked` with syntax error location.
- **Dependencies:** libpipewire (`pw_init`, loop/context/properties), SPA debug utils, libc signal/getopt/locale; environment var `PIPEWIRE_INTERNAL=1`.
- **Integration role:** Runtime launcher for all config variants and aliases (`pipewire-pulse`, `pipewire-avb`, etc.) via basename-driven default config selection.
- **Risks:** Alias naming directly affects chosen default config; malformed `-P` string aborts startup; failures in loop/context creation terminate daemon.
- **Study notes:** Key behavior: symlinked executable name controls config default, which explains Meson alias strategy.

### `sources/multimedia/pipewire/src/daemon/pipewire.conf.in`
- **Purpose:** Full-featured default daemon configuration template.
- **Important symbols/config:** Extensive `context.properties`, VM-specific `context.properties.rules`, broad `context.spa-libs`, large conditional `context.modules` set (RT, scheduler, protocol-native, profiler, metadata, spa factories, portal/access, adapter/link-factory, session-manager, x11-bell, jackdbus-detect), `context.objects` dummy/freewheel drivers, `context.exec` session-manager and optional `pipewire-pulse`.
- **Dependencies:** Most core PipeWire modules and many SPA plugins (ALSA, V4L2, libcamera, BlueZ, filters, AEC, etc.); substituted paths/toggles from Meson.
- **Integration role:** Canonical server profile used for normal PipeWire system operation.
- **Risks:** Many condition flags mean behavior depends on externally supplied properties; wrong RT or access settings can degrade performance/security; session-manager exec path is build-time-sensitive.
- **Study notes:** Treat as authoritative reference for module taxonomy and startup orchestration.

### `sources/multimedia/pipewire/src/daemon/pipewire.desktop.in`
- **Purpose:** Desktop autostart entry to launch `pipewire`.
- **Important symbols/config:** `Exec=pipewire`, GNOME/KDE autostart phase hints.
- **Dependencies:** Desktop environment honoring XDG autostart and installed daemon binary in PATH.
- **Integration role:** Session startup integration for user environments (though currently commented out in Meson install block).
- **Risks:** If not installed/validated by build, file may be unused; autostart timing can race with service-managed startup.
- **Study notes:** Compare against systemd user unit strategy to determine actual startup path in this tree.

