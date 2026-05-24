### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/animated-dark-light/contents/images_dark/360x720.gif`

**Purpose**
- Test fixture under Plasma wallpaper plugin autotests, specifically the `animated-dark-light` dark-image set.
- Intended to represent an animated dark-mode image variant at a resolution-keyed path (`360x720.gif`).

**Important symbols / configuration (from bytes shown)**
- GIF header: `GIF89a`.
- Logical screen size in payload appears `1x1` (bytes `01 00 01 00`), not `360x720`.
- Includes `NETSCAPE2.0` application extension (animation loop control), with loop count bytes indicating finite looping (appears to be `8`).
- Contains two repeated frame blocks (two image descriptors + image data), each extremely small/minimal.

**Dependencies**
- Consumed by whatever test code loads animated wallpaper assets from `contents/images_dark/...`.
- Relies on GIF89a animation support in image loading stack (Qt/image plugins used by plasma-workspace tests).

**Integration role**
- Acts as deterministic binary input for dark animated wallpaper selection/loading behavior in autotests.
- Directory naming suggests tests may resolve assets by variant (`images_dark`) and resolution path key (`360x720.gif`), regardless of actual encoded dimensions.

**Risks / caveats**
- Filename-resolution mismatch vs encoded `1x1` content may hide bugs in resolution-sensitive logic.
- Minimal/degenerate animation content may not exercise real-world timing/frame-composition behavior.
- Binary fixture is opaque in review; accidental corruption is easy and hard to detect without tooling.

**Study notes**
- If validating test intent, inspect the corresponding test source to confirm whether path name or actual GIF dimensions are asserted.
- For deeper verification, run a metadata dump (`identify`, `gifinfo`, or Qt loader debug) to confirm frame count, delays, and loop semantics.
