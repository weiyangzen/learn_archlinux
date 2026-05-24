### CHUNK Notes — `sources/desktop/kscreen/hdrcalibrator/graz.avif` (bytes `786432-1048576`)

- **Purpose**
  - This chunk is binary AVIF payload (compressed image data), likely an HDR calibration reference asset based on path/name (`kscreen/hdrcalibrator/graz.avif`).

- **Important symbols/configuration**
  - No source symbols, constants, or config keys are visible in this chunk.
  - No readable metadata strings are present in this slice; it appears to be pure encoded bitstream content.

- **Dependencies**
  - Requires AVIF decode support in the runtime/image stack (exact decoder/plugin not visible from this chunk alone).
  - If HDR calibration depends on this asset, color/HDR metadata handling in the decoder path is critical.

- **Integration role**
  - Acts as static media input for HDR calibrator workflows/tests/UI (inferred from directory context).
  - Not executable logic; integration is via file loading/rendering paths.

- **Risks**
  - Binary corruption is hard to review in diffs and can silently break image loading.
  - If ICC/CICP/HDR mastering metadata is missing or altered, calibration behavior may be wrong even if image still loads.
  - Licensing/provenance cannot be verified from this chunk.

- **Study notes**
  - Validate whole file with metadata-aware tools (`file`, `exiftool`, `avifdec --info`/equivalent) rather than chunk text.
  - Check dimensions, bit depth, color primaries/transfer, and HDR-related metadata on the full file.
  - Prefer checksum + visual regression snapshot in CI for this asset, since textual review is ineffective.
