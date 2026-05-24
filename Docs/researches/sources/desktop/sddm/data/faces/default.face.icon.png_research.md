# Research: sources/desktop/sddm/data/faces/default.face.icon.png

Source group: `group-017516-f89e45b1a968`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/data/faces/README`
- **Purpose:** Documents that this directory contains SDDM’s default avatar assets.
- **Important symbols/config:** Declares install targets `.face.icon` (regular user) and `root.face.icon` (root), with install behavior defined in `../CMakeLists.txt`.
- **Dependencies:** Build/install wiring depends on the parent CMake file; runtime consumption depends on SDDM avatar lookup conventions.
- **Integration role:** This is the contract note linking file names in this folder to installed avatar filenames used by the desktop login stack.
- **Risks:** If `CMakeLists.txt` mapping changes without updating this README, package behavior and docs can drift.
- **Study notes:** Verify `../CMakeLists.txt` install rules and destination paths to confirm packaging/runtime expectations.

### `sources/desktop/sddm/data/faces/default.face.icon.png`
- **Purpose:** Binary PNG asset for the default non-root avatar.
- **Important symbols/config:** PNG signature present; IHDR indicates `256x256`, `8-bit`, color type `6` (RGBA).
- **Dependencies:** Installed/renamed via `../CMakeLists.txt`; consumed by SDDM when resolving user `.face.icon`.
- **Integration role:** Provides fallback/default face icon shipped with SDDM data.
- **Risks:** Binary asset is opaque in code review (hard to diff); accidental replacement/compression changes can silently alter UI output.
- **Study notes:** Use `file`/ImageMagick (`identify`) during deeper audit to confirm dimensions, alpha usage, and metadata consistency with packaging.

### `sources/desktop/sddm/data/faces/root.face.icon.png`
- **Purpose:** Binary PNG asset for root account avatar.
- **Important symbols/config:** PNG signature present; IHDR indicates `256x256`, `8-bit`, color type `6` (RGBA).
- **Dependencies:** Installed/renamed via `../CMakeLists.txt`; consumed by SDDM for `root.face.icon`.
- **Integration role:** Root-specific default avatar in login manager data payload.
- **Risks:** Same binary-review limitations as above; mismatch between filename/install target can break root avatar fallback.
- **Study notes:** Confirm install path/name mapping in `../CMakeLists.txt` and compare visual/size characteristics against `default.face.icon.png` for consistency.

