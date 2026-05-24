# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/TASCAM/Model12-HiFi.conf

Source group: `group-023053-781fd021f032`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/TASCAM/Model12-HiFi.conf`

- **Purpose:** Defines the HiFi UCM device map for TASCAM Model 12, exposing many logical mono/stereo capture and stereo playback endpoints from multi-channel USB hardware streams.
- **Important symbols/config:**
  - `Include.pcm_split.File "/common/pcm/split.conf"` enables `SplitPCM` and `SplitPCMDevice` macros.
  - `SplitPCM` templates:
    - `model12_mono_in`: 1-channel logical capture over 12 HW capture channels.
    - `model12_stereo_in`: 2-channel logical capture over 12 HW capture channels.
    - `model12_stereo_out`: 2-channel logical playback over 10 HW playback channels.
  - `SectionDevice` blocks map logical controls to concrete channel indices (`Channel0`, `Channel1`), with priorities.
  - `ConflictingDevice` prevents selecting stereo pair devices at the same time as their underlying mono members (e.g., `Line3` conflicts with `Mic1`/`Mic2`).
- **Dependencies:** Relies on shared split-PCM macro implementation from `/common/pcm/split.conf` and UCM runtime expansion of `${CardId}` conventions.
- **Integration role:** This is the functional profile body loaded by `Model12.conf` for use case `HiFi`; it is the main channel-routing contract apps/policy managers see.
- **Risks/edge cases:**
  - Channel index correctness is critical; any firmware/card-order mismatch misroutes audio silently.
  - Priority scheme influences auto-selection behavior; unexpected default source/sink choice can occur if policy expects different ordering.
  - Conflict rules are partial (only some pairings listed); simultaneous opens outside these declared conflicts may still contend at runtime.
- **Study notes:**
  - Inputs 1–10 are offered as monos, plus stereo pair abstractions for 1/2, 3/4, 5/6, 7/8, 9/10, and a separate stereo mix on 11/12.
  - Outputs are five stereo pairs (1/2 through 9/10).
  - Repeated `HWChannelPos*` entries in templates are positional labels for channel-class mapping, while per-device `ChannelN` picks actual lanes.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/TASCAM/Model12.conf`

- **Purpose:** Top-level UCM card descriptor for TASCAM Model 12.
- **Important symbols/config:**
  - `SectionUseCase."HiFi"` points to `/USB-Audio/TASCAM/Model12-HiFi.conf`.
  - `Include.dhw.File "/common/directm.conf"` imports direct-hardware use-case helpers.
  - `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=10 CaptureChannels=12 }` declares a direct profile matching card I/O width.
- **Dependencies:** Depends on `Model12-HiFi.conf` and shared `/common/directm.conf`.
- **Integration role:** Entry point selected by ALSA UCM for this card; wires named use case(s) and optional direct path.
- **Risks/edge cases:**
  - If channel counts here diverge from real device descriptors or HiFi mapping assumptions, direct mode can expose broken channel topology.
- **Study notes:** Minimal wrapper file; almost all routing logic lives in the HiFi companion file.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/TASCAM/US2x2HR-HiFi.conf`

- **Purpose:** HiFi profile for TASCAM US-2x2HR with two mono capture endpoints and one playback endpoint.
- **Important symbols/config:**
  - Imports split macros via `/common/pcm/split.conf`.
  - Defines `SplitPCM` template `us2x2hr_mono_in` for 1-of-2 capture channel extraction.
  - `Line1` playback uses raw `PlaybackPCM "hw:${CardId}"` (no split playback abstraction).
  - `Mic1` and `Mic2` map to capture channels `0` and `1`, with priorities `200` and `100`.
- **Dependencies:** Shared split macro file and runtime `${CardId}` substitution.
- **Integration role:** Concrete routing/use-device profile loaded by `US2x2HR.conf` under `HiFi`.
- **Risks/edge cases:**
  - Mono-only logical capture endpoints may not match apps expecting a default stereo capture node.
  - Direct `hw:` playback bypasses split/soft routing flexibility; policy layers must handle this as a single sink.
- **Study notes:** Simpler than Model12: no stereo capture abstractions, no conflict declarations, and only one playback device.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/TASCAM/US2x2HR.conf`

- **Purpose:** Top-level UCM descriptor for TASCAM US-2x2HR.
- **Important symbols/config:**
  - `SectionUseCase."HiFi"` references `/USB-Audio/TASCAM/US2x2HR-HiFi.conf`.
  - Includes `/common/directm.conf`.
  - `DirectUseCase` declares symmetric `PlaybackChannels=2 CaptureChannels=2`.
- **Dependencies:** `US2x2HR-HiFi.conf` and shared direct-mode macro file.
- **Integration role:** Card entry configuration that advertises HiFi plus direct mode to UCM consumers.
- **Risks/edge cases:** Misstated direct channel counts would break expectations for low-level/direct clients.
- **Study notes:** Same structural pattern as `Model12.conf`, scaled down to 2x2 hardware.

