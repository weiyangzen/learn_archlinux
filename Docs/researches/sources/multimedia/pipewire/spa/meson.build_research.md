# Research: sources/multimedia/pipewire/spa/meson.build

Source group: `group-025544-35fd4d7bf48f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/meson.build`

### Purpose
Defines how PipeWire’s SPA layer is exposed as a Meson dependency (`spa_dep`), publishes pkg-config metadata, resolves optional backend/plugin dependencies, sets feature macros in `cdata`, and conditionally builds subtrees (`plugins`, `tools`, `tests`, `examples`, `lib`).

### Important symbols and configuration
- `spa_dep`: exported dependency with include dirs, `atomic_dep`, version `spaversion`, and plugin path variables (`plugindir`, `datadir`).
- `spa_inc_dep`: include-only dependency variant.
- `meson.override_dependency('lib@0@'.format(spa_name), spa_dep)`: makes internal Meson dependency resolution use this SPA dep.
- `pkgconfig.generate(...)`: emits `libspa` pkg-config with compile flags and installed/uninstalled plugin-dir variables.
- `get_option('spa-plugins').allowed()`: gates plugin dependency probing and `subdir('plugins')`.
- `cdata.set(...)` feature flags: e.g. `HAVE_ALSA_UMP`, `HAVE_SPANDSP`, `HAVE_LIBUDEV`, `HAVE_ALSA_COMPRESS_OFFLOAD`, `HAVE_SPA_PLUGINS`.

### Dependency handling highlights
- Core/early: JACK (`jack_dep`) summary output.
- ALSA path: `alsa >=1.2.6`, plus version check for UMP support (`>=1.2.11`).
- BlueZ stack: requires a bundle (`sbc`, `bluez`, `glib/gio`, `dbus_dep`, `mathlib`) when enabled; strict error if explicitly enabled and any missing.
- Bluetooth codecs/backend optionals: LDAC (enc/abr/dec with fallback library name check), aptX, AAC, LC3plus, Opus, LC3, optional ModemManager and spandsp PLC.
- Other optional backends/features: Vulkan (dep + header assert), libcamera, libudev, libmysofa, lilv/LV2, EBUR128, ffmpeg (`avfilter_dep`), ONNX Runtime.

### Integration role
- Acts as the SPA build “hub” connecting global options to compile-time feature flags and plugin subtree inclusion.
- Feeds downstream consumers via Meson dependency override and pkg-config metadata.
- Ensures configure-time summaries for backend/codec visibility.

### Risks and caveats
- Heavy reliance on externally defined symbols (`cc`, `mathlib`, `dbus_dep`, `opus_dep`, `avfilter_dep`, `atomic_dep`, `spa_name`, `spaversion`, `cdata`); missing parent definitions will break configure.
- `allowed()` vs `enabled()` semantics are subtle; mis-set Meson options can silently disable features or trigger hard errors.
- BlueZ dependency loop hard-fails only in explicit-enable mode; in auto mode, feature may drop out without build failure.
- LDAC decoder fallback probes alternate library naming; packaging variance can still cause false negatives.

### Study notes
- This file is primarily configure-time logic, not build rules for individual plugin sources.
- To understand actual plugin compilation/linking, follow `subdir('plugins')`.
- For option behavior, inspect project `meson_options.txt` (especially `feature`-typed options controlling `allowed/enabled/disabled`).

