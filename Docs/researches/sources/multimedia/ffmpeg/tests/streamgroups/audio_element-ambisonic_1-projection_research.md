# Research: sources/multimedia/ffmpeg/tests/streamgroups/audio_element-ambisonic_1-projection

Source group: `group-023682-dae0410ba066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/streamgroups/audio_element-5_1_4`
- **Purpose:** IAMF audio element fixture for scalable channel-based rendering up to `5.1.4`.
- **Important symbols/config:** `type=iamf_audio_element`, `id=1`, six input streams `st=0..5`, `default_w=10`; `demixing` (`dmixp_mode=1`, `parameter_id=998`); `recon_gain` (`parameter_id=101`); layers: `stereo`, `5.1(side)`, `5.1.2`, `5.1.4`.
- **Dependencies:** Assumes parser/encoder support for IAMF element syntax, layered `ch_layout`, demixing/reconstruction gain parameter blocks.
- **Integration role:** Likely consumed by streamgroup tests that validate scalable layout signaling and layer ordering.
- **Risks:** Reused hardcoded parameter IDs can collide if tests combine multiple fixtures; layer order is semantically important.
- **Study notes:** Good reference for “progressive layout ladder” in one element.

### `sources/multimedia/ffmpeg/tests/streamgroups/audio_element-7_1_4`
- **Purpose:** IAMF audio element fixture for scalable layouts ending at `7.1.4`.
- **Important symbols/config:** `id=1`, streams `st=0..6`, `default_w=10`; demixing/recon gain same pattern (`998`, `101`); layers: `stereo` → `3.1.2` → `7.1.2` → `7.1.4`.
- **Dependencies:** IAMF channel layout tokens `3.1.2`, `7.1.2`, `7.1.4` must be recognized by test target.
- **Integration role:** Companion to mix presentation fixture for 7.1.4 scalability checks.
- **Risks:** Comma-separated inline `demixing...,recon_gain...` formatting variation may expose parser strictness issues.
- **Study notes:** Compare against `audio_element-5_1_4` to see alternate intermediate layer path.

### `sources/multimedia/ffmpeg/tests/streamgroups/audio_element-7_1_4-2`
- **Purpose:** Variant of 7.1.4 audio element with shifted stream indices.
- **Important symbols/config:** `id=1`, streams `st=1..7` (no `st=0`), same demixing/recon/layer set as previous file.
- **Dependencies:** Requires test harness that maps stream indices across multiple elements/groups.
- **Integration role:** Likely validates non-zero-based stream assignment handling.
- **Risks:** Easy to miswire if other fixtures assume `st=0` ownership; potential overlap with other elements.
- **Study notes:** Useful for studying index-offset behavior, not just layout semantics.

### `sources/multimedia/ffmpeg/tests/streamgroups/audio_element-9_1_6`
- **Purpose:** IAMF audio element fixture for a single high-order immersive layout `9.1.6`.
- **Important symbols/config:** `id=1`, streams `st=0..8`, `default_w=10`; demixing `parameter_id=998`; recon gain `parameter_id=101`; one layer `ch_layout=9.1.6`.
- **Dependencies:** Parser/encoder support for `9.1.6` sound system and associated stream count expectations.
- **Integration role:** Primary immersive element for 9.1.6 mix presentation tests.
- **Risks:** No fallback intermediate layers in this fixture; errors may be harder to localize (all-or-nothing layout).
- **Study notes:** Contrasts with scalable multi-layer fixtures; here scalability may be handled at mix level instead.

### `sources/multimedia/ffmpeg/tests/streamgroups/audio_element-9_1_6-stereo`
- **Purpose:** Separate stereo IAMF element likely paired with the 9.1.6 element.
- **Important symbols/config:** `id=2`, single stream `st=9`, `default_w=10`; demixing/recon IDs match other fixtures; layer `stereo`.
- **Dependencies:** Depends on a combined stream namespace where stream 9 exists after 0..8 immersive streams.
- **Integration role:** Provides stereo companion element for multi-element submix/presentation setups.
- **Risks:** Tight coupling to exact stream numbering; fragile if upstream stream ordering changes.
- **Study notes:** Key for understanding multi-`stg` mix presentations (immersive + stereo fallback).

### `sources/multimedia/ffmpeg/tests/streamgroups/audio_element-ambisonic_1`
- **Purpose:** IAMF scene-based ambisonics element fixture.
- **Important symbols/config:** `audio_element_type=scene`, `id=1`, streams `st=0..3`, layer `ch_layout=ambisonic 1`.
- **Dependencies:** Requires IAMF scene/ambisonics mode support distinct from channel-based beds.
- **Integration role:** Baseline ambisonic test case without explicit projection matrix.
- **Risks:** Ambisonic parsing paths may diverge from channel layouts; weaker coverage of projection-specific logic.
- **Study notes:** Minimal scene-format reference before introducing projection mode.

### `sources/multimedia/ffmpeg/tests/streamgroups/audio_element-ambisonic_1-projection`
- **Purpose:** Scene-based ambisonic fixture with explicit projection demixing matrix.
- **Important symbols/config:** Same base as ambisonic_1 plus `ambisonics_mode=projection` and 4x4-style `demixing_matrix` rational values (`32767/32768` diagonals, zeros elsewhere).
- **Dependencies:** Needs parser support for matrix serialization with `|` separators and rational fractions.
- **Integration role:** Validates projection metadata ingestion/round-trip for ambisonic scenes.
- **Risks:** Matrix formatting is brittle; delimiter or fraction parsing regressions likely.
- **Study notes:** Near-identity matrix suggests structural validation focus over transform complexity.

### `sources/multimedia/ffmpeg/tests/streamgroups/audio_element-stereo`
- **Purpose:** Simple stereo IAMF element fixture.
- **Important symbols/config:** `id=1`, `st=0`, `default_w=10`, demixing `998`, recon gain `101`, single `layer=stereo`.
- **Dependencies:** Core IAMF element parsing only; minimal layout complexity.
- **Integration role:** Baseline control case for stereo-only streamgroup/mix tests.
- **Risks:** Limited complexity can hide issues in multi-layer or multi-stream paths.
- **Study notes:** Good sanity fixture for parser regressions before immersive cases.

### `sources/multimedia/ffmpeg/tests/streamgroups/mix_presentation-5_1_4`
- **Purpose:** IAMF mix presentation fixture for one scalable submix up to `5.1.4`.
- **Important symbols/config:** `type=iamf_mix_presentation`, `id=2`, `stg=0`, annotation `Mix_Presentation`; submix `parameter_id=100`, `parameter_rate=48000`, `default_mix_gain=1.0`; element references `stg=0`, headphone mode `stereo`; layouts: `stereo` (with `integrated_loudness=1.0`), `5.1(side)`, `5.1.2`, `5.1.4`.
- **Dependencies:** Expects corresponding audio element streamgroup at `stg=0`; depends on layout token consistency between element and presentation.
- **Integration role:** Binds scalable audio element layers into user-facing presentation metadata.
- **Risks:** Reusing `parameter_id=100` across clauses can be ambiguous if scope handling is buggy.
- **Study notes:** Demonstrates layout list in mix presentation mirroring element layer ladder.

### `sources/multimedia/ffmpeg/tests/streamgroups/mix_presentation-7_1_4`
- **Purpose:** Mix presentation fixture for scalable rendering ending at `7.1.4`.
- **Important symbols/config:** Similar structure to 5.1.4 file; layouts: `stereo`, `3.1.2`, `7.1.2`, `7.1.4`; `integrated_loudness=1.0` on stereo layout entry.
- **Dependencies:** Requires `stg=0` audio element with matching layout progression.
- **Integration role:** Validates mix metadata for alternate scalable path used by 7.1.4 content.
- **Risks:** Mismatch between declared layouts and underlying element layers may pass parsing but fail semantic validation.
- **Study notes:** Useful pairwise comparison with 5.1.4 mix fixture.

### `sources/multimedia/ffmpeg/tests/streamgroups/mix_presentation-9_1_6`
- **Purpose:** Mix presentation with two elements/subgroups: immersive `9.1.6` plus stereo.
- **Important symbols/config:** `id=3`, root `stg=0`; one submix includes two `element=` entries (`stg=0` labeled `9.1.6_Submix`, `stg=1` labeled `Stereo_Submix`), both with `parameter_id=100`, headphones mode `stereo`; layouts: `stereo` (with loudness), `9.1.6`.
- **Dependencies:** Requires two audio element groups present and indexed as `stg=0` and `stg=1`.
- **Integration role:** Exercises multi-element composition in one presentation.
- **Risks:** Cross-group index coupling is fragile; duplicate parameter IDs across elements may stress scoping logic.
- **Study notes:** Most integration-heavy fixture in this set; central for multi-group IAMF mapping.

### `sources/multimedia/ffmpeg/tests/streamgroups/mix_presentation-ambisonic_1`
- **Purpose:** Mix presentation for ambisonic scene content with stereo rendering target.
- **Important symbols/config:** `id=2`, `stg=0`, one submix (`parameter_id=100`, `parameter_rate=48000`) with element `stg=0`, headphones mode `stereo`, layout `sound_system=stereo`.
- **Dependencies:** Intended to pair with ambisonic audio element fixture; relies on scene-to-stereo presentation semantics.
- **Integration role:** Connects scene-based element metadata into standard mix presentation container.
- **Risks:** No loudness/default gain fields here unlike some other fixtures; may reveal optional-field handling differences.
- **Study notes:** Minimal ambisonic presentation case, good for isolating scene pathway parsing.

### `sources/multimedia/ffmpeg/tests/streamgroups/mix_presentation-stereo`
- **Purpose:** Stereo mix presentation fixture including an additional binaural submix.
- **Important symbols/config:** `id=2`, `stg=0`; first submix uses stereo headphone rendering and stereo sound system with loudness; second submix references same `parameter_id=100`, element `stg=0`, `headphones_rendering_mode=binaural`, `default_mix_gain=1.0`, `layout_type=binaural`.
- **Dependencies:** Requires parser support for multiple `submix=` blocks and binaural layout typing.
- **Integration role:** Validates dual-output presentation metadata (speaker stereo + binaural).
- **Risks:** Repeated parameter ID and shared element reference across submixes can expose state-leak bugs.
- **Study notes:** Key fixture for testing binaural signaling in addition to conventional stereo.

