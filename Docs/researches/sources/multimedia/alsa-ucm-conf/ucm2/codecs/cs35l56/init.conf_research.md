# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs35l56/init.conf

Source group: `group-023064-3f8fbde28e2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs35l56/init.conf`

**Purpose**
- Initializes CS35L56 speaker-amp controls in UCM2 based on which amp indices are present (`SpeakerAmps`).
- Creates a generic user-facing control mapping (`cs35l56 Speaker Playback Switch`) to per-amp mixer controls.
- Ensures each matched amp starts with speaker switch off at boot sequence time.

**Important symbols / configuration**
- `DefineMacro.cs35l56spkInit.If.0`: Conditional macro template parameterized by `ForAmps` and `Amp`.
- `Condition` uses `RegexMatch` between `__ForAmps` and `SpeakerAmps`.
- `LibraryConfig.remap.Config.ctl.default.map`: Remaps `"cs35l56 Speaker Playback Switch"` to `"AMP${__Amp} Speaker Switch"` with `.vindex = __Amp-1`.
- `FixedBootSequence`: `cset "name='AMP${__Amp} Speaker Switch' 0"` (initially disables switch).
- `Macro ... SetLED`: Attaches `"speaker"` LED behavior to each amp switch control.
- Final `Macro [...]` block instantiates `cs35l56spkInit` for amps 1..8 with progressively narrower regexes.

**Dependencies**
- Requires UCM variables: `SpeakerAmps`, internal macro args `__ForAmps`, `__Amp`.
- Requires ALSA controls named `AMP1..AMP8 Speaker Switch` to exist in the codec/SoC mixer layer.
- Depends on UCM features/macros: `LibraryConfig.remap`, `FixedBootSequence`, and `SetLED`.

**Integration role**
- Acts as codec-specific bootstrap logic for CS35L56 under `ucm2/codecs/...`.
- Bridges hardware-specific multi-amp controls into a stable logical playback switch abstraction.
- Hooks speaker LED behavior to the same control path for UI/device-indicator consistency.

**Risks / edge cases**
- Regex-based amp detection is compact but easy to misread; e.g. amp 7 uses `"[78]"`, which assumes `SpeakerAmps` encoding is compatible.
- If control names differ from expected `AMPn Speaker Switch`, remap/boot cset will fail.
- Boot-time forced `0` may conflict with platform expectations if firmware/userspace expects persisted on-state.

**Study notes**
- Verify actual `SpeakerAmps` value format on target machines to confirm regex correctness.
- Check how `cs35l56 Speaker Playback Switch` appears in final control list after remap.
- Trace `SetLED` macro definition in the broader UCM tree to understand LED attach semantics and lifecycle.

