# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5651/HiFi-Components.conf

Source group: `group-022949-697d4e9dd8a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5651/HiFi-Components.conf`

- **Purpose**: Variant selector driven by `${CardComponents}` tokens (`cfg-*`). It chooses speaker/headphone/mic routing fragments for RT5651-based BYTCR cards.
- **Important symbols/config**:
  - `If.spk` + needle `cfg-spk:2` -> includes stereo speaker config.
  - `If.mono` + needle `cfg-spk:1` -> includes mono speaker config.
  - `If.headphones` checks `cfg-hp:lrswap` -> swapped vs normal headphone pin mapping.
  - `If.dmic` checks `cfg-mic:dmic` -> enables digital mic + IN2 headset mic; sets `SectionDevice."Mic".ConflictingDevice.0 "Headset"`.
  - `If.in2`, `If.in12`, nested `If.in1` choose internal analog mic source files.
- **Dependencies**:
  - Relies on runtime-populated `${CardComponents}`.
  - Pulls many `/codecs/rt5651/*.conf` fragments.
  - Assumes `SectionDevice."Mic"` exists/merges correctly upstream.
- **Integration role**: Included by `HiFi.conf` when card exposes `cfg-spk:` component metadata.
- **Risks**:
  - String-token matching is brittle; typo or missing token silently changes topology.
  - Mic selection is partly independent (`If.in2` and `If.in12` blocks), so unexpected token combos could include unintended mic fragment(s).
  - `ConflictingDevice` is set only in DMIC path, so behavior differs across variants.
- **Study notes**:
  - For debugging, inspect resolved `${CardComponents}` first.
  - Verify include merge precedence when multiple `If.*` evaluate true.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5651/HiFi-LongName.conf`

- **Purpose**: Fallback variant selector using `${CardLongName}` suffix conventions when component tokens are unavailable.
- **Important symbols/config**:
  - `-stereo-spk` / `-mono-spk` choose speaker fragment.
  - `-mic-hp-swapped` toggles swapped headphone mapping.
  - `If.dmic1` with `-dmic1-mic` includes digital mic + IN2 headset mic; otherwise IN3 headset mic.
  - `-in1-mic`, `-in2-mic`, `-in12-mic` select internal mic path.
- **Dependencies**:
  - Strong dependency on board naming scheme in `${CardLongName}`.
  - Same RT5651 codec fragment files as component-driven path.
- **Integration role**: Used by `HiFi.conf` when `cfg-spk:` token is not present in `${CardComponents}`.
- **Risks**:
  - Naming-convention drift can break autodetection.
  - Unlike `HiFi-Components.conf`, no explicit `ConflictingDevice` assignment in DMIC branch here.
  - Multiple name substrings in one long name may trigger multiple `If.*` blocks.
- **Study notes**:
  - Compare effective behavior vs component-driven file to spot subtle mismatches.
  - Validate actual card long-name strings on target hardware.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5651/HiFi.conf`

- **Purpose**: Main HiFi verb orchestration for this card profile.
- **Important symbols/config**:
  - `SectionVerb` includes `/codecs/rt5651/EnableSeq.conf`.
  - `If.Controls` checks `ControlExists` for `"media0_in Gain 0 Switch"`.
  - On true, injects BYTCR platform enable/disable sequences (`PlatformEnableSeq.conf`, `PlatformDisableSeq.conf`) with `Before.EnableSequence "0"`.
  - Final selector:
    - If `${CardComponents}` contains `cfg-spk:` -> include `HiFi-Components.conf`.
    - Else -> include `HiFi-LongName.conf`.
- **Dependencies**:
  - Codec common enable sequence.
  - Optional platform-specific sequences gated by control presence.
  - Both variant selector files in same directory.
- **Integration role**: Central decision layer connecting generic HiFi verb to board-specific routing strategy.
- **Risks**:
  - Control-name dependency may fail across kernel/driver naming differences, skipping platform sequences.
  - Fallback split (`CardComponents` vs `CardLongName`) can cause different behavior between otherwise similar devices.
- **Study notes**:
  - Confirm control existence via ALSA controls dump when platform seqs do not apply.
  - Trace include path chosen at runtime to explain route mismatches.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5651/bytcr-rt5651.conf`

- **Purpose**: Top-level UCM profile entrypoint for the BYTCR-RT5651 card.
- **Important symbols/config**:
  - `Syntax 4` declares UCM syntax version.
  - `SectionUseCase."HiFi"` maps use case to `/Intel/bytcr-rt5651/HiFi.conf`.
  - Includes shared support files:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/codecs/rt5651/init.conf`
- **Dependencies**:
  - UCM core parser supporting syntax v4.
  - Shared library init/remap configs and codec init fragment.
- **Integration role**: Card registration layer; wires generic card/bootstrap includes with the HiFi use-case graph.
- **Risks**:
  - If shared init/remap fragments change semantics, this profile behavior shifts globally.
  - Wrong include ordering can affect control remap/init side effects.
- **Study notes**:
  - Start profile-level troubleshooting here (syntax/usecase path/includes), then descend into `HiFi.conf` branch logic.

