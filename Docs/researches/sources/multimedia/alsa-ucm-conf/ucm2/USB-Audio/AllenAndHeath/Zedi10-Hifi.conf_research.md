# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/AllenAndHeath/Zedi10-Hifi.conf

Source group: `group-023026-14230a3fe3ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/AllenAndHeath/Zedi10-Hifi.conf`

- **Purpose**
  - Defines the concrete UCM device mappings for Allen & Heath Zedi10 in HiFi/recording behavior.
  - Splits a 4-channel USB interface into user-facing logical endpoints: two stereo playback pairs, two stereo capture pairs, and per-channel mono capture mics.

- **Important symbols/configuration**
  - `Include.pcm_split.File "/common/pcm/split.conf"`: imports reusable split-PCM macros.
  - `Macro` block defines three split PCMs:
    - `zedi10_stereo_out` (`Playback`, 2 logical channels over 4 HW channels).
    - `zedi10_stereo_in` (`Capture`, 2 logical channels over 4 HW channels).
    - `zedi10_mono_in` (`Capture`, 1 logical channel mapped from 4 HW channels).
  - `SectionDevice` entries:
    - Playback: `Line1` maps HW ch 0/1, `Line2` maps HW ch 2/3.
    - Capture mono: `Mic1..Mic4` each map one HW capture channel.
    - Capture stereo: `Line12` maps 0/1, `Line34` maps 2/3.
  - Priority ordering:
    - `PlaybackPriority`: `Line1` (100), `Line2` (200).
    - `CapturePriority`: `Mic1..Mic4` (100–103), then `Line12` (104), `Line34` (105).
  - Mutual exclusion:
    - `Mic1`,`Mic2` conflict with `Line12`; `Mic3`,`Mic4` conflict with `Line34`.

- **Dependencies**
  - Relies on `split.conf` macro implementations (`SplitPCM`, `SplitPCMDevice`).
  - Depends on ALSA UCM parser behavior for `SectionDevice`, `ConflictingDevice`, channel position tags (`FL`, `FR`, `MONO`).

- **Integration role**
  - Acts as the device-level mapping file consumed by the top-level Zedi10 use-case definition.
  - Presents multiple routing choices to higher-level audio policy/session managers without exposing raw channel indexing complexity.

- **Risks / gotchas**
  - Conflicting capture endpoints can surprise users/apps if simultaneous mono+stereo capture is attempted.
  - Channel-position duplication in split macro definitions (`FL/FR` repeated across 4 HW channels) is intentional for split templates, but fragile if upstream macro semantics change.
  - Priority choices influence default device selection; unexpected defaults may occur in policy layers.

- **Study notes**
  - Read this file together with `/common/pcm/split.conf` to understand generated PCM node names and exact ALSA graph.
  - Verify naming semantics: comments “USB IN/OUT” are from host perspective and can be counterintuitive relative to mixer labeling.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/AllenAndHeath/Zedi10.conf`

- **Purpose**
  - Declares the Zedi10 UCM use-case entrypoint and binds it to the detailed HiFi mapping file.

- **Important symbols/configuration**
  - `Comment "Allen & Heath Zedi10 Recording Mode"`: descriptive metadata.
  - `SectionUseCase."Recording"`:
    - Human label: `Recording Mode (4 chan output, 4 chan input)`.
    - Loads `/USB-Audio/AllenAndHeath/Zedi10-Hifi.conf`.
  - `Include.dhw.File "/common/directm.conf"` plus:
    - `Macro.0.DirectUseCase { Id="Direct" CardName="Zedi10" PlaybackChannels=4 CaptureChannels=4 }`
    - Adds a direct hardware use-case with explicit 4x4 channel capability.

- **Dependencies**
  - Depends on referenced `Zedi10-Hifi.conf`.
  - Depends on `/common/directm.conf` macro definitions, especially `DirectUseCase`.

- **Integration role**
  - Serves as the top-level card profile file for ALSA UCM discovery.
  - Connects generic “Recording” and “Direct” use-case machinery to this specific card name (`Zedi10`).

- **Risks / gotchas**
  - `CardName="Zedi10"` must match runtime card identification expectations; mismatch can break profile activation.
  - If `directm.conf` behavior changes, direct-mode exposure may differ from intended 4x4 routing.

- **Study notes**
  - Use this file to trace entrypoints first, then inspect referenced common macros for final PCM/control objects.
  - Confirm how session managers (PipeWire/PulseAudio via ALSA UCM) prioritize `Recording` vs `Direct` in practice.

