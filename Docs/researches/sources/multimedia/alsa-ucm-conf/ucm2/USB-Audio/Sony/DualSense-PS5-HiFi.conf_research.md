# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Sony/DualSense-PS5-HiFi.conf

Source group: `group-023051-dee0b400a6b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Sony/DualSense-PS5-HiFi.conf`

**Purpose**
- Defines the DualSense PS5 “Default/HiFi” device-level routing for playback and capture, including speaker/headphone and mic/headset variants.
- Uses split-PCMs to carve logical mono/stereo endpoints from fixed USB hardware channel layouts.

**Important symbols/configuration**
- `Include.pcm_split.File "/common/pcm/split.conf"`: imports macro helpers used throughout.
- `Macro [ ... SplitPCM ... ]`: predefines 4 split profiles:
  - `dualsense_mono_out` (Playback, 1ch from 4 HW ch, all mapped MONO)
  - `dualsense_stereo_out` (Playback, 2ch from 4 HW ch, FL/FR mirrored across HW 0..3)
  - `dualsense_mono_in` (Capture, 1ch from 2 HW ch, mono fold)
  - `dualsense_stereo_in` (Capture, 2ch from 2 HW ch)
- `SectionDevice."Speaker"` vs `"Headphones"`: mutually exclusive playback endpoints via `ConflictingDevice`; both source `hw:${CardId}`, but headphones adds `JackControl "Headphone Jack"`.
- `SectionDevice."Mic"` vs `"Headset"`: mutually exclusive capture endpoints; headset adds `JackControl "Headset Mic Jack"`.
- `Macro.pcm_split.SplitPCMDevice` blocks bind section devices to split definitions and explicit channel indices (`Channel0`, `Channel1`).

**Dependencies**
- Relies on `/common/pcm/split.conf` macro implementation.
- Relies on ALSA UCM variable expansion (`${CardId}`), `JackControl`, and standard device/use-case resolution behavior.

**Integration role**
- Acts as the detailed per-device map loaded by the top-level DualSense UCM file.
- Provides policy-level endpoint selection (speaker/headphones, mic/headset) with consistent priority `100`.

**Risks**
- Channel mapping assumptions (4ch playback, 2ch capture) are hardware/firmware specific; mismatches could produce silent or duplicated channels.
- `JackControl` names must exactly match mixer/control names; if control naming changes, auto jack-based switching may fail.
- Equal priorities may leave selection to higher-level policy/availability logic; behavior depends on UCM consumer.

**Study notes**
- Useful example of using `SplitPCM` + `SplitPCMDevice` to present cleaner logical devices from multi-channel USB endpoints.
- `ConflictingDevice` is central for preventing simultaneous incompatible endpoint activation.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Sony/DualSense-PS5.conf`

**Purpose**
- Top-level UCM entry for the Sony DualSense USB audio card.
- Registers direct and default use cases, with explicit ordering for compatibility.

**Important symbols/configuration**
- `Include.dhw.File "/common/directm.conf"`: pulls in direct-use-case macro support.
- `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=4 CaptureChannels=2 }`:
  - Declares a `Direct` use case first.
  - Comment states ordering is intentional for wine compatibility.
- `If.default.Prepend.SectionUseCase."Default"` with file `/USB-Audio/Sony/DualSense-PS5-HiFi.conf`:
  - Prepends a `Default` use case pointing to the HiFi detail file.

**Dependencies**
- Depends on `/common/directm.conf`.
- Depends on `DualSense-PS5-HiFi.conf` for concrete device definitions.

**Integration role**
- Orchestrator file: defines card identity and wires shared macros + device-specific HiFi config.
- Influences use-case discovery order seen by ALSA clients.

**Risks**
- Reordering/removing `Macro.0.DirectUseCase` could regress apps depending on direct mode enumeration behavior (explicitly noted for Wine).
- If `If.default.Prepend...` condition semantics differ across environments, default use-case exposure could vary.

**Study notes**
- Demonstrates UCM pattern: minimal top-level file + separate detailed HiFi file.
- `Macro.0` index suggests intentional precedence control.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Sony/Inzone-H9-H7-HiFi.conf`

**Purpose**
- Defines HiFi endpoint mapping for Sony INZONE H9/H7 with separate chat/game playback targets.

**Important symbols/configuration**
- `SectionDevice."Headset"`:
  - `PlaybackPCM "hw:${CardId},0"`
  - `CapturePCM "hw:${CardId},0"`
  - `CaptureChannels 1`
  - Comment `"Chat"` indicates duplex/chat stream endpoint.
- `SectionDevice."Headphones"`:
  - `PlaybackPCM "hw:${CardId},1"`
  - Comment `"Game"` indicates separate game playback endpoint.

**Dependencies**
- Uses ALSA hw subdevice indexing (`hw:${CardId},0` and `,1`).
- No external macro include in this file; relies on base UCM parser behavior.

**Integration role**
- Implements stream split across two ALSA subdevices: chat (bi-directional, mono capture) and game (playback only).
- Loaded by the parent `Inzone-H9-H7.conf` use-case declaration.

**Risks**
- Assumes stable subdevice numbering and semantics; firmware/driver changes could swap/break chat/game routing.
- Fixed `CaptureChannels 1` may constrain apps expecting stereo capture.

**Study notes**
- Compact example of multi-subdevice headset design without SplitPCM macros.
- Semantic device comments (“Chat”, “Game”) are important for UI labeling upstream.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Sony/Inzone-H9-H7.conf`

**Purpose**
- Top-level UCM file for Sony INZONE H9/H7 that exposes a single HiFi use case.

**Important symbols/configuration**
- Card comment: `"Sony Corp. INZONE H9 / INZONE H7"`.
- `SectionUseCase."HiFi"` with `File "/USB-Audio/Sony/Inzone-H9-H7-HiFi.conf"`.

**Dependencies**
- Depends directly on `Inzone-H9-H7-HiFi.conf` for device routing details.

**Integration role**
- Entry-point manifest for ALSA UCM use-case loading for this headset family.

**Risks**
- Minimal wrapper means all functional correctness is delegated to the HiFi file; missing/invalid referenced file would break use-case availability.

**Study notes**
- Straightforward one-use-case pattern contrasts with DualSense’s multi-macro + conditional/default wiring.

