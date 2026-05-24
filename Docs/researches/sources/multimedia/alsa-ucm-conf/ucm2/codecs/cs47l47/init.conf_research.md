# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs47l47/init.conf

Source group: `group-023072-87a152308dd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs47l47/init.conf`

**Purpose**
- Defines CS47L47-specific ALSA UCM control remaps so higher-level, readable control names (Jack Mic / Headphone) point to underlying codec mixer controls.

**Important symbols / configuration**
- `LibraryConfig.remap.Config`: Remapping section for ALSA control names.
- Two `ctl.default.map` blocks:
  - **Mic capture remap**
    - `cs47l47 Jack Microphone Capture Switch` → `cs47l47 FU 36 Channel Switch` (`vindex.0 -> 0`, `vindex.1 -> 1`)
    - `cs47l47 Jack Microphone Capture Volume` → `cs47l47 FU 36 Channel Volume` (`vindex.0 -> 0`, `vindex.1 -> 1`)
  - **Headphone playback remap**
    - `cs47l47 Headphone Playback Switch` → `cs47l47 FU 41 Channel Switch` (`vindex.0 -> 0`, `vindex.1 -> 1`)
    - `cs47l47 Headphone Playback Volume` → `cs47l47 FU 41 Channel Volume` (`vindex.0 -> 0`, `vindex.1 -> 1`)
- `vindex` usage indicates explicit per-channel (likely L/R) mapping.

**Dependencies**
- ALSA UCM2 config parsing and remap support.
- Kernel/codec driver exposing exact mixer control names (`FU 36`, `FU 41` controls).
- CS47L47 topology/control graph consistency with these feature-unit IDs.

**Integration role**
- Acts as codec init-layer normalization: UCM use-cases and userspace can reference stable semantic control names while hardware-specific FU controls remain implementation detail.

**Risks / fragility**
- Hard-coded control strings can break if driver/topology renames controls.
- Assumes 2-channel mapping (`vindex.0/.1`); non-stereo or reordered channels would mis-map.
- Split into multiple `ctl.default.map` blocks; behavior depends on parser merge semantics (typically additive, but worth verifying in edge cases).

**Study notes**
- Validate runtime controls via `amixer`/`alsactl` on target hardware to confirm names and indices.
- Cross-check with other codec `init.conf` files to see whether FU numbering is stable convention or board-specific artifact.


