# Research: sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/drc/speaker_default.bin

Source group: `group-023058-baba5eb83a4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/drc/README.md`

- **Purpose**
  - Minimal provenance/build note for the DRC IPC4 blobs in this directory.
  - States blobs were exported by `sof_example_drc.m` from the SOF project.

- **Important symbols/configuration**
  - Mentions script: `src/audio/drc/tune/sof_example_drc.m` (inside SOF repo).
  - Build command: `octave --no-window-system sof_example_drc.m`.
  - Indicates Matlab/Octave-based generation flow, not hand-authored binary editing.

- **Dependencies**
  - SOF source tree (`thesofproject/sof`).
  - Octave or Matlab environment capable of running the tuning script.

- **Integration role**
  - Acts as the only in-tree documentation tying shipped `.bin` artifacts back to an upstream generation process.

- **Risks**
  - No pinned SOF commit/version, so reproducibility is weak.
  - No parameter description for presets (`passthrough`, `speaker_default`), making behavior/auditing difficult.

- **Study notes**
  - To reproduce exactly, capture SOF commit, Octave/Matlab version, and any script-local constants at generation time.


## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/drc/passthrough.bin`

- **Purpose**
  - Prebuilt IPC4 DRC blob likely representing a near-bypass/passthrough tuning profile (from filename).

- **Important symbols/configuration**
  - Size: **148 bytes**.
  - Contains ASCII magic **`SOF4`** at offset `0x08`.
  - Shared structural header with `speaker_default.bin`; payload differs in a limited set of bytes (seen via `cmp -l`), mostly around offsets ~`0x3c`–`0x70`.

- **Dependencies**
  - Consumed by SOF IPC4 audio pipeline configuration via ALSA UCM/SOF topology flow.
  - Semantics depend on SOF firmware/parser expectations for this blob format.

- **Integration role**
  - One selectable preset under `ucm2/blobs/sof/ipc4/drc`, likely used when minimal DRC coloration is desired.

- **Risks**
  - Opaque binary without inline schema; difficult to review for accidental regressions.
  - Small byte changes can materially alter dynamics behavior; no human-readable diff path.
  - If blob format evolves in SOF IPC4, stale blobs may parse incorrectly.

- **Study notes**
  - Use `xxd` + `cmp` against other presets for change localization.
  - Validate in-device audio behavior (gain, attack/release, clipping) rather than relying on filename intent.


## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/drc/speaker_default.bin`

- **Purpose**
  - Prebuilt IPC4 DRC blob likely tuned for default speaker playback protection/voicing (from filename).

- **Important symbols/configuration**
  - Size: **148 bytes** (same as passthrough).
  - Contains ASCII magic **`SOF4`** at offset `0x08`.
  - Shares most header/tail bytes with `passthrough.bin`; targeted payload differences suggest preset parameter variation, not format variation.

- **Dependencies**
  - Same runtime dependency chain as above: ALSA UCM config + SOF IPC4 firmware blob parser.

- **Integration role**
  - Default speaker-oriented DRC preset companion to passthrough variant, enabling profile-based tuning selection.

- **Risks**
  - No in-repo mapping of bytes to DRC controls (threshold/knee/ratio/time constants), so maintenance requires upstream script context.
  - Potential mismatch between “default” naming and actual hardware target if reused across boards without retuning.

- **Study notes**
  - Regenerate from SOF script when updating tuning; keep generated metadata (SOF commit, tool versions, preset parameters) alongside blobs for traceability.

