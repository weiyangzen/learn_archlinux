# Research: sources/multimedia/alsa-utils/alsactl/init/Makefile.am

Source group: `group-023219-f0cdf984d4f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/alsactl/init/00main`
- Purpose: top-level `alsactl init` dispatcher and control-flow graph for command modes and hardware init paths.
- Important symbols/config:
- `CONFIG{sysfs_device}` probes two sysfs paths (`/class/sound/card.../device` then fallback `/class/sound/controlC.../device`) for later `ATTR{}` reads.
- `ENV{CMD}` routes to `help`, `info`, `default`, `test`; unknown commands emit `ERROR`.
- `RESULT` state machine: starts `unknown`, may become `skip`/`true`/`false`.
- Driver routing: `CARDINFO{driver}` -> `hda`, `ca0106`, `test`; else postinit + generic fallback.
- Exit semantics: success (`RESULT=="true"`), or fallback init (`INCLUDE="default"`) then `EXIT="99"`.
- Dependencies: depends on included rule files (`preinit/`, `postinit/`, `hda`, `ca0106`, `default`, etc.) and runtime card/sysfs metadata.
- Integration role: orchestration layer coordinating vendor-specific rules, extension hooks, and fallback policy.
- Risks:
- Unknown/new drivers fall into generic defaults, potentially suboptimal gain/mute behavior.
- Correct operation depends on included snippets setting `RESULT` consistently.
- Study notes: this file defines lifecycle hooks (`preinit`/`postinit`) and all high-level branch points; read first when debugging init behavior.

### `sources/multimedia/alsa-utils/alsactl/init/Makefile.am`
- Purpose: build/install manifest for init rule scripts.
- Important symbols/config:
- `init_files` list: `00main default help info test hda ca0106`.
- `alsainitdir = $(datadir)/alsa/init`; `alsainit_DATA = $(init_files)` installs scripts as data.
- `EXTRA_DIST` ensures distribution tarball includes all init files.
- Dependencies: Automake install machinery and `datadir`.
- Integration role: ensures runtime lookup paths contain the same scripts that `00main` includes.
- Risks: if a new script is added but omitted here, runtime include can fail after install/package.
- Study notes: treat `init_files` as the canonical packaged set.

### `sources/multimedia/alsa-utils/alsactl/init/ca0106`
- Purpose: device-specific mixer initialization for `CA0106` driver.
- Important symbols/config:
- Starts with `CTL{reset}="mixer"` then writes named playback/capture controls with concrete dB/on/off values.
- Sets capture source to `Mic`, gain to `6dB`, and mic/line mode.
- Optional AC97 branch checks `AC97 Line Capture Volume` existence via `PROGRAM!="__ctl_search"` and configures AC97-specific controls.
- Ends with `RESULT="true", EXIT="return"`.
- Dependencies: `00main` driver match (`CARDINFO{driver}=="CA0106"`), control names existing on target card.
- Integration role: bypasses generic defaults with known-good CA0106 tuning.
- Risks:
- Hardcoded control names/values may miss variant naming.
- Uses both `CTL{value}` and `CTL{values}` patterns; parser behavior must match expected control type.
- Study notes: good example of “best-effort optional block” using search+label for hardware variants.

### `sources/multimedia/alsa-utils/alsactl/init/default`
- Purpose: generic fallback mixer policy when no successful hardware-specific profile is applied.
- Important symbols/config:
- Baseline env vars: playback/capture targets (`ppercent/cpercent`, `pvolume/cvolume`), `has_pmaster_vol` flag.
- Repeated pattern: `CTL{reset}="mixer"` -> search by common control names -> write conservative defaults.
- If master playback exists, downstream per-output volumes are pushed to max (`0dB`/`100%`) to avoid double attenuation.
- Special-case HDA dB ranges for PCM before writing defaults.
- Capture path enables source selection preferring `Internal Mic` then `Mic`, plus mic boost toggles.
- Dependencies: many `PROGRAM!="__ctl_search"` / `CTL{do_search}` probes; relies on ALSA control naming conventions.
- Integration role: universal safety net called directly (`CMD=default`) or by `00main` fallback path.
- Risks:
- Very name-driven; uncommon mixer labels may remain unconfigured.
- “Audible by default” choices can still be too loud/quiet for some hardware.
- Large rule volume increases maintenance burden and risk of inconsistent behavior across controls.
- Study notes: core fallback heuristics are encoded via repeated search/write templates; refactoring requires preserving these probe semantics.

### `sources/multimedia/alsa-utils/alsactl/init/hda`
- Purpose: narrow quirk database for `HDA-Intel` using mixer/vendor/device matching.
- Important symbols/config:
- Match gates:
- `Realtek ALC880` + `0x1025:0x0070` -> `Acer Travelmate 8100`.
- `AD1984` + `0x17aa:0x20ac` -> `Lenovo T61`.
- Default branch immediately sets `RESULT="false"` and returns.
- Per-model blocks program playback/capture controls and set `RESULT="true"`.
- Dependencies: exact `CARDINFO{mixername}` and `ATTR{subsystem_*}` values.
- Integration role: attempted before generic fallback for HDA cards; only handles known legacy models.
- Risks:
- Extremely small whitelist; most HDA hardware will fall through to fallback.
- Exact-string matching can break with slight identification differences.
- Study notes: this is intentionally conservative; expansion requires robust hardware ID validation.

### `sources/multimedia/alsa-utils/alsactl/init/help`
- Purpose: prints command usage text for `alsactl init` script modes.
- Important symbols/config: `PRINT` lines enumerate `(not set)`, `default`, `help`, `info`, `test`.
- Dependencies: invoked by `00main` when `ENV{CMD}=="help"`.
- Integration role: user-facing discoverability for available command entry points.
- Risks: documentation drift if new commands are added in `00main` but not listed here.
- Study notes: keep synchronized with dispatch conditions in `00main`.

### `sources/multimedia/alsa-utils/alsactl/init/info`
- Purpose: diagnostic dump of card identity and selected sysfs attributes.
- Important symbols/config:
- Prints all key `CARDINFO{...}` fields.
- Conditionally prints `ATTR{...}` fields when present (bus/class/driver/vendor/device/subsystem ids).
- Dependencies: `00main` `CMD=info` branch, valid sysfs path setup in `00main`.
- Integration role: primary introspection tool for creating new hardware-specific init rules.
- Risks: missing/unreadable sysfs attrs reduce diagnostic completeness.
- Study notes: use this output to derive stable match predicates for new `hda`-style entries.

### `sources/multimedia/alsa-utils/alsactl/init/test`
- Purpose: parser/runtime self-test script for CTL operations and helper programs.
- Important symbols/config:
- Exercises `CTL` field read/write, `CTL{reset}`, search/count operations, and `__ctl_search` behaviors.
- Prints detailed snapshots of first mixer elements (`do_search N`) and performs write tests.
- Contains intentional error trigger (`PROGRAM="__just_test"`) with “Ignore following error” message.
- Uses labels (`skip_switch_search`, `skip_first_ten_search`) for control-flow around failed probes.
- Dependencies: parser internals, test helper programs (`__ctl_search`, `__just_test`), live mixer element availability.
- Integration role: debugging aid for init DSL semantics rather than production init policy.
- Risks:
- Output and checks are environment-dependent; not deterministic across hardware.
- Apparently inconsistent assertion (`CTL{do_search 3}!="3"`) may be deliberate but is a potential fragility point.
- Study notes: useful for understanding DSL execution semantics and side effects before editing production init rules.

