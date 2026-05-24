# Research: sources/multimedia/alsa-ucm-conf/ucm2/README.md

Source group: `group-022917-61c8d7483b69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/DEBUG.md`
- Purpose: Operator-facing troubleshooting guide for validating ALSA UCM2 mappings against real hardware behavior.
- Important symbols/configuration: Key UCM fields are `PlaybackPCM`, `JackControl`, `PlaybackMixerElem`; guidance emphasizes matching these to `aplay/arecord`, `amixer`, and `alsamixer` outputs.
- Dependencies: ALSA userspace tools (`alsaucm`, `amixer`, `alsamixer`, `aplay`, `arecord`, `speaker-test`, `alsa-info.sh`) plus PipeWire/WirePlumber (`spa-acp-tool`, `wireplumber`, `systemctl --user`).
- Integration role: Serves as the practical validation loop for UCM definitions selected through `ucm.conf` lookup logic; bridges static config and runtime profile/device activation.
- Risks: Docs rely on manual card/device substitution and service restart discipline; stale sound-server state can mislead tests. There is at least one likely typo (`capture -l` should be `arecord -l`), which can confuse users.
- Study notes: Most failures are framing problems (wrong PCM/jack/mixer binding) rather than ALSA core bugs. For virtual/private `_ucm*` names, guide clarifies how to test via prefix removal or `_alibcfg` export.

### `sources/multimedia/alsa-ucm-conf/ucm2/README.md`
- Purpose: Explains UCM2 repository layout and card-to-config lookup naming conventions.
- Important symbols/configuration: Distinguishes `conf.d/` (hardware cards) vs `conf.virt.d/` (virtual cards), with include-only libraries under `platforms/`, `codecs/`, `dsps/`.
- Dependencies: Relies on ALSA card metadata from `/proc/asound/cards` and sysfs driver links under `/sys/class/sound/...`; references `use-case.h` for syntax/value definitions.
- Integration role: Conceptual map for authoring and placing `.conf` files so `ucm.conf` can discover them deterministically.
- Risks: Misnaming by “UCM card name” instead of ALSA/kernel driver name leads to lookup misses. The file warns old non-`conf.d` paths may be invalidated.
- Study notes: This is the policy layer; `ucm.conf` is the mechanism layer. Keep both aligned when adding new hardware profiles.

### `sources/multimedia/alsa-ucm-conf/ucm2/ucm.conf`
- Purpose: Top-level UCM dispatcher that defines runtime search paths and compatibility fallbacks (UCM2 primary, optional UCM1 legacy).
- Important symbols/configuration: `Syntax 4`; feature toggles via `Define.V1`, `Define.V2ConfD`, `Define.V2Module`, `Define.V2Name`; dynamic probes using `${CardNumber}`, `${CardDriver}`, `${CardLongName}`, `${OpenName}`, sysfs-derived kernel driver/module.
- Dependencies: Parsed by alsa-lib UCM engine; includes `/lib/generic.conf`; depends on ALSA-provided card variables and sysfs availability for fallback driver resolution.
- Integration role: Central resolver that decides which device-specific UCM file gets loaded, including virtual-card flow and obsolete compatibility branches.
- Risks: Empty/non-empty toggle semantics are easy to misconfigure. Obsolete paths (`V2Module`, `V2Name`) may cause ambiguity during migration. Fallbacks can mask packaging/layout errors by silently choosing secondary candidates.
- Study notes: Lookup order is the key behavior to memorize. Primary modern path is `conf.d/<driver>/...` for hardware and `conf.virt.d/<OpenName>.conf` for no-hw virtual cards; UCM1 probing is gated behind `V1`.

