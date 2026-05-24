# Research: sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/smarc/dev-HiFi.conf

Source group: `group-022930-c53000306385`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/smarc/dev-HiFi.conf`

**Purpose**
Defines the `HiFi` device-level UCM behavior for the Toradex SMARC dev carrier: one playback endpoint (`Headphones`) and one capture endpoint (`Mic`).

**Important symbols / configuration**
- `SectionDevice."Headphones"`
  - `EnableSequence`: `cset "name='Headphone Switch' on"`
  - `DisableSequence`: `cset "name='Headphone Switch' off"`
  - `Value`:
    - `PlaybackPCM "hw:${CardId}"`
    - `PlaybackVolume "Headphone Volume"`
    - `PlaybackSwitch "Headphone Switch"`
- `SectionDevice."Mic"`
  - `EnableSequence`: `cset "name='Capture Switch' on"`
  - `DisableSequence`: `cset "name='Capture Switch' off"`
  - `Value`:
    - `CapturePCM "hw:${CardId}"`
    - `CaptureVolume "Capture Volume"`
    - `CaptureSwitch "Capture Switch"`

**Dependencies**
- ALSA UCM parser/runtime (UCM2 syntax conventions).
- Mixer controls with exact names:
  - `Headphone Switch`, `Headphone Volume`
  - `Capture Switch`, `Capture Volume`
- `${CardId}` substitution provided by UCM runtime/card context.

**Integration role**
- Referenced by the parent use-case file (`dev.conf`) as the `HiFi` use-case payload.
- Supplies endpoint metadata and on/off control sequences used by policy managers/session managers invoking UCM.

**Risks**
- Hard dependency on exact mixer control names; any codec/driver naming mismatch will break routing/volume control.
- Uses direct `hw:${CardId}` PCM; no plug/conversion layer indicated.
- Minimal routing logic (switch toggles only), so board variants may need additional mux/route handling elsewhere.

**Study notes**
- This file is endpoint-centric (device sections), while board bring-up defaults are in `dev.conf` boot sequence.
- Good candidate to compare against other Toradex/SoC UCM profiles for control-name compatibility.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/smarc/dev.conf`

**Purpose**
Top-level UCM profile for Toradex SMARC dev carrier board: declares syntax version, exposes a default `HiFi` use case, and applies initial mixer state at boot.

**Important symbols / configuration**
- `Syntax 4`
- `SectionUseCase."HiFi"`
  - `File "/IO-Boards/Toradex/smarc/dev-HiFi.conf"`
  - `Comment "Default"`
- `BootSequence`
  - `Headphone Volume` set to `50%`
  - `Left Capture Inverting Mux` set to `IN1L`
  - `Right Capture Inverting Mux` set to `IN1R`
  - `Capture Volume` set to `31`

**Dependencies**
- Depends on `dev-HiFi.conf` path correctness and parseability.
- Requires mixer controls:
  - `Headphone Volume`
  - `Left Capture Inverting Mux`, `Right Capture Inverting Mux`
  - `Capture Volume`
- Assumes mux options `IN1L`/`IN1R` exist on target audio codec path.

**Integration role**
- Entry-point profile for this board under `ucm2/IO-Boards/Toradex/smarc/`.
- Boot-time control priming likely ensures a valid default analog capture path before user-space opens streams.
- Delegates actual playback/capture device definitions to `dev-HiFi.conf`.

**Risks**
- Static boot defaults may be inappropriate for all SMARC SoMs/carrier permutations despite shared profile.
- Fixed capture volume numeric value (`31`) may be codec-range-specific.
- Mux control names/options are brittle across kernel/codec driver revisions.

**Study notes**
- Separation of concerns is clear: `dev.conf` = use-case + init state; `dev-HiFi.conf` = per-device enable/disable and stream bindings.
- Verify whether additional use cases (voice, low-power, etc.) exist elsewhere for this board family; only `HiFi` is declared here.

