# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa883x/SpeakerDisableSeq.conf

Source group: `group-023111-c7c420829cda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa883x/DefaultEnableSeq.conf`

- **Purpose**: Defines the default power/route-on mixer sequence for WSA883x speaker paths.
- **Important symbols/config**:
  - `EnableSequence [...]` with `cset` writes.
  - Enables per-channel switches: `COMP`, `BOOST`, `DAC` (`1`).
  - Forces `VISENSE` off (`0`) on both channels.
  - Sets `SpkrLeft/Right WSA MODE` to `0`.
- **Dependencies**:
  - ALSA UCM sequence engine (parses `EnableSequence`/`cset`).
  - Kernel codec controls must exist with exact names (`SpkrLeft ...`, `SpkrRight ...`).
- **Integration role**:
  - Likely referenced as a reusable include for “default enable” behavior in higher-level UCM verb/device configs.
  - Establishes symmetric L/R speaker activation baseline.
- **Risks**:
  - Hardcoded control names are brittle across kernel/control-name changes.
  - `VISENSE` always disabled may block diagnostics/telemetry use-cases.
  - Fixed `WSA MODE=0` assumes one operating mode only.
- **Study notes**:
  - Trace call sites in parent UCM profiles to confirm when this default is applied vs speaker-specific sequences.
  - Verify what `WSA MODE 0` maps to in codec documentation.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa883x/SpeakerDisableSeq.conf`

- **Purpose**: Clean shutdown sequence for speaker-related paths on WSA883x.
- **Important symbols/config**:
  - `DisableSequence [...]` sets `COMP`, `BOOST`, `DAC`, `VISENSE` to `0` for left/right.
  - No explicit `WSA MODE` write on disable.
- **Dependencies**:
  - Same ALSA UCM + kernel control-name dependency as enable sequences.
- **Integration role**:
  - Used when speaker device/path is deactivated to avoid residual amplification/power use.
- **Risks**:
  - If mode reset is required on shutdown, omission of `WSA MODE` may leave stale mode state.
  - Ordering assumptions (COMP/BOOST/DAC off) are implicit; hardware may require strict sequencing.
- **Study notes**:
  - Compare with vendor/recommended power-down ordering for pop/noise mitigation.
  - Confirm whether mode reset is handled elsewhere (init/default/device teardown).

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa883x/SpeakerEnableSeq.conf`

- **Purpose**: Speaker-specific enable sequence; functionally the same as default enable in this snapshot.
- **Important symbols/config**:
  - Same `EnableSequence` entries as `DefaultEnableSeq.conf`.
  - Enables L/R `COMP`, `BOOST`, `DAC`; disables `VISENSE`; sets `WSA MODE=0`.
- **Dependencies**:
  - Identical ALSA UCM and codec-control-name dependencies.
- **Integration role**:
  - Explicit speaker path bring-up sequence, likely selected by speaker device definitions.
- **Risks**:
  - **Duplication risk**: content duplicates `DefaultEnableSeq.conf`; future edits can drift and create inconsistent behavior.
- **Study notes**:
  - Determine whether both files are intentionally separate extension points or candidates for consolidation.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa883x/init.conf`

- **Purpose**: Declares control remapping so two mono PA volume controls appear as one stereo-facing logical control.
- **Important symbols/config**:
  - `LibraryConfig.remap.Config`.
  - `ctl.default.map` entry for `"name='Speakers Volume'"`.
  - Maps:
    - `"SpkrLeft PA Volume"` to `.vindex.0`
    - `"SpkrRight PA Volume"` to `.vindex.1`
- **Dependencies**:
  - ALSA UCM remap support (`LibraryConfig.remap`).
  - Presence of both underlying mixer controls.
- **Integration role**:
  - Improves UX/integration for policy layers and UIs by exposing a single stereo volume control abstraction.
- **Risks**:
  - If one channel control is missing/renamed, merged control may break or behave asymmetrically.
  - Assumes both controls should track together semantically.
- **Study notes**:
  - Validate effective behavior in `alsamixer`/UCM clients and confirm per-channel balance handling expectations.

