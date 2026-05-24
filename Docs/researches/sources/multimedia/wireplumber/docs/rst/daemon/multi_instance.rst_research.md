# Research: sources/multimedia/wireplumber/docs/rst/daemon/multi_instance.rst

Source group: `group-026346-5c4e2022cd5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/docs/rst/daemon/configuration.rst`
- Purpose: Top-level entry doc for daemon configuration; explains that WirePlumber behavior is driven by loaded components/profiles rather than monolithic daemon logic.
- Important symbols/configuration: `.. _daemon_configuration` anchor; `toctree` links to config subtopics (`conf_file`, `components_and_profiles`, `settings`, `alsa`, `bluetooth`, etc.).
- Dependencies: Depends on all referenced `configuration/*.rst` files existing and being included in Sphinx build.
- Integration role: Acts as navigation hub from daemon docs into concrete configuration semantics.
- Risks: If any toctree target is renamed/missing, docs navigation/build quality degrades.
- Study notes: Core mental model is “config selects profile -> profile loads components -> components implement runtime behavior”.

### `sources/multimedia/wireplumber/docs/rst/daemon/installing.rst`
- Purpose: Build/install guide for WirePlumber from source.
- Important symbols/configuration: Meson options `-Dintrospection`, `-Ddocs`, `-Dmodules`, `-Ddaemon`, `-Dtools`, `-Dsystem-lua`, `-Dsystemd*`; install/uninstall via `ninja -C build install|uninstall`.
- Dependencies: Runtime/build deps called out: `GLib >= 2.68`, `PipeWire >= 1.0`, `Lua 5.3/5.4` (or bundled), optional `doxygen`, `g-ir-scanner`, `Sphinx`, `sphinx-rtd-theme`, `breathe`.
- Integration role: Defines how packaging/build systems should produce daemon, modules, docs, and systemd units.
- Risks: Option coupling (`daemon/tools` require `modules=true`) can surprise CI; `auto` modes create environment-dependent outputs.
- Study notes: Good source for reproducible builds; pinning options avoids host variance.

### `sources/multimedia/wireplumber/docs/rst/daemon/locations.rst`
- Purpose: Canonical lookup-order doc for config, fragments, scripts/data, and modules.
- Important symbols/configuration: Env overrides `WIREPLUMBER_CONFIG_DIR`, `WIREPLUMBER_DATA_DIR`, `WIREPLUMBER_MODULE_DIR`, plus PipeWire-side `SPA_PLUGIN_DIR`, `PIPEWIRE_MODULE_DIR`; fragment convention `wireplumber.conf.d/*.conf`; reverse-priority fragment merge behavior.
- Dependencies: XDG Base Directory variables, Meson compile-time dirs (`$sysconfdir`, `$datadir`, `$libdir`), PipeWire module search behavior.
- Integration role: Critical for distro defaults vs admin/user overrides and for uninstalled/developer runs.
- Risks: Precedence/ordering mistakes can silently load wrong config; override env vars fully disable default paths; doc contains likely typo `$syscondir` (should be `$sysconfdir`).
- Study notes: Distinguish two orders: main config lookup (high->low), fragments merge (low->high across roots, then alphanumeric inside each root).

### `sources/multimedia/wireplumber/docs/rst/daemon/logging.rst`
- Purpose: Full logging model and control surface for WirePlumber + delegated PipeWire logs.
- Important symbols/configuration: `WIREPLUMBER_DEBUG=[<topic pattern>:]<level>,...`; levels `F/E/W/N/I/D/T` with numeric mapping `0..5`; runtime control via `wpctl set-log-level` and `pw-metadata ... log.level`; static config via `context.properties { log.level = "..." }`.
- Dependencies: WirePlumber log handler behavior, `wpctl`, `pw-metadata`, GLib and PipeWire logging ecosystems.
- Integration role: Primary operational debugging reference, including startup-time logging via config fragments.
- Risks: Confusion between `WIREPLUMBER_DEBUG` and `PIPEWIRE_DEBUG`/`G_MESSAGES_DEBUG`; high-volume `T` tracing can overwhelm logs/perf.
- Study notes: Topic globbing (`*`, `?`) enables narrow debugging; default behavior is effectively notice-and-above (`F/E/W/N`).

### `sources/multimedia/wireplumber/docs/rst/daemon/meson.build`
- Purpose: Registers daemon RST docs into Sphinx input list and includes configuration subdir.
- Important symbols/configuration: `sphinx_files += files(...)` contains `installing.rst`, `running.rst`, `configuration.rst`, `locations.rst`, `logging.rst`, `multi_instance.rst`; `subdir('configuration')`.
- Dependencies: Meson docs build pipeline and corresponding files on disk.
- Integration role: Build-system glue ensuring daemon docs are discoverable/compiled.
- Risks: Comment indicates manual synchronization requirement; adding doc files without updating this list can orphan docs from build output.
- Study notes: This file is the effective “docs index enrollment” point for the daemon subsection.

### `sources/multimedia/wireplumber/docs/rst/daemon/multi_instance.rst`
- Purpose: Explains multi-instance architecture and profile-based process split.
- Important symbols/configuration: CLI `wireplumber --profile=<name>`; predefined profiles `policy`, `audio`, `bluetooth`, `video-capture`, and aggregate `main`; systemd template unit usage `wireplumber@<profile>`.
- Dependencies: Profile definitions in `wireplumber.conf`; systemd user services.
- Integration role: Operational guidance for isolating responsibilities (policy vs monitors) for robustness/security.
- Risks: Running `main` alongside split profiles causes conflicts/undefined behavior; profile overlap can duplicate actions.
- Study notes: Version migration note is important: 0.4 template arg was config filename; 0.5 uses profile name.

### `sources/multimedia/wireplumber/docs/rst/daemon/running.rst`
- Purpose: Runtime operations guide: normal systemd startup, uninstalled/debug execution, and replacing legacy `pipewire-media-session`.
- Important symbols/configuration: `systemctl --user --now enable wireplumber`; PipeWire co-build option `-Dsession-managers="[ 'wireplumber' ]"`; uninstalled helper `./wp-uninstalled.sh wireplumber`; `pipewire.conf` `context.exec` edits.
- Dependencies: systemd (or equivalent service ordering), PipeWire runtime, possible legacy `pipewire-media-session`.
- Integration role: Bridges install/build docs with real process lifecycle and migration procedures on older systems.
- Risks: Concurrent session managers (WirePlumber + pipewire-media-session) create conflicts; editing `pipewire.conf` incorrectly can break startup.
- Study notes: Doc clearly separates modern systemd path from legacy/manual replacement path; useful for distro-specific troubleshooting.

