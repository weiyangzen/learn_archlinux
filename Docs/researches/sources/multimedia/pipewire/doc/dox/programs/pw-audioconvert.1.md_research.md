# Research: sources/multimedia/pipewire/doc/dox/programs/pw-audioconvert.1.md

Source group: `group-025526-db2653fba500`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/doc/dox/programs/index.md`
- **Purpose:** Doxygen index page aggregating user-facing program manpages for PipeWire and SPA tools.
- **Important symbols/configuration:** `\page page_programs` and `\subpage page_man_*` links define documentation topology.
- **Dependencies:** Depends on all referenced subpages existing with matching page IDs.
- **Integration role:** Navigation hub for generated docs; determines discoverability of CLI tools.
- **Risks:** Broken refs if page IDs rename/remove; list can lag behind shipped binaries.
- **Study notes:** Use as canonical inventory when mapping PipeWire CLI surface area.

## `sources/multimedia/pipewire/doc/dox/programs/pipewire-pulse.1.md`
- **Purpose:** Manpage for `pipewire-pulse`, PulseAudio-compatible daemon on top of PipeWire.
- **Important symbols/configuration:** `--config` default `pipewire-pulse.conf`; env vars `PULSE_RUNTIME_PATH`, `XDG_RUNTIME_DIR`, `PULSE_LATENCY_MSEC` (client-side effect note is explicit).
- **Dependencies:** systemd service model, PipeWire core daemon, PulseAudio client behavior (`libpulse`).
- **Integration role:** Compatibility bridge for PulseAudio apps in PipeWire deployments.
- **Risks:** Misreading `PULSE_LATENCY_MSEC` as server tuning; socket-path env misconfiguration.
- **Study notes:** Cross-read with `pipewire-pulse.conf(5)` and module docs for operational tuning.

## `sources/multimedia/pipewire/doc/dox/programs/pipewire.1.md`
- **Purpose:** Primary daemon manpage for PipeWire media server.
- **Important symbols/configuration:** Core opts (`--config`, `--properties`), runtime settings metadata keys (`log.level`, `clock.*`), extensive `pipewire-env` variable matrix.
- **Dependencies:** `pipewire.conf`, metadata tool (`pw-metadata`), SPA modules/plugins, runtime env and systemd/journal context.
- **Integration role:** Central contract for server startup, runtime overrides, and environment-based behavior.
- **Risks:** Runtime metadata can bypass config constraints; env-variable sprawl increases misconfiguration risk.
- **Study notes:** Treat this as baseline for interpreting all other tools’ `--remote`, latency/rate, and plugin resolution behavior.

## `sources/multimedia/pipewire/doc/dox/programs/pw-audioconvert.1.md`
- **Purpose:** File-based audio conversion/effects utility using PipeWire components.
- **Important symbols/configuration:** Rate/format/channels/channel-map/blocksize; `--properties` accepts JSON or `@file`.
- **Dependencies:** `libsndfile` for format IO; PipeWire filter-graph/effect path.
- **Integration role:** Offline conversion/testing companion to real-time PipeWire graph tooling.
- **Risks:** Output format inferred from extension; channel-map/layout mismatch can silently alter routing.
- **Study notes:** Useful for validating format and conversion paths independent of live graph capture/playback.

## `sources/multimedia/pipewire/doc/dox/programs/pw-cat.1.md`
- **Purpose:** General playback/record tool family (`pw-cat`, `pw-play`, `pw-record`, MIDI/DSD aliases).
- **Important symbols/configuration:** Mode switches (`--playback`, `--record`, `--midi`, `--midi-clip`, `--dsd`, `--sysex`), stream properties (`--media-*`, `--target`, `--latency`, `--quality`, raw/container/format/channel controls).
- **Dependencies:** PipeWire server/session manager, `libsndfile`, external MIDI renderer for audible MIDI, native DSD hardware for DSF playback.
- **Integration role:** Swiss-army CLI for stream-level validation and data movement into/out of graph.
- **Risks:** MIDI docs explicitly non-rendering (easy user confusion); STDIN/STDOUT/container assumptions can fail by format.
- **Study notes:** Alias-driven defaults are important when reproducing behavior from command name alone.

## `sources/multimedia/pipewire/doc/dox/programs/pw-cli.1.md`
- **Purpose:** Interactive/non-interactive command shell for PipeWire object and remote management.
- **Important symbols/configuration:** Command groups for modules, remotes, node/device/link creation, params, permissions, destroy/send-command.
- **Dependencies:** Local embedded PipeWire instance plus remote instance connection model.
- **Integration role:** Low-level control/debug plane for graph/object lifecycle.
- **Risks:** Local-vs-remote scope is subtle (module load local only); object mutation commands can disrupt live graphs.
- **Study notes:** Variable-returning commands (`module var`, `remote var`, `node var`) are key for scripting sessions.

## `sources/multimedia/pipewire/doc/dox/programs/pw-config.1.md`
- **Purpose:** Inspect config search paths, fragments, and merged sections.
- **Important symbols/configuration:** Subcommands `paths`, `list [SECTION]`, `merge SECTION`; name/prefix selectors (`-n`, `-p`); formatting toggles (`-r`, colors).
- **Dependencies:** PipeWire config discovery logic (`pipewire.conf`, `pipewire-pulse.conf`, etc.).
- **Integration role:** Debugger for effective configuration state before runtime.
- **Risks:** Misinterpreting fragment order/merge output; color/newline options can affect parseability in scripts.
- **Study notes:** Essential first step when diagnosing “config ignored” reports.

## `sources/multimedia/pipewire/doc/dox/programs/pw-container.1.md`
- **Purpose:** Launch context that applies SecurityContext properties via temporary PipeWire socket.
- **Important symbols/configuration:** `--properties` JSON, `--remote`, `PIPEWIRE_REMOTE` injection when executing `PROGRAM`.
- **Dependencies:** SecurityContext extension API and target PipeWire instance.
- **Integration role:** Repro/simulation tool for container-like security behavior (e.g., Flatpak-style contexts).
- **Risks:** Shell quoting pitfalls for `PROGRAM`; long-running behavior until signal can surprise automation.
- **Study notes:** Good for permission/token comparison using `pw-dump` inside vs outside context.

## `sources/multimedia/pipewire/doc/dox/programs/pw-dot.1.md`
- **Purpose:** Export current graph to Graphviz `.dot`.
- **Important symbols/configuration:** Scope/detail flags (`--all`, `--smart`, `--detail`), layout flags (`--lr`, `--90`), output target.
- **Dependencies:** PipeWire remote; external Graphviz tooling for rendering.
- **Integration role:** Visual topology inspection aid for node/link debugging.
- **Risks:** “smart” filtering can hide relevant objects; stale snapshots if graph changes quickly.
- **Study notes:** Pair with `pw-link`/`pw-cli` when debugging unexpected auto-links.

## `sources/multimedia/pipewire/doc/dox/programs/pw-dump.1.md`
- **Purpose:** JSON state dump of full PipeWire object space.
- **Important symbols/configuration:** `--remote`, `--monitor` for change streams, color controls.
- **Dependencies:** PipeWire instance and JSON consumers.
- **Integration role:** Machine-readable introspection backbone for tooling/scripts.
- **Risks:** Monitor mode emits change arrays (consumer must handle streaming semantics).
- **Study notes:** Baseline source for object IDs referenced by many other tools.

## `sources/multimedia/pipewire/doc/dox/programs/pw-jack.1.md`
- **Purpose:** Run apps with PipeWire JACK-compat libraries via `LD_LIBRARY_PATH`.
- **Important symbols/configuration:** `-r` remote selection, verbosity/help.
- **Dependencies:** PipeWire JACK reimplementation libraries and target app dynamic linking.
- **Integration role:** Compatibility shim for JACK clients without full system replacement.
- **Risks:** No effect when system already globally replaced JACK libs; env-based behavior can vary across launch contexts.
- **Study notes:** Distinguish from true JACK server usage in troubleshooting.

## `sources/multimedia/pipewire/doc/dox/programs/pw-link.1.md`
- **Purpose:** List/create/destroy links between ports.
- **Important symbols/configuration:** Listing modes (`-o/-i/-l/-t`), monitor, IDs/verbose; connect flags (`--linger`, `--passive`, `--props`); disconnect by link-id or port pair.
- **Dependencies:** PipeWire port/node namespace and object IDs/names.
- **Integration role:** Fast operational tool for manual patching/routing of graph.
- **Risks:** Ambiguous port specs (name/path/alias/id) can cause wrong link target; passive/linger semantics may surprise.
- **Study notes:** Use `-I -v` first to stabilize identifiers before scripting connect/disconnect.

## `sources/multimedia/pipewire/doc/dox/programs/pw-loopback.1.md`
- **Purpose:** CLI frontend to create loopback nodes with module settings.
- **Important symbols/configuration:** capture/playback targets, channel map/count, latency/delay, capture/playback JSON props, naming/grouping.
- **Dependencies:** PipeWire loopback module and target devices/nodes.
- **Integration role:** Quick route duplication/monitoring bridge without editing daemon config.
- **Risks:** Latency+delay stacking can cause sync issues; wrong targets can create feedback loops.
- **Study notes:** Compare with persistent config-module and PulseAudio `module-loopback` approaches.

## `sources/multimedia/pipewire/doc/dox/programs/pw-metadata.1.md`
- **Purpose:** Query/set/delete shared metadata triplets on PipeWire objects.
- **Important symbols/configuration:** Positional `id key value type`; modes `--list`, `--monitor`, `--delete`; metadata namespace via `--name` (default `"default"`).
- **Dependencies:** Metadata objects on remote instance; consumers reacting to metadata keys.
- **Integration role:** Runtime control channel (including daemon settings object usage).
- **Risks:** Broad delete semantics can wipe unintended metadata; type/value mismatches can break consumers.
- **Study notes:** Critical for runtime tuning paths documented in `pipewire(1)`.

## `sources/multimedia/pipewire/doc/dox/programs/pw-mididump.1.md`
- **Purpose:** Print MIDI events from file or live PipeWire MIDI input stream.
- **Important symbols/configuration:** optional `FILE`, remote selector.
- **Dependencies:** PipeWire MIDI stream path or readable MIDI file.
- **Integration role:** Lightweight observability tool for MIDI event flow.
- **Risks:** No filtering/options beyond source selection; high event volume can flood stdout.
- **Study notes:** Useful for validating transport/event correctness before renderer debugging.

## `sources/multimedia/pipewire/doc/dox/programs/pw-mon.1.md`
- **Purpose:** Monitor object lifecycle/changes on instance.
- **Important symbols/configuration:** remote selector; color mode option (`--color`, `-N` alias behavior).
- **Dependencies:** PipeWire remote events.
- **Integration role:** Human-readable live watcher complementary to JSON `pw-dump --monitor`.
- **Risks:** Output format less structured for automation; long sessions can be noisy.
- **Study notes:** Good first-pass “is anything changing?” triage tool.

## `sources/multimedia/pipewire/doc/dox/programs/pw-profiler.1.md`
- **Purpose:** Capture processing timing profiles and generate gnuplot/SVG/HTML artifacts.
- **Important symbols/configuration:** requires server profiler module; output basename via `--output`.
- **Dependencies:** Profiler-capable server module, gnuplot toolchain for visualization.
- **Integration role:** Deep performance diagnostics using same base metrics as `pw-top`.
- **Risks:** Missing profiler module yields no useful capture; interpretation requires timing literacy.
- **Study notes:** Pair with `pw-top` for live symptom + postmortem artifact analysis.

## `sources/multimedia/pipewire/doc/dox/programs/pw-reserve.1.md`
- **Purpose:** Reserve/release-monitor devices via DBus `ReserveDevice1` protocol.
- **Important symbols/configuration:** `--name` (e.g., `AudioN`), `--release`, `--priority`, `--monitor`, app name.
- **Dependencies:** DBus reservation protocol participants (PipeWire/Pulse/JACK/others honoring spec).
- **Integration role:** Inter-process coordination for exclusive device ownership.
- **Risks:** Protocol compliance assumptions across apps; non-audio names not supported by PipeWire currently.
- **Study notes:** Valuable when debugging “device busy” conflicts across multiple audio servers.

## `sources/multimedia/pipewire/doc/dox/programs/pw-top.1.md`
- **Purpose:** Real-time TUI/batch statistics viewer for nodes/devices and graph load.
- **Important symbols/configuration:** Rich column semantics (`S`, `QUANT`, `RATE`, `WAIT`, `BUSY`, `W/Q`, `B/Q`, `ERR`, `FORMAT`), interactive keys, batch/filter options.
- **Dependencies:** PipeWire profiling/stat telemetry from remote instance.
- **Integration role:** Primary operational performance dashboard.
- **Risks:** Misreading timing ratios leads to wrong tuning decisions; counters reset locally with `c` only in viewer instance.
- **Study notes:** QUANT/RATE math and driver/follower distinction are core to correct diagnosis.

## `sources/multimedia/pipewire/doc/dox/programs/pw-v4l2.1.md`
- **Purpose:** Run command with V4L2 compatibility layer backed by PipeWire devices.
- **Important symbols/configuration:** preloaded shared library (`LD_PRELOAD` model), remote selection.
- **Dependencies:** PipeWire video devices and intercepted V4L2 library call paths.
- **Integration role:** Compatibility bridge for apps expecting V4L2.
- **Risks:** Preload-based interception can be fragile with static binaries or unusual loader setups.
- **Study notes:** Compare behavior with native V4L2 apps when debugging camera visibility issues.

## `sources/multimedia/pipewire/doc/dox/programs/spa-acp-tool.1.md`
- **Purpose:** Standalone debugger for ALSA Card Profile (ACP) probing logic.
- **Important symbols/configuration:** card selection, extra ACP properties, REPL commands for profiles/ports/devices/volume/mute.
- **Dependencies:** ALSA card access and SPA ACP code path.
- **Integration role:** Isolates ALSA profile issues without full PipeWire runtime.
- **Risks:** Interactive command surface is broad; easy to test wrong card/profile state.
- **Study notes:** High-value for root-causing incorrect card profile selection.

## `sources/multimedia/pipewire/doc/dox/programs/spa-inspect.1.md`
- **Purpose:** Inspect SPA plugin file, list factories, attempt instantiation.
- **Important symbols/configuration:** single `FILE` argument.
- **Dependencies:** Loadable SPA plugin shared objects and their dependencies.
- **Integration role:** Plugin-level sanity check prior to integration in daemon/runtime.
- **Risks:** Instantiation side effects or failures may depend on environment not reflected in simple inspection.
- **Study notes:** Start point for plugin discovery and factory naming verification.

## `sources/multimedia/pipewire/doc/dox/programs/spa-json-dump.1.md`
- **Purpose:** Convert SPA JSON syntax to standard JSON.
- **Important symbols/configuration:** reads optional `FILE` or stdin.
- **Dependencies:** SPA JSON parser; source config fragments.
- **Integration role:** Bridge utility for external tooling expecting strict JSON.
- **Risks:** Naming inconsistency in synopsis (`spa-json` vs filename `spa-json-dump`) may confuse usage.
- **Study notes:** Useful preprocessing step before generic JSON tooling/jq analysis.

## `sources/multimedia/pipewire/doc/dox/programs/spa-monitor.1.md`
- **Purpose:** Load SPA plugin and instantiate device for debugging.
- **Important symbols/configuration:** single plugin `FILE` argument.
- **Dependencies:** SPA device plugin and runtime dependencies.
- **Integration role:** Device-plugin smoke test outside full graph/session-manager flow.
- **Risks:** Limited to debugging context; success here may still differ under full daemon policy.
- **Study notes:** Pair with `spa-inspect` to separate factory-load issues from runtime device behavior.

## `sources/multimedia/pipewire/doc/dox/programs/spa-resample.1.md`
- **Purpose:** Test/debug PipeWire resampler on audio files.
- **Important symbols/configuration:** output rate/format, quality `0-14`, CPU flags (`--cpuflags` tied to `spa/support/cpu.h`).
- **Dependencies:** PipeWire resampler implementation and supported file IO path.
- **Integration role:** Focused validation tool for resampling quality/perf behavior.
- **Risks:** Test utility scope is narrow; results may not fully mirror live graph conditions.
- **Study notes:** Useful for controlled A/B quality and CPU-flag experiments.

