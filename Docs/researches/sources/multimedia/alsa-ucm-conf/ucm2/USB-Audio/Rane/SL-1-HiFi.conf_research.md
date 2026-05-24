# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Rane/SL-1-HiFi.conf

Source group: `group-023047-59fdd10be460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Rane/SL-1-HiFi.conf`

**Purpose**
Defines the concrete UCM2 device mappings for the Rane SL-1 “HiFi” use case: two playback endpoints and three capture endpoints.

**Important symbols / configuration**
- `SectionDevice."Line1"` / `Line2`
  - Output devices with:
    - `PlaybackPCM "hw:${CardId},0"` and `"hw:${CardId},1"`
    - Priorities: `Line1=200`, `Line2=100`
- `SectionDevice."Mic1"` / `Mic2` / `Mic3`
  - Input devices with:
    - `CapturePCM "hw:${CardId},0"`, `"hw:${CardId},1"`, `"hw:${CardId},2"`
    - Priorities: `Mic1=300`, `Mic2=200`, `Mic3=100`
  - `Mic3` explicitly sets `CaptureChannels 1` (mono)
- `${CardId}` is a UCM variable substituted at runtime for the target ALSA card.

**Dependencies**
- ALSA UCM2 parser and schema (`SectionDevice`, `Value`, `PlaybackPCM`, `CapturePCM`, priorities).
- ALSA hw PCM nodes exposed by the kernel/USB audio driver at subdevice indices `0/1/2`.

**Integration role**
- Acts as the per-use-case device definition consumed via `SL-1.conf`.
- Provides policy hints (priority ordering) that session managers/PulseAudio/PipeWire ALSA-profile layers can use for default endpoint selection.

**Risks / caveats**
- Hardcoded `hw:${CardId},N` indices assume stable device node layout; firmware/driver differences could break mapping.
- Priority ordering may select a non-user-expected default if multiple endpoints are present.
- `Mic3` forced mono could conflict with apps expecting stereo capture unless they adapt.

**Study notes**
- This file is purely endpoint mapping/policy; no mixer controls, verbs, or enable/disable sequences are defined.
- Shared index usage (`Line1` + `Mic1` both on `...,0`) suggests duplex-capable stream/interface pairs on the device.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Rane/SL-1.conf`

**Purpose**
Top-level UCM profile entry for the Rane SL-1, exposing one use case (`HiFi`) and delegating detailed device mapping to a separate file.

**Important symbols / configuration**
- `Comment "Rane SL-1"`: human-readable profile label.
- `SectionUseCase."HiFi"`:
  - `Comment "Default Alsa Profile"`
  - `File "/USB-Audio/Rane/SL-1-HiFi.conf"` includes the use-case definition.

**Dependencies**
- Depends directly on `SL-1-HiFi.conf` path correctness.
- Requires ALSA UCM2 loader resolving this include path within UCM config root.

**Integration role**
- Entry point selected when card matches this profile; links card identity to the `HiFi` routing/endpoints.
- Minimal dispatcher file pattern: keeps card-level use-case listing separate from device-level details.

**Risks / caveats**
- Single-use-case design means no alternate modes (e.g., voice/pro-audio variants) available through UCM.
- If include path changes or file missing, the entire profile becomes unusable.

**Study notes**
- Classic UCM composition style: thin card file + dedicated per-use-case config file.
- Good anchor file when tracing profile load flow before diving into device sections.

