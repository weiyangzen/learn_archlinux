## `sources/desktop/kscreen/hdrcalibrator/graz.avif` (chunk `1048576-1310720`)

- **Purpose:** This chunk is raw binary data from an `.avif` image asset, likely used by KScreen’s HDR calibrator as reference/test media (inferred from path `hdrcalibrator`).
- **Important symbols/configuration:** No human-readable symbols, constants, or config keys are visible in this chunk. It appears to be compressed image payload, not source code or text metadata.
- **Dependencies:** Practical use depends on AVIF decode support in the stack (typically image codec support via system libraries/plugins and the app’s image-loading layer).
- **Integration role:** Functions as a static resource file in the desktop/KScreen source tree; likely loaded at runtime by calibration UI/workflow code rather than compiled logic.
- **Risks:**  
- Binary assets are hard to review in diffs; accidental corruption is easy to miss.  
- AVIF support can vary by platform/package build, causing runtime load failures.  
- File size and multiple embedded assets can increase repo weight and packaging footprint.  
- License/provenance of bundled media must be tracked explicitly.
- **Study notes:**  
- Since this is a partial binary chunk, structural validation needs full-file tools (`file`, `avifdec`, `exiftool`, `ffprobe`).  
- Record checksum (`sha256sum`) for integrity tracking across updates.  
- Verify where this asset is referenced in code/resource manifests (`rg "graz\.avif|hdrcalibrator"`).
