# Research: sources/gaming/mangohud/data/io.github.flightlessmango.mangohud.metainfo.xml

Source group: `group-017894-f681327dfd7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/data/MangoHud.conf`
- **Purpose:** Canonical example/default runtime config for MangoHud; documents almost all tunables and also serves as a working baseline.
- **Important symbols/config:** Active (uncommented) defaults here include `gpu_stats`, `cpu_stats`, `fps`, `frametime`, `throttling_status`, `frame_timing`, and `text_outline`. Most other features are opt-in via uncommenting or env override.
- **Override model:** File-level settings can be superseded by `MANGOHUD_CONFIG` (inline key/value list), and some behavior can be controlled by related env vars referenced elsewhere (e.g., config file selection).
- **Dependencies:** GPU/CPU telemetry backends, graphics API hooks (Vulkan/OpenGL), optional Gamescope signals (`fsr`, `hdr`, `refresh_rate`, `debug`), optional ftrace access (`/sys/kernel/tracing` permissions), media metadata sources, and network interfaces for throughput display.
- **Integration role:** Used as installed example (`MangoHud.conf.example`) and as reference for per-app/per-user configs; acts as the schema-by-convention for frontend HUD composition, logging, and benchmarking output.
- **Risks:** Conflicting/overlapping options (e.g., `fps_only` with broader layouts), unsupported metric sources on some hardware, high overhead from dense graphs/metrics, glyph-range/font settings causing memory pressure or missing glyphs, and privileged tracefs/ftrace requirements.
- **Study notes:** Treat this as the authoritative option catalog; map options into categories (performance, visual, interaction, logging) and test toggles incrementally to isolate API/game-specific regressions.

## `sources/gaming/mangohud/data/io.github.flightlessmango.mangohud.metainfo.xml`
- **Purpose:** AppStream metadata for software centers/package tooling.
- **Important symbols/config:** `<id>io.github.flightlessmango.mangohud</id>`, type `generic`, licenses (`CC0-1.0` metadata, `MIT` project), screenshots, homepage/bugtracker/donation URLs, `<provides><binary>mangohud</binary>`.
- **Dependencies:** Consumed by AppStream tooling (`appstreamcli validate`) and distro metadata pipelines; screenshot URLs depend on GitHub-hosted assets.
- **Integration role:** Enables discoverability, categorization (`Utility`, `Game`), and presentation in GUI package managers.
- **Risks:** Remote screenshot links can drift; metadata and project licenses differ by design and must not be conflated; stale URLs degrade storefront quality.
- **Study notes:** Keep this synchronized with packaging identity, binary names, and docs/manpage claims.

## `sources/gaming/mangohud/data/io.github.flightlessmango.mangohud.svg`
- **Purpose:** Scalable application icon installed for AppStream/desktop integration.
- **Important symbols/config:** Root `viewBox="-6.468 0 86.038221 86.038221"`, Inkscape-authored metadata, clip paths (`clipPath2486`, `clipPath2344`), layered path geometry, background `#fffae3`.
- **Dependencies:** SVG rendering support in desktop/icon theme stack; referenced by metainfo and installed into hicolor scalable app icons.
- **Integration role:** Visual identity for package listings and app metadata consumers.
- **Risks:** Large/complex path data may complicate manual edits; embedded authoring metadata adds noise for diff review; license metadata in SVG (CC BY 4.0) should remain consistent with redistribution expectations.
- **Study notes:** If modifying, use vector tooling (Inkscape) and verify rendering at small icon sizes; avoid hand-editing path-heavy segments unless necessary.

## `sources/gaming/mangohud/data/mangoapp.1`
- **Purpose:** Manpage for `mangoapp`, describing Gamescope-oriented overlay mode.
- **Important symbols/config:** Explains `mangoapp` as transparent OpenGL app with built-in MangoHud, intended to run alongside target app inside `gamescope`.
- **Dependencies:** Relies on Gamescope runtime behavior and MangoHud internals; usage assumes shell script orchestration (`app & mangoapp` then `gamescope ./run.sh`).
- **Integration role:** User-facing operational guidance for non-injection overlay path, especially compatibility workaround scenarios.
- **Risks:** Workflow can be misunderstood (process ordering/backgrounding); compatibility claims are contextual and may vary by app/port.
- **Study notes:** Cross-check wording against current `mangoapp` implementation flags and Gamescope feature expectations.

## `sources/gaming/mangohud/data/mangohud.1`
- **Purpose:** Primary CLI manpage for enabling MangoHud via wrapper/env vars.
- **Important symbols/config:** `mangohud [--dlsym] COMMAND`, `MANGOHUD=1` for Vulkan path, `MANGOHUD_DLSYM=1` or `--dlsym` for some OpenGL apps, config precedence list, `MANGOHUD_CONFIGFILE`, `MANGOHUD_CONFIG`.
- **Dependencies:** Dynamic loader preloading behavior (`ld`/`LD_PRELOAD` path implied), Vulkan/OpenGL app launch contexts, XDG config layout.
- **Integration role:** Defines user contract for launch methods, config resolution priority, and common launcher integrations (Steam/Lutris).
- **Risks:** Loader-hooking edge cases across distros/runtimes; config precedence misunderstandings can cause “settings ignored” reports; OpenGL dlsym path may be app-specific.
- **Study notes:** Treat this as operational truth for support docs; validate examples against current binary behavior and env parsing.

## `sources/gaming/mangohud/data/meson.build`
- **Purpose:** Build/install script for data assets (manpages, config examples, metainfo, icon) plus optional metadata validation test.
- **Important symbols/config:** `man1dir`, `datadir`, `metainfo_file`, `icon_file`; conditional `appstreamcli` test gated by `get_option('tests')`; conditional `mangoapp.1` install gated by `get_option('mangoapp')`; renamed installs (`MangoHud.conf.example`, `presets.conf.example`).
- **Dependencies:** Meson options (`tests`, `mangoapp`), `appstreamcli` binary for validation, standard install dirs (`mandir`, `datadir`).
- **Integration role:** Connects source data files to packaging outputs and CI-style metadata checks.
- **Risks:** Missing `appstreamcli` reduces validation coverage; install path assumptions can diverge across distro packaging conventions; option-gated manpage install can desync docs vs built binaries.
- **Study notes:** Verify Meson options in top-level build config and ensure packaging scripts include doc/install tags as expected.

## `sources/gaming/mangohud/data/presets.conf`
- **Purpose:** Defines named preset blocks for quick HUD layout switching.
- **Important symbols/config:** `[preset 1]` uses `no_display`; `[preset 2]` creates FPS-focused minimal view (`fps_only=1`, disables cpu/gpu stats and frametime).
- **Dependencies:** Parsed by MangoHud preset system and linked to runtime preset toggle behavior (e.g., keybind cycling from main config).
- **Integration role:** Ships example presets complementing the main config example for fast user onboarding.
- **Risks:** Preset semantics can conflict with manual toggles or active config state; minimal preset set may not reflect newer metrics/features.
- **Study notes:** Good entry point for understanding preset grammar; expand cautiously and test toggle transitions for state consistency.

