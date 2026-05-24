# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RODE/RODECaster-Pro-II-Multitrack-Capture-Dynamic.conf

Source group: `group-023046-c045b951cf64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RODE/RODECaster-Pro-II-Multitrack-Capture-Dynamic.conf`

- **Purpose**: Defines USB1 multitrack **capture** mapping for dynamic channel assignment mode (20-channel hardware stream split into logical 2-channel endpoints per fader/main bus).
- **Important symbols/config**
  - `Include.pcm_split.File "/common/pcm/split.conf"`: imports shared split-PCM macros.
  - `Macro.playback.SplitPCM` (used with `Direction Capture`): base split definition `Name "rodecaster_pro_ii_dynamic_stereo_in"`, `HWChannels 20`, `Device 1`.
  - `HWChannelPos0..19`: maps 10 stereo pairs (main, fader 1-6, virtual fader 1-3).
  - `SectionDevice."Mic"` uses direct `CapturePCM "hw:${CardId},0"` (separate from split device).
  - `SectionDevice."Line:*"` blocks each bind to two source channels via `Macro.pcm_split.SplitPCMDevice`.
- **Dependencies**: Requires `split.conf` macro implementation and correct ALSA card exposing `hw:${CardId},1` with 20 capture channels.
- **Integration role**: Included by top-level `RODECaster-Pro-II.conf` for PID/firmware combinations that use dynamic capture (`...0094`, `...0092` branches).
- **Risks**
  - Channel-order assumptions are rigid; firmware channel reordering breaks per-fader routing.
  - Uses repeated `Direction/Device/HWChannels` constants across blocks; drift risk if updated incompletely.
- **Study notes**
  - `CapturePriority` increments (100..200) encode device ordering in UCM clients.
  - Pattern is “define one split base” + “expose many logical endpoints.”

---

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RODE/RODECaster-Pro-II-Multitrack-Capture.conf`

- **Purpose**: Defines non-dynamic multitrack **capture** split for RODECaster Pro II (16 hardware channels on `Device 1`).
- **Important symbols/config**
  - Split macro `Name "rodecaster_pro_ii_stereo_in"`, `Direction Capture`, `HWChannels 16`.
  - Channel map:
    - Stereo: `main`, `bluetooth`, `smart_pads`, `system`, `chat`, `usb2`
    - Mono: `combo_1..combo_4` (`ChannelPos0 MONO`, one channel each).
  - `SectionDevice."Mic"` remains direct on `hw:${CardId},0`.
- **Dependencies**: Same split macro dependency; expects ALSA device 1 exposes 16 capture channels with documented order.
- **Integration role**: Selected by top-level config for non-dynamic multitrack capture paths (`...0072`, `...0030` cases).
- **Risks**
  - Mono combo channels depend on exact single-channel placement (2..5); off-by-one or firmware shift causes wrong input selection.
  - Semantic mismatch potential between human labels (“System”, “Chat”, “USB2”) and actual firmware bus routing.
- **Study notes**
  - Clear contrast with dynamic file: this one exposes source-oriented buses (combo/bluetooth/system), not per-fader buses.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RODE/RODECaster-Pro-II-Multitrack-Playback.conf`

- **Purpose**: Defines multitrack **playback** split (host output to mixer buses) for USB1 `Device 1`.
- **Important symbols/config**
  - Split macro `Name "rodecaster_pro_ii_stereo_out"`, `Direction Playback`, `HWChannels 10`.
  - Exposed stereo buses: `system`, `game`, `music`, `virtual_a`, `virtual_b`.
  - `SectionDevice."Line:chat"` bypasses split and uses `PlaybackPCM "hw:${CardId},0"` directly.
  - Priorities 100..150 define ordering.
- **Dependencies**: `split.conf`; ALSA playback device/channel layout for `hw:${CardId},1`.
- **Integration role**: Reused by multiple top-level modes whenever multitrack playback is enabled.
- **Risks**
  - `HwChannelPos1` uses lowercase `w` unlike other `HWChannelPos*`; if parser is case-sensitive here, channel 1 mapping may fail or fall back.
  - `chat` path is special-cased to device 0, so behavior differs from other playback buses.
- **Study notes**
  - This file is symmetric in structure to capture split files, making it a key template for additional buses.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RODE/RODECaster-Pro-II.conf`

- **Purpose**: Top-level UCM router for RODECaster Pro II; selects per-PID configuration based on `${CardComponents}` (USB port + multitrack mode + firmware generation).
- **Important symbols/config**
  - Conditional blocks `If.*` with `Needle "USB19f7:xxxx"` choose one `SectionUseCase."HiFi"`.
  - Mode coverage:
    - `0037`: no multitrack (basic stereo in/out split across device 0/1).
    - `0072`: multitrack capture+playback (includes both multitrack files).
    - `0094`: multitrack capture+playback dynamic capture mapping.
    - `0078`: playback multitrack include + basic capture.
    - `0030`: capture multitrack include + basic playback.
    - `0092`: dynamic capture include + basic playback.
    - `0026`: USB2 secondary simple in/out on device 0.
  - Uses include composition to avoid duplicating split definitions.
- **Dependencies**
  - Included files:
    - `/USB-Audio/RODE/RODECaster-Pro-II-Multitrack-Playback.conf`
    - `/USB-Audio/RODE/RODECaster-Pro-II-Multitrack-Capture.conf`
    - `/USB-Audio/RODE/RODECaster-Pro-II-Multitrack-Capture-Dynamic.conf`
  - Runtime dependence on accurate `CardComponents` USB ID exposure.
- **Integration role**: Entry point for this hardware family; all downstream device exposure in ALSA UCM flows from this selector.
- **Risks**
  - Ambiguous comments like “Multitrack is only for Input/Output enabled” can be interpreted differently (host vs device perspective).
  - PID-based branching requires maintenance with new firmware/PIDs; unknown IDs may fall through with no tailored behavior.
- **Study notes**
  - Good example of UCM strategy: keep per-mode logic here, keep channel slicing in included mode files.


