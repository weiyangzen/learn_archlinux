# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs42l43-dmic/init.conf

Source group: `group-023067-4ecf5ba22199`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs42l43-dmic/init.conf`

**Purpose**
- Initializes CS42L43 DMIC-related mixer state at boot and defines control remapping so generic microphone controls map onto hardware decimator controls.
- Attaches microphone LED behavior to relevant capture switch controls.

**Important symbols / configuration**
- `BootSequence` (base): disables `Decimator 3/4 Switch` on startup (`cset ... 0`).
- `Macro` (base): `SetLED` attaches `LED="mic"` to `Decimator 3/4 Switch`.
- `If.CS42L43B`:
  - `Condition` uses `Type ControlExists` on `Decimator 5 Switch` to detect a variant exposing extra decimators.
  - `True` branch:
    - `LibraryConfig.remap.Config` maps:
      - `Microphone Capture Switch` -> Decimator `5/6/3/4` via `vindex.0..3`
      - `Microphone Capture Volume` -> Decimator `5/6/3/4` volumes via `vindex.0..3`
    - Additional `BootSequence` disables `Decimator 5/6`.
    - Additional LED attachments for `Decimator 5/6`.
  - `False` branch:
    - Remaps only to `Decimator 3/4` (`vindex.0..1`) for switch and volume.

**Dependencies**
- ALSA UCM2 parser/features (`BootSequence`, `Macro`, conditional blocks, library remap syntax).
- Presence and exact naming of ALSA kcontrols (`cs42l43 Decimator * Switch/Volume`).
- UCM helper/action support for `SetLED`.

**Integration role**
- Acts as codec-specific initialization for CS42L43 DMIC in the UCM profile tree.
- Normalizes user-facing capture controls (`Microphone Capture Switch/Volume`) across hardware variants (2-channel vs 4-channel decimator exposure).

**Risks / failure modes**
- Hard-coded control names: any kernel/driver control rename breaks condition checks, remap, or LED hooks.
- Variant detection depends solely on `Decimator 5 Switch` existence; partial/misaligned control exposure could misclassify.
- Incorrect `vindex` ordering could swap channel/control semantics unexpectedly.
- Boot-time forced-off switches may surprise users expecting persistent capture enable state.

**Study notes**
- Verify at runtime with `amixer`/`alsactl` that:
  - control existence detection selects expected branch,
  - remapped `Microphone Capture *` controls fan out correctly,
  - mic LED follows switch toggles for all mapped decimators.
- Compare sibling codec UCM files for consistent remap/index conventions and LED macro usage.

