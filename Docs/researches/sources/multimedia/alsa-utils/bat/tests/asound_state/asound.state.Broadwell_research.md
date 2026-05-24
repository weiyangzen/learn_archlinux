# Research: sources/multimedia/alsa-utils/bat/tests/asound_state/asound.state.Broadwell

Source group: `group-023230-42fdf4aef581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/bat/tests/asound_state/Makefile.am`
- **Purpose:** Declares which canned ALSA state files are shipped with this BAT test data directory.
- **Important symbols/config:** `alsabat_cfg_files` lists `asound.state.Broadwell`, `asound.state.Haswell`, `asound.state.Skylake`; `EXTRA_DIST` ensures these are included in release tarballs even though they are not generated build outputs.
- **Dependencies:** Automake distribution semantics (`EXTRA_DIST`) and downstream test logic that expects these files to exist.
- **Integration role:** Acts as packaging glue so BAT test fixtures are present in source distributions and CI environments.
- **Risks:** If a new fixture is added but not appended here, tests may pass in-tree but fail from distributed tarballs.
- **Study notes:** Verify whether test drivers enumerate files dynamically or assume this exact architecture list.

### `sources/multimedia/alsa-utils/bat/tests/asound_state/asound.state.Broadwell`
- **Purpose:** Snapshot fixture of ALSA controls for a Broadwell-era system, used as stable test input.
- **Important symbols/config:** Two cards are modeled: `state.HDMI` and `state.PCH`; HDMI includes three PCM endpoints (`device 3/7/8`) with IEC958 controls (`Con Mask`, `Pro Mask`, `Default`, `Switch`), jack detect booleans, ELD bytes, and playback channel maps; PCH includes analog mixer/capture controls, `Loopback Mixing`, jack status, PCM/Digital capture volumes with TLV/db metadata.
- **Dependencies:** Parsed by ALSA state tooling conventions (`state.*`, `control.*`, `iface`, `comment` metadata); test code likely depends on control names/types/counts and per-device indexing.
- **Integration role:** Provides a realistic multi-output HDMI + analog codec baseline, including both connected (`count 36` ELD) and disconnected (`count 0`) HDMI ports.
- **Risks:** Highly hardware-specific values (ELD payloads, dB values, jack states) can become brittle if tests assert exact bytes instead of schema; duplicated IEC958 blocks across indices are easy to drift accidentally.
- **Study notes:** Compare expected invariants vs variable fields: control presence/order/type should be stable, while runtime-like fields (`volatile` ELD, jack booleans) are inherently less portable.

### `sources/multimedia/alsa-utils/bat/tests/asound_state/asound.state.Haswell`
- **Purpose:** ALSA state fixture for Haswell hardware profile.
- **Important symbols/config:** Same two-card structure (`HDMI`, `PCH`), but HDMI has two PCM outputs (`3`, `7`) rather than three; includes ELD bytes for both; PCH differs from Broadwell with `Internal Mic Boost Volume` and `Internal Mic Phantom Jack`, and no `Loopback Mixing` or mic playback controls in this fixture.
- **Dependencies:** Same ALSA state-file grammar and test parser expectations as other fixtures.
- **Integration role:** Supplies a second platform variant to exercise control-set differences across Intel generations/codec topologies.
- **Risks:** Cross-platform tests that over-assume one topology (e.g., fixed HDMI port count or fixed control names) may fail on this fixture; ELD hex strings are opaque and hard to review.
- **Study notes:** Useful contrast case for schema evolution: capture which controls are optional vs mandatory in BAT assertions.

### `sources/multimedia/alsa-utils/bat/tests/asound_state/asound.state.Skylake`
- **Purpose:** ALSA state fixture for a Skylake profile, combining PCH and HDMI controls within a single `state.PCH` block.
- **Important symbols/config:** Contains analog mixer/capture controls plus HDMI jack/IEC958/ELD controls for `pcm=3/7/8`; includes indexed IEC958 blocks (`index 0/1/2`), ELD for two connected outputs and one empty, three playback channel maps, and user-writable `PCM Playback Volume`/`Digital Capture Volume`.
- **Dependencies:** ALSA control naming/index conventions are critical because this file mixes subsystems in one state namespace.
- **Integration role:** Serves as the most comprehensive fixture in this set, stressing parser handling of large control counts and mixed analog/digital paths.
- **Risks:** Large monolithic control list increases maintenance error risk (misnumbered `control.N`, wrong `index` pairing, inconsistent device mapping); absence of separate `state.HDMI` vs earlier files may expose assumptions in tooling.
- **Study notes:** Key regression target: ensure tests key by semantic fields (`iface`, `name`, `device`, `index`) rather than absolute `control.N` ordering.

