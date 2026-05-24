# Research: sources/multimedia/alsa-ucm-conf/ucm2/HDA/HiFi-analog.conf

Source group: `group-022926-0c20c4478a89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/HDA/HDA.conf`
- **Purpose:** Top-level HDA UCM dispatcher. Decides whether this card/model should use HDA UCM, then registers the `HiFi` use case or emits a hard error.
- **Important symbols/config:**
  - `Define.AcpCardId` via `find-card` regex for ACP companion cards.
  - `Define.Use` / `Define.Done` are gating flags controlling activation and final error suppression.
  - `Define.DeviceMic` defaults to `"Mic"`, switched to `"Mic2"` when ACP is present.
  - `If.dualcodec` detects `"DualCodecs"` in `CardLongName` and hands off to `/HDA/DualCodecs/DualCodecs.conf`.
- **Dependencies:** `/HDA/HiFi.conf`, optional `/HDA/init.conf`, `/common/ctl/led.conf`, and DualCodecs include.
- **Integration role:** Entry point for sof-hda-dsp style cards; establishes card-type branching before per-verb/device configs.
- **Risks:** Behavior hinges on string/control detection (`CardLongName`, `ControlExists`); mismatches can fall through to `If.err` and fail with “UCM is not supported…”.
- **Study notes:** `Define.Done` is used as a “handled” marker across branches; tracing where it is set explains why unsupported models error out.

### `sources/multimedia/alsa-ucm-conf/ucm2/HDA/Hdmi.conf`
- **Purpose:** Declares up to six HDMI playback devices for HDA.
- **Important symbols/config:**
  - Imports `/codecs/hda/hdmi.conf` macro definitions.
  - Creates HDMI device mappings: `(1->3)`, `(2->7)`, `(3->8)`, `(4->9)`, `(5->10)`, `(6->11)` with rising priorities `1100..1600`.
- **Dependencies:** Macro `HDMI` from `/codecs/hda/hdmi.conf`.
- **Integration role:** Included by `HiFi.conf` to add digital outputs alongside analog paths.
- **Risks:** `If.hdmi6` invokes `True.Macro.hdmi5.HDMI` (label mismatch likely typo). Could cause identifier collision/override ambiguity depending on UCM parser behavior.
- **Study notes:** Device numbering/priorities are policy signals for route preference and port ordering in user space.

### `sources/multimedia/alsa-ucm-conf/ucm2/HDA/HiFi-acp.conf`
- **Purpose:** Adds ACP digital microphone capture device (`Mic1`) when ACP companion card is detected.
- **Important symbols/config:**
  - `CapturePCM "hw:${var:AcpCardId}"` routes capture to ACP card, not primary `CardId`.
  - Uses `CaptureMixerElem "Mic ACP LED"` + `CaptureSwitch "Mic ACP LED Capture Switch"` to bind mic state/LED behavior.
- **Dependencies:** Requires `AcpCardId` and ACP LED controls prepared by top-level logic/macros.
- **Integration role:** Complements analog HDA config in mixed ACP+HDA platforms.
- **Risks:** If ACP card ID detection or ACP LED controls differ on hardware, this device may appear but not function.
- **Study notes:** This is intentionally minimal; analog mics are still handled in `HiFi-analog.conf`/`HiFi-mic.conf`.

### `sources/multimedia/alsa-ucm-conf/ucm2/HDA/HiFi-analog.conf`
- **Purpose:** Builds generic analog playback/capture device sections for HDA cards using runtime control probing.
- **Important symbols/config:**
  - Dynamic variable selection for output controls: `spkvol`, `hpvol`, `loctl`, `lovol`, `hpjack`, `LineDevice`.
  - Fallback chain to `Master` when dedicated speaker/line/headphone controls are absent.
  - Defines `SectionDevice."Headphones"`, `"Speaker"`, `"Line${LineDevice}"`, optional `"Line2"` with enable/disable sequences.
  - Includes `/HDA/HiFi-mic.conf` only when `Capture Switch` exists.
- **Dependencies:** ALSA control namespace (`ControlExists` checks), plus `HiFi-mic.conf`.
- **Integration role:** Main analog device constructor used by `HiFi.conf`; maps codec variability into consistent UCM devices.
- **Risks:** Heavy dependence on exact control names; vendor naming deviations can mis-detect outputs, conflicts, or jack mapping.
- **Study notes:** Conflict modeling (`ConflictingDevice`) is key to preventing mutually-exclusive endpoints from being enabled together.

### `sources/multimedia/alsa-ucm-conf/ucm2/HDA/HiFi-mic.conf`
- **Purpose:** Generic analog microphone discovery and `SectionDevice` generation for varied HDA input topologies.
- **Important symbols/config:**
  - Detects source selector control (`Input Source` or `Capture Source`) and jack controls (`Mic Jack`, `Headset Mic Jack`, `Headphone Mic Jack`).
  - Handles DMIC-present case by reserving `Mic1` (DMIC) and shifting analog devices to `Mic2+`.
  - Assigns up to four mic devices (`DeviceMic...DeviceMic4`) with names/comments/jacks/priorities.
  - `DefineMacro.HDACaptureDevice` centralizes capture device creation with optional source-set `EnableSequence` and conflict wiring.
- **Dependencies:** Expected ALSA controls/enums (`Internal Mic`, `Headset Mic`, `Headphone Mic`, `Mic`) and UCM naming conventions.
- **Integration role:** Included by analog config to normalize many codec-specific mic permutations into stable UCM device entries.
- **Risks:** Complex branching and repeated conditional blocks increase maintenance risk; enum/string mismatch can silently drop mic devices.
- **Study notes:** The macro-based pattern is the main abstraction; understanding `ConflictCondition*` inputs explains generated exclusivity rules.

### `sources/multimedia/alsa-ucm-conf/ucm2/HDA/HiFi.conf`
- **Purpose:** Defines the `HiFi` verb and composes analog/ACP/HDMI sub-configurations.
- **Important symbols/config:**
  - `SectionVerb` with `EnableSequence [ disdevall "" ]` and `Value.TQ "HiFi"`.
  - Includes analog only if `Master Playback Switch` exists.
  - ACP branch: include `HiFi-acp.conf` plus `HiFi-analog.conf` when ACP card exists; otherwise analog only.
  - Unconditionally includes HDMI block via always-true condition (`Type String Empty ""`).
- **Dependencies:** `/HDA/HiFi-analog.conf`, `/HDA/HiFi-acp.conf`, `/HDA/Hdmi.conf`.
- **Integration role:** Core per-verb assembly file referenced by `HDA.conf`.
- **Risks:** If analog control probe fails, only HDMI paths may remain; ACP branch correctness depends on `AcpCardId` detection upstream.
- **Study notes:** This is composition glue; most hardware-specific logic lives in included files.

### `sources/multimedia/alsa-ucm-conf/ucm2/HDA/init.conf`
- **Purpose:** Boot-time mixer initialization for common HDA controls.
- **Important symbols/config:**
  - Disables `Auto-Mute Mode` if present.
  - Sets `Master`, `Speaker`, `Headphone`, `Capture` volumes to `60%`.
  - Turns `Master` on, but explicitly turns `Speaker`/`Headphone` off initially.
- **Dependencies:** Triggered from `HDA.conf` analog branch; relies on control existence.
- **Integration role:** Establishes predictable baseline mixer state before use-case device switching.
- **Risks:** Static defaults may be undesirable on some hardware/policies (e.g., forced speaker/headphone off, fixed 60% levels).
- **Study notes:** Conservative startup strategy avoids unintended output blast; actual endpoint activation is deferred to device `EnableSequence`s.

