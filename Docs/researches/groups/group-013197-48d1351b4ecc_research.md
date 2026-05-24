## `1024x768.jpg`
- **Purpose:** Test wallpaper asset in the default package’s `contents/images` set for a standard 4:3 desktop resolution name.
- **Important symbols/config:** JPEG/JFIF header present (`JFIF`, quant/Huffman tables). Embedded SOF in shown bytes looks like `1x1`, not `1024x768`.
- **Dependencies:** Qt/KImage JPEG decode support; autotest package file discovery by filename.
- **Integration role:** Exercises resolution-based image selection logic via naming convention.
- **Risks:** If tests start validating true pixel dimensions, filename/content mismatch could fail.
- **Study notes:** Confirms this fixture class may be “naming-driven” more than “pixel-driven.”

## `1080x1920.jpg`
- **Purpose:** Portrait-resolution fixture name for mobile-like orientation testing.
- **Important symbols/config:** JFIF JPEG structure; shown payload appears minimal/placeholder (`1x1` in SOF bytes).
- **Dependencies:** Same decoder and package-loader path resolution as other fixtures.
- **Integration role:** Validates portrait candidate presence in selection set.
- **Risks:** Orientation tests depending on actual bitmap dimensions may be brittle.
- **Study notes:** Treat as filename-keyed test artifact unless upstream test explicitly inspects size.

## `1280x1024.jpg`
- **Purpose:** 5:4 resolution fixture name.
- **Important symbols/config:** Standard baseline JPEG markers; apparent tiny encoded image in shown bytes.
- **Dependencies:** Filesystem lookup + JPEG plugin availability.
- **Integration role:** Coverage for less common desktop aspect ratio.
- **Risks:** Semantic drift between filename and true image geometry.
- **Study notes:** Useful for fallback-order tests where candidate names matter.

## `1280x800.jpg`
- **Purpose:** 16:10 resolution fixture name.
- **Important symbols/config:** JFIF baseline structure; appears placeholder-sized in provided bytes.
- **Dependencies:** Image loader stack in test runtime.
- **Integration role:** Expands aspect-ratio matrix for package selection logic.
- **Risks:** False confidence if logic under test should rely on decoded size.
- **Study notes:** Compare with tests to verify whether they parse metadata or only select paths.

## `1366x768.jpg`
- **Purpose:** Common laptop resolution fixture name.
- **Important symbols/config:** Valid-looking JPEG container; apparent minimal content in sample bytes.
- **Dependencies:** Same as above.
- **Integration role:** Ensures ubiquitous “HD” naming case exists in fixture package.
- **Risks:** Real-world scaling behavior may differ from placeholder payload.
- **Study notes:** Presence suggests tests emulate realistic wallpaper package catalogs.

## `1440x900.jpg`
- **Purpose:** 16:10 mid-range desktop fixture name.
- **Important symbols/config:** JPEG/JFIF with standard marker sequence; likely tiny image data.
- **Dependencies:** Decoder plugin and package traversal.
- **Integration role:** Additional candidate for best-fit resolution matching.
- **Risks:** Dimension mismatch not caught unless explicit metadata assertions exist.
- **Study notes:** Part of broad resolution sweep strategy.

## `1600x1200.jpg`
- **Purpose:** 4:3 high-resolution legacy desktop fixture.
- **Important symbols/config:** Baseline JPEG signature; sample indicates placeholder-like encoding.
- **Dependencies:** Same decoding/runtime dependencies.
- **Integration role:** Covers legacy aspect handling in chooser logic.
- **Risks:** If chooser behavior changes to content-probing, this fixture could become invalid.
- **Study notes:** Keep in sync with test intent (name-based vs decoded-size-based).

## `1680x1050.jpg`
- **Purpose:** 16:10 widescreen fixture name.
- **Important symbols/config:** JFIF markers and compressed stream present; likely minimal pixel content.
- **Dependencies:** JPEG loader, test package indexing.
- **Integration role:** Adds another close-fit candidate in desktop resolution selection.
- **Risks:** Duplicate/minimal payloads can hide decoder edge cases.
- **Study notes:** Good for path-selection tests, weak for rendering-quality tests.

## `1920x1080.jpg`
- **Purpose:** Full HD landscape fixture (important canonical target).
- **Important symbols/config:** Unlike most listed files, shown SOF bytes indicate real `1920x1080` (`0x0780 x 0x0438`). JFIF density appears `0x48` (72 DPI), different from many others (`0x60` / 96 DPI).
- **Dependencies:** JPEG decode path and any size-reading codepaths.
- **Integration role:** Likely primary “exact match” wallpaper candidate in tests.
- **Risks:** Mixed fixture realism (real-size here vs placeholder elsewhere) can cause inconsistent expectations.
- **Study notes:** This file is the best candidate to inspect when debugging dimension-aware behavior.

## `1920x1200.jpg`
- **Purpose:** 16:10 Full HD+ fixture name.
- **Important symbols/config:** Valid JPEG header pattern; shown bytes resemble placeholder-encoded tiny image.
- **Dependencies:** Standard image plugin chain.
- **Integration role:** Extends high-resolution 16:10 coverage in chooser tests.
- **Risks:** Name/content mismatch remains the main technical risk.
- **Study notes:** Useful in ranking/fallback tests around 1920x1080 vs 1920x1200.

## `2560x1440.jpg`
- **Purpose:** QHD fixture name.
- **Important symbols/config:** JFIF baseline markers; sample suggests minimal encoded pixels.
- **Dependencies:** Loader, decoder, filesystem naming.
- **Integration role:** Represents higher-density desktop tier in matching algorithm.
- **Risks:** May not expose memory/performance behavior of true large images.
- **Study notes:** Good for logical matching, not for stress/perf validation.

## `2560x1600.jpg`
- **Purpose:** 16:10 high-res fixture name.
- **Important symbols/config:** Standard JPEG marker layout; likely placeholder payload.
- **Dependencies:** Same runtime decode/discovery stack.
- **Integration role:** Adds 16:10 high-end option for best-fit tests.
- **Risks:** Could conceal bugs tied to true image dimensions/EXIF.
- **Study notes:** Pair with test assertions to confirm intended selection precedence.

## `3200x1800.jpg`
- **Purpose:** QHD+ fixture name.
- **Important symbols/config:** JFIF headers present; apparent tiny encoded content in shown data.
- **Dependencies:** Image-loading subsystem.
- **Integration role:** Supports ultra-high-resolution candidate enumeration.
- **Risks:** High-res filename without high-res payload may under-test scaling/caching paths.
- **Study notes:** Likely catalog completeness fixture.

## `3200x2000.jpg`
- **Purpose:** 16:10 ultra-high-res fixture name.
- **Important symbols/config:** Baseline JPEG structure; content appears placeholder-like.
- **Dependencies:** Same as other package images.
- **Integration role:** Completes upper-end aspect-ratio matrix.
- **Risks:** Same dimension-validation mismatch risk.
- **Study notes:** Valuable for verifying sort/match rules across close high-res names.

## `360x720.jpg`
- **Purpose:** Low-resolution portrait fixture name (mobile-like).
- **Important symbols/config:** JFIF JPEG container; likely minimal pixel payload.
- **Dependencies:** Decoder/plugin and package lookup.
- **Integration role:** Ensures small portrait options exist for fallback tests.
- **Risks:** If tests rely on decoded geometry, placeholder may mislead.
- **Study notes:** Presence indicates cross-device ratio coverage intent.

## `3840x2160.jpg`
- **Purpose:** 4K UHD fixture name.
- **Important symbols/config:** Standard JPEG header/tables visible; sample suggests placeholder body.
- **Dependencies:** Same loader/decoder infrastructure.
- **Integration role:** Top-tier landscape candidate in resolution matching.
- **Risks:** Not suitable for validating true 4K decode/performance despite filename.
- **Study notes:** Name-driven fixture for selection matrix breadth.

## `440x247.jpg`
- **Purpose:** Uncommon small landscape fixture name, likely edge-case/fallback candidate.
- **Important symbols/config:** JFIF baseline JPEG markers; shown stream appears minimal.
- **Dependencies:** Standard package image handling.
- **Integration role:** Potentially tests nonstandard ratio handling or nearest-fit heuristics.
- **Risks:** Noncanonical size name may create ambiguous expectations without explicit test comments.
- **Study notes:** Check associated test cases for why this exact dimension is included.

## `5120x2880.jpg`
- **Purpose:** 5K fixture name.
- **Important symbols/config:** JPEG/JFIF markers present; likely placeholder-sized encoded image.
- **Dependencies:** Decoder and file-based candidate enumeration.
- **Integration role:** Upper bound in wallpaper resolution catalog.
- **Risks:** Does not exercise real 5K memory/decode behavior if payload is tiny.
- **Study notes:** Best interpreted as selector-input fixture, not rendering benchmark asset.

## `720x1440.jpg`
- **Purpose:** Portrait HD-ish fixture name.
- **Important symbols/config:** Baseline JPEG container with standard tables; appears minimal content in sample.
- **Dependencies:** Same image-loading stack.
- **Integration role:** Additional portrait candidate for orientation-aware fallback.
- **Risks:** Possible mismatch between intended ratio tests and true decoded dimensions.
- **Study notes:** Together with `360x720` and `1080x1920`, forms portrait resolution ladder.

## Cross-file observations
- Most files appear to share near-identical JPEG byte structure, implying placeholder assets distinguished mainly by **filename**.
- `1920x1080.jpg` appears to be the exception with real encoded dimensions in the shown SOF bytes.
- Core integration dependency is likely the wallpaper plugin autotest logic that maps screen size/aspect to files under `package/contents/images/`.
- Main risk cluster: future tests or code paths that require actual bitmap dimensions instead of filename-based selection.
