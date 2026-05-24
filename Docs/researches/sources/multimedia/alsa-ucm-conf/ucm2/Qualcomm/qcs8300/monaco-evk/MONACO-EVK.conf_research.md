# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs8300/monaco-evk/MONACO-EVK.conf

Source group: `group-023000-8323b4bf8087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs8300/monaco-evk/HiFi.conf`

**Purpose**
- Defines the `HiFi` UCM verb and device-level routing for Monaco EVK on Qualcomm `qcs8300`.
- Sets up playback/capture paths for speaker output and mic input.

**Important symbols / configuration**
- `SectionVerb`:
  - `TQ "HiFi"`: verb identifier/quality label.
  - `EnableSequence`: two `cset` mixer controls enabling specific data paths:
    - `PRIMARY_MI2S_RX Audio Mixer MultiMedia1` -> `1`
    - `MultiMedia2 Mixer SECONDARY_MI2S_TX` -> `1`
- `SectionDevice."Speaker"`:
  - `PlaybackPriority 100`
  - `PlaybackPCM "hw:${CardId},0"` (playback device node)
  - `PlaybackMixer "default:${CardId}"`
  - `PlaybackMixerElem "Speakers"`
- `SectionDevice."Mic"`:
  - `CapturePriority 100`
  - `CapturePCM "hw:${CardId},1"` (capture device node)

**Dependencies**
- ALSA UCM2 parser/loader (syntax conventions for `SectionVerb`, `SectionDevice`, `EnableSequence`, `cset`).
- Kernel/ASoC controls must expose the exact mixer control names used in `cset`.
- Runtime substitution of `${CardId}` by ALSA stack.

**Integration role**
- Acts as the concrete per-use-case route description referenced by the board-level `MONACO-EVK.conf`.
- Bridges logical UCM use case (`HiFi`) to low-level mixer/PCM endpoints.

**Risks**
- Control-name fragility: any kernel/control rename breaks `EnableSequence`.
- Hardcoded PCM indices (`0` playback, `1` capture) may mismatch card variants/revisions.
- No explicit disable sequence shown; stale routing state is possible depending on broader UCM stack behavior.

**Study notes**
- Verify these `cset` controls via `amixer -c <card> controls` on target hardware.
- Confirm `PlaybackMixerElem "Speakers"` exists and maps to intended gain/mute element.
- Check companion files (if any) for `DisableSequence` or additional device profiles (headset, BT, etc.).

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs8300/monaco-evk/MONACO-EVK.conf`

**Purpose**
- Top-level UCM profile entry for Monaco EVK; declares available use cases and includes their detailed config.

**Important symbols / configuration**
- `Syntax 4`: requires UCM syntax version 4 support.
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/qcs8300/monaco-evk/HiFi.conf"`: points to verb/device definitions.
  - `Comment "HiFi quality Music"`: human-readable label.

**Dependencies**
- ALSA UCM runtime with syntax v4 compatibility.
- Correct filesystem layout so referenced absolute-style UCM path resolves.

**Integration role**
- Registry/entrypoint file for this board profile; exposes `HiFi` use case to user space policy managers and audio middleware.

**Risks**
- Path resolution failure if packaging/install root differs from expected UCM directory structure.
- Only `HiFi` is declared here; missing additional use cases may limit functional coverage (voice, low-power, headset) unless defined elsewhere.

**Study notes**
- Validate that this file is installed under the expected `ucm2` tree and discoverable by `alsaucm`.
- Enumerate available use cases on device (`alsaucm listcards` / use-case queries) to ensure `HiFi` appears correctly.

