# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Digidesign/Digidesign-Mbox-3-HiFi.conf

Source group: `group-023034-ebaf2c225309`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Digidesign/Digidesign-Mbox-3-HiFi.conf`

### Purpose
Defines the Digidesign Mbox 3 “HiFi” UCM device mapping for playback/capture endpoints by splitting a 4-channel USB interface into user-facing logical devices (main out, S/PDIF out, mono mic inputs, S/PDIF in).

### Important symbols / configuration
- `Include.pcm_split.File "/common/pcm/split.conf"`  
  Imports reusable `SplitPCM` / `SplitPCMDevice` macros.
- `Macro [ ... SplitPCM ... ]`
  - `mbox3_stereo_out`: Playback, logical 2ch mapped over HW 4ch.
  - `mbox3_stereo_in`: Capture, logical 2ch mapped over HW 4ch.
  - `mbox3_mono_in`: Capture, logical 1ch view over HW 4ch.
- `SectionDevice."Line1"`  
  Main output L/R, priority `300`, maps to HW channels `0/1`.
- `SectionDevice."Line2"`  
  S/PDIF out, priority `100`, maps to HW channels `2/3`.
- `SectionDevice."Mic1"` / `"Mic2"`  
  Mono captures, priorities `300`/`200`, map to HW channels `0` and `1`.
- `SectionDevice."Mic3"`  
  S/PDIF in as stereo capture, priority `100`, maps to HW channels `2/3`.

### Dependencies
- Hard dependency on shared macro file: `/common/pcm/split.conf`.
- Implicit dependency on ALSA UCM2 parser and expected USB device channel layout (4 playback + 4 capture exposed to ALSA).

### Integration role
Acts as the concrete per-use-case device topology file referenced by the parent Mbox 3 card config. It converts raw multichannel hardware streams into practical endpoints with priorities for policy selection in audio stacks.

### Risks / caveats
- Channel mapping assumptions are strict; if firmware/kernel exposes different ordering, routed audio will be wrong.
- `HWChannelPos*` duplicates (`FL/FR` repeated, `MONO` repeated) are intentional for split views but can be confusing during debugging.
- Priority choices influence default device selection; policy daemons may pick unexpected devices if priorities conflict with other profiles.

### Study notes
- Understand `SplitPCM` (template) vs `SplitPCMDevice` (instantiation with concrete channel indices).
- Verify how UCM `PlaybackPriority`/`CapturePriority` is consumed by PipeWire/WirePlumber on target systems.
- Compare with other USB-Audio UCM profiles to confirm consistent naming conventions (`Line*`, `Mic*` semantics).

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Digidesign/Digidesign-Mbox-3.conf`

### Purpose
Top-level UCM card file for Digidesign Mbox 3. Declares the card/use-case entrypoint and binds it to the HiFi mapping file plus a direct-hardware use case macro.

### Important symbols / configuration
- `Comment "Digidesign Mbox 3"`: card label.
- `SectionUseCase."Mixer"`  
  - `Comment "Stereo Duplex"`  
  - `File "/USB-Audio/Digidesign/Digidesign-Mbox-3-HiFi.conf"` links to detailed device mapping.
- `Include.dhw.File "/common/directm.conf"` imports direct-use-case macro definitions.
- `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=4 CaptureChannels=4 }`  
  Declares a direct mode aligned with 4x4 hardware channels.

### Dependencies
- Depends on:
  - `/USB-Audio/Digidesign/Digidesign-Mbox-3-HiFi.conf`
  - `/common/directm.conf`
- Requires UCM2 macro support for `DirectUseCase`.

### Integration role
Serves as the profile root loaded for the USB card; selects available use case(s) and delegates endpoint definitions to the HiFi file while also exposing a raw/direct 4x4 path.

### Risks / caveats
- If referenced include paths change or are missing, card profile load will fail.
- “Stereo Duplex” naming may hide the existence of direct 4x4 mode from casual readers.
- Any mismatch between `DirectUseCase` channel counts and kernel-exposed channels can break direct mode.

### Study notes
- Trace where `DirectUseCase` from `directm.conf` surfaces in user-visible profiles.
- Confirm whether `"Mixer"` is the only exported use case for this card in current ucm2 conventions.
- Validate how this top-level file is discovered (card name matching rules in ALSA UCM).

