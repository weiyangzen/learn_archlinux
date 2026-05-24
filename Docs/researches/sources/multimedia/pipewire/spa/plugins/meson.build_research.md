# Research: sources/multimedia/pipewire/spa/plugins/meson.build

Source group: `group-025564-a93c0295e549`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/plugins/meson.build`

### Purpose
Top-level Meson dispatcher for SPA plugin subdirectories. It conditionally includes plugin modules based on feature options, dependency detection, platform constraints, and header checks.

### Important symbols / configuration
- `get_option('<name>').allowed()` gates optional plugin families:
  - `audioconvert`, `audiomixer`, `control`, `audiotestsrc`, `support`, `test`, `videoconvert`, `videotestsrc`, `volume`.
- AVB gate:
  - `get_option('avb').require(host_machine.system() == 'linux', ...)`
  - Enforces Linux-only AVB before allowing `subdir('avb')`.
- Dependency-based gates:
  - `alsa_dep.found()` -> `alsa`
  - `bluez_deps_found` -> `bluez5`
  - `avcodec_dep.found()` -> `ffmpeg`
  - `jack_dep.found()` -> `jack`
  - `libcamera_dep.found()` -> `libcamera`
  - `have_vulkan` -> `vulkan`
- V4L2 detection:
  - `v4l2_header_found = cc.has_header('linux/videodev2.h', required: get_option('v4l2'))`
  - Adds backend summary lines and includes `subdir('v4l2')` only if header exists.
- Always included (no condition):
  - `subdir('aec')`
  - `subdir('filter-graph')`

### Dependencies
- Build-time Meson options (`avb`, `v4l2`, etc.).
- External deps/flags computed earlier in project scope (`alsa_dep`, `avcodec_dep`, `jack_dep`, `libcamera_dep`, `bluez_deps_found`, `have_vulkan`, `cc`).

### Integration role
Acts as the plugin composition hub for SPA multimedia backends/effects. It decides which plugin trees are compiled into the PipeWire SPA plugin set for the current host and dependency environment.

### Risks / caveats
- Feature availability is highly environment-dependent; missing deps silently exclude plugins.
- AVB is explicitly Linux-only; non-Linux builds cannot include it even if requested.
- V4L2 “enabled” summary mirrors header presence directly; may be interpreted as full feature readiness though it only checks header availability.
- Unconditional `aec` and `filter-graph` mean failures in those subdirs can block plugin build regardless of optional feature choices.

### Study notes
- Trace where each dependency variable is defined (likely parent `meson.build`) to understand full enable/disable behavior.
- Review project `meson_options.txt` for option types/defaults/auto behavior (`allowed()` semantics).
- Compare this dispatcher with sibling plugin directory `meson.build` files to map exact produced targets and install paths.

