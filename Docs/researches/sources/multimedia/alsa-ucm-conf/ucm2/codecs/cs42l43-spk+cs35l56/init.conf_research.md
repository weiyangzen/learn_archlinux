# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs42l43-spk+cs35l56/init.conf

Source group: `group-023069-39f99de8e1e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs42l43-spk+cs35l56/init.conf`

**Purpose**
- Initializes UCM control mapping for a `cs42l43` speaker path, with optional per-amp (`cs35l56`) integration for up to 8 amplifiers.
- Unifies speaker control exposure so a logical speaker switch can drive either the codec digital switch or external amp speaker switches.

**Important symbols / configuration**
- `DefineMacro.cs35l56spkInit.If.0`
  - Parameter: `Amp` (`__Amp` internally), expected range 1–8 (per comment and macro calls).
  - `Condition { Type ControlExists; Control "name='AMP${var:__Amp} Speaker Switch'" }` gates behavior per amp.
  - On true:
    - Remaps `"cs42l43 Speaker Playback Switch"` to `"AMP${var:__Amp} Speaker Switch"` (`vindex.0 0`).
    - `FixedBootSequence` forces amp speaker switch off at boot (`cset ... 0`).
    - Attaches speaker LED to that amp switch via `SetLED`.
- Global `LibraryConfig.remap.Config`
  - Default mapping of `"cs42l43 Speaker Playback Switch"` to `"cs42l43 Speaker Digital Switch"` channels (`vindex.0 [0 1]`).
- Final `Macro` block
  - Attaches speaker LED to `"cs42l43 Speaker Digital Switch"`.
  - Invokes `cs35l56spkInit` for amps 1..8.

**Dependencies**
- ALSA UCM2 macro/condition/remap semantics (`DefineMacro`, `LibraryConfig.remap`, `FixedBootSequence`, `Macro`).
- Runtime mixer controls must exist with exact names:
  - `"cs42l43 Speaker Playback Switch"`
  - `"cs42l43 Speaker Digital Switch"`
  - `"AMP<n> Speaker Switch"` (optional, per amp).
- `SetLED` macro support in the UCM environment.

**Integration role**
- Acts as init-time policy glue between codec-level and amp-level controls.
- Provides fallback base mapping (codec digital switch), then conditionally overlays amp-specific mappings when matching controls exist.
- Connects control state to speaker LED indication.

**Risks / edge cases**
- Name mismatch of ALSA controls breaks remap/LED attachment silently or partially.
- Multiple conditional remaps target the same logical control (`cs42l43 Speaker Playback Switch`); effective precedence/order may affect which control is active when several amps exist.
- Boot-time forced `0` on amp switch may conflict with expected resume/default behavior.
- Hardcoded 1..8 amp sweep may be unnecessary/no-op on smaller systems (safe if `ControlExists` works as intended).

**Study notes**
- Verify remap merge/override behavior in UCM when multiple mappings define the same key.
- Confirm whether `SetLED` attachment is additive or last-wins when both codec and amp controls attach to `"speaker"`.
- Test on hardware with 0, 1, and multi-amp topologies to observe final control routing and boot state.

