# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Lenovo/ThinkStation-P620-Main-HiFi.conf

Source group: `group-023040-e3255d32eefb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Lenovo/ThinkStation-P620-Main-HiFi.conf`
- **Purpose:** Defines `HiFi`-mode device routing/policy for the ThinkStation P620 **main** USB audio function.
- **Important symbols/configuration:**  
  - `SectionDevice."Headphones"`: `PlaybackPriority 200`, `PlaybackPCM "hw:${CardId},1"`, `JackControl "Headphone - Output Jack"`.  
  - `SectionDevice."Mic"`: `CapturePriority 200`, `CapturePCM "hw:${CardId}"`, `JackControl "Mic - Input Jack"`, `CaptureMixerElem "Mic"`.  
  - `SectionDevice."Speaker"`: `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`, `JackControl "Speaker - Output Jack"`.
- **Dependencies:** ALSA UCM2 parser, runtime substitution of `${CardId}`, and matching ALSA controls/elements (`JackControl`, `CaptureMixerElem`) exposed by the kernel driver.
- **Integration role:** Supplies per-endpoint defaults and jack-aware selection for this card profile.
- **Risks:** Hardcoded PCM subdevice indices (`0` vs `1`) and exact control names can fail if firmware/driver naming differs.
- **Study notes:** Priority values imply preferred defaults (headphones over speaker; mic prioritized for capture).

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Lenovo/ThinkStation-P620-Main.conf`
- **Purpose:** Top-level UCM card profile entry for ThinkStation P620 main audio.
- **Important symbols/configuration:** `SectionUseCase."HiFi"` with `File "/USB-Audio/Lenovo/ThinkStation-P620-Main-HiFi.conf"`.
- **Dependencies:** Correct include path resolution inside UCM2 data tree.
- **Integration role:** Binds this card variant to its `HiFi` device map.
- **Risks:** Broken/renamed include path disables the use case.
- **Study notes:** Single-use-case profile (`HiFi`) with no alternate scenarios.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Lenovo/ThinkStation-P620-Rear-HiFi.conf`
- **Purpose:** Defines `HiFi` routing for the ThinkStation P620 **rear** USB audio function.
- **Important symbols/configuration:**  
  - `SectionDevice."Line"`: `CapturePriority 100`, `CapturePCM "hw:${CardId}"`, `JackControl "Line - Input Jack"`, `CaptureMixerElem "Line"`.  
  - `SectionDevice."Mic"`: `CapturePriority 200`, `CapturePCM "hw:${CardId},1"`, `JackControl "Mic - Input Jack"`, `CaptureMixerElem "Mic"`.  
  - `SectionDevice."Speaker"`: `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`, `JackControl "Speaker - Output Jack"`.
- **Dependencies:** Same UCM2/runtime/kernel control dependencies as main profile.
- **Integration role:** Establishes rear-panel capture/playback endpoint preference and jack mapping.
- **Risks:** Capture source ordering relies on fixed PCM layout; control-name mismatch can break auto-selection.
- **Study notes:** Rear profile adds `Line` input and shifts mic capture to subdevice `1`, differing from main profile mapping.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Lenovo/ThinkStation-P620-Rear.conf`
- **Purpose:** Top-level UCM card profile entry for ThinkStation P620 rear audio.
- **Important symbols/configuration:** `SectionUseCase."HiFi"` includes `/USB-Audio/Lenovo/ThinkStation-P620-Rear-HiFi.conf`.
- **Dependencies:** UCM include path correctness and card matching in ALSA UCM selection.
- **Integration role:** Activates the rear `HiFi` device definitions for this USB audio variant.
- **Risks:** Include-path or profile-selection mismatch prevents rear config from loading.
- **Study notes:** Mirrors main `.conf` structure; variant behavior is entirely in the referenced `*-HiFi.conf`.

