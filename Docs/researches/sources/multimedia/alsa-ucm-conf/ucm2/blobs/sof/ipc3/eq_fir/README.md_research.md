# Research: sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_fir/README.md

Source group: `group-023056-4bcf3c7063f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_fir/README.md`

- **Purpose**: Minimal provenance/build note for FIR EQ blobs in this directory.
- **Important symbols/configuration**:
  - Names the generator script: `tools/tune/eq/example_fir_eq.m`.
  - Points to upstream SOF project: `https://github.com/thesofproject/sof`.
  - Uses Octave in headless mode: `octave --no-window-system example_fir_eq.m`.
- **Dependencies**:
  - SOF source tree (specifically `tools/tune/eq` path).
  - GNU Octave runtime.
- **Integration role**: Documents how binary EQ assets (like `pass.bin`) are produced, supporting reproducibility of DSP tuning artifacts shipped in UCM blob paths.
- **Risks**:
  - No version pinning (SOF commit, Octave version, script parameters absent), so regeneration may drift.
  - No output validation/checksum guidance.
- **Study notes**:
  - To reproduce exactly, capture SOF commit hash and script input parameters.
  - Check nearby blob siblings for naming conventions that imply filter type/profile.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_fir/pass.bin`

- **Purpose**: Prebuilt binary FIR EQ blob (likely a pass-through/neutral EQ profile by filename).
- **Important symbols/configuration**:
  - File size is **96 bytes**.
  - Starts with little-endian words and includes ASCII magic `SOF` at offset `0x08`.
  - Hex layout suggests structured header/records rather than raw coefficient dump:
    - `03 00 00 00`
    - `58 00 00 00` (decimal 88, likely structure length/offset field)
    - `53 4f 46 00` (`SOF\0`)
    - Several zeroed regions and sentinel-like values (`ff ff ff ff`, `04 00 ff ff`).
- **Dependencies**:
  - Consumed by SOF/ALSA UCM integration expecting this blob format (IPC3 EQ FIR pipeline).
  - Tied to firmware/parser compatibility; not self-describing beyond embedded markers.
- **Integration role**: Runtime configuration payload selected by audio topology/UCM paths to configure an FIR EQ component.
- **Risks**:
  - Binary-only artifact is hard to review; semantic intent is opaque without generator inputs.
  - Format compatibility risk across IPC/firmware revisions.
  - Accidental corruption is easy to miss without checksum/tests.
- **Study notes**:
  - Correlate with SOF EQ blob format docs or parser code to map header fields definitively.
  - Regenerate from `example_fir_eq.m` and byte-compare to verify reproducibility.
  - Add hash metadata (or manifest) if this repo expects deterministic blobs.

