# Research: sources/virtualization-containers/distrobox/icons/hicolor/72x72/apps/terminal-distrobox-icon.png

Source group: `group-029519-645ab823845a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/distrobox/icons/hicolor/72x72/apps/terminal-distrobox-icon.png`

### Purpose
72x72 raster app icon asset for Distrobox (`terminal-distrobox-icon`) within the `hicolor` icon theme size matrix.

### Important symbols / configuration
- PNG signature present (`89 50 4E 47`).
- `IHDR`: width `72`, height `72`, bit depth `16`, color type `6` (RGBA), non-interlaced.
- Ancillary chunks observed in header region: `cHRM`, `bKGD`, `pHYs`.
- `pHYs`: `0x60` x `0x60` (96x96 pixels/meter-equivalent metadata field values in chunk payload representation).
- File size: `9784` bytes.
- SHA-256: `449bf80c29b1570aa0a9d902097f975ae63d5483822c6624f603331181e1b248`.

### Dependencies
- Runtime dependency is the Linux icon lookup stack (freedesktop/hicolor conventions) and desktop environment icon loader.
- Build/packaging dependency is whatever install step copies `icons/hicolor/<size>/apps/*.png` into system/user icon paths.

### Integration role
- One member of a full multi-resolution icon set (`16, 22, 24, 32, 36, 48, 64, 72, 96, 128, 256`), all under the same icon name.
- Acts as the medium-high DPI fallback where exact 72px lookup is requested or nearest-size scaling is applied.

### Risks
- `16-bit RGBA` is higher precision than many icon pipelines expect; some packaging/optimization steps may silently down-convert, producing visual differences.
- If any neighboring size variants drift stylistically, DE scaling can produce inconsistent appearance across contexts.
- Binary asset diffs are opaque in code review; integrity checks (hashes or visual review) are needed for change auditing.

### Study notes
- Treat this as a binary resource, not source code: inspect via metadata (`file`, `identify`, `xxd`) and visual diff tools.
- For repo-wide icon research, verify whether these PNGs are hand-authored per size or generated from a master asset; that affects maintenance and regression risk.
- If optimizing package size, evaluate lossless PNG recompression, but preserve alpha and perceptual parity across all listed sizes.

