# Research: sources/multimedia/libcamera/Documentation/images/rotation/rotate270Mirror.svg

Source group: `group-025346-237bef36242a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/Documentation/images/rotation/rotate0.svg`
- **Purpose:** Baseline orientation diagram (`0°`, no mirror) for libcamera rotation documentation.
- **Important symbols/config:** `rect1` outer frame, `rect2`/`rect2-5` inner blocks, `g4` grouped feature marker, `path4` triangular direction marker, `path5`-`path8-9` small indicator geometry. No transform on main scene except minor translate in `g4`.
- **Dependencies:** Plain SVG 1.1 + Inkscape metadata (`sodipodi`, `inkscape` namespaces). No runtime/library dependency.
- **Integration role:** Reference image likely paired with the 7 other variants to explain transform enums/combinations.
- **Risks:** IDs are generic and repeated across files; manual coordinate edits are error-prone; visual consistency must be manually maintained across variant set.
- **Study notes:** Treat this as the canonical source geometry; other files are transform-derived variants.

### `sources/multimedia/libcamera/Documentation/images/rotation/rotate0Mirror.svg`
- **Purpose:** Horizontal mirror version of `0°` orientation.
- **Important symbols/config:** Same primitives as `rotate0.svg`, but mirrored with `transform="scale(-1,1)"` and equivalent sign-flipped path coordinates; `g4` mirrored via `matrix(-1,0,0,1,...)`.
- **Dependencies:** SVG transform semantics + Inkscape-authored structure.
- **Integration role:** Documents mirror bit combined with zero rotation.
- **Risks:** Mixed approach (per-element transform + rewritten path coordinates) can drift from baseline if edited manually.
- **Study notes:** Good case for validating that mirror is represented consistently between shape transforms and direction indicators.

### `sources/multimedia/libcamera/Documentation/images/rotation/rotate180.svg`
- **Purpose:** `180°` rotation diagram (no mirror).
- **Important symbols/config:** Widespread `transform="scale(-1)"` or `rotate(180,...)` usage; directional triangle/path indicators inverted to bottom side.
- **Dependencies:** SVG rotate/scale transforms.
- **Integration role:** One of core cardinal rotation visuals used in docs/tutorial explanation.
- **Risks:** Rotation center values are hard-coded; small center errors would misalign grouped feature marker.
- **Study notes:** Compare against `rotate0.svg` to verify expected inversion of orientation cues.

### `sources/multimedia/libcamera/Documentation/images/rotation/rotate180Mirror.svg`
- **Purpose:** `180°` rotation + mirror variant.
- **Important symbols/config:** Uses vertical flip (`scale(1,-1)`), mirrored/inverted path direction, and `g4` matrix flip.
- **Dependencies:** SVG matrix/scale transforms; Inkscape metadata.
- **Integration role:** Completes transform matrix coverage for 180-degree branch with mirror enabled.
- **Risks:** Hard to reason visually from coordinates alone; likely needs rendered check to avoid accidental double-flip mistakes.
- **Study notes:** Conceptually equivalent to combining `rotate180` with horizontal mirror in camera transform terms; verify documentation narrative matches this geometric result.

### `sources/multimedia/libcamera/Documentation/images/rotation/rotate270.svg`
- **Purpose:** `270°` rotation (or `-90°`) without mirror.
- **Important symbols/config:** Scene elements rotated via `transform="rotate(-90)"`; `g4` rotated around explicit pivot; orientation indicator now vertical.
- **Dependencies:** SVG rotation transforms.
- **Integration role:** Cardinal rotation example for portrait orientation mapping.
- **Risks:** Pivot-point mismatch across elements can subtly break internal alignment.
- **Study notes:** Useful for understanding coordinate-system rotation direction conventions used by libcamera docs.

### `sources/multimedia/libcamera/Documentation/images/rotation/rotate270Mirror.svg`
- **Purpose:** `270°` rotation plus mirror.
- **Important symbols/config:** Uses full transform matrices (`matrix(0,-1,-1,0,...)`) rather than simple rotate/scale; mirrored vertical orientation indicator.
- **Dependencies:** SVG affine matrix interpretation.
- **Integration role:** Mirror companion for `rotate270`, likely referenced in transform-combination tables.
- **Risks:** Matrix forms are less readable than rotate/scale and harder to maintain manually.
- **Study notes:** This file is a strong candidate for regeneration from a single source template to reduce maintenance complexity.

### `sources/multimedia/libcamera/Documentation/images/rotation/rotate90.svg`
- **Purpose:** `90°` rotation diagram (no mirror).
- **Important symbols/config:** Main primitives transformed with `rotate(90)`; indicator geometry repositioned to match clockwise orientation.
- **Dependencies:** SVG rotate transform support.
- **Integration role:** Cardinal rotation diagram complementing `rotate270`.
- **Risks:** Semantic confusion possible if docs define positive rotation opposite to SVG visual convention; relies on clear surrounding text.
- **Study notes:** Compare direction marker orientation with API rotation definition to ensure no clockwise/counterclockwise ambiguity.

### `sources/multimedia/libcamera/Documentation/images/rotation/rotate90Mirror.svg`
- **Purpose:** `90°` rotation + mirror variant.
- **Important symbols/config:** Uses affine matrices (`matrix(0,1,1,0,...)`) for mirrored-rotated placement; same base IDs and primitive set as siblings.
- **Dependencies:** SVG matrix transforms + Inkscape-authored XML.
- **Integration role:** Final member of the 8-image rotation/mirror set used to illustrate all combinations.
- **Risks:** High duplication across files increases risk of inconsistent stroke widths/positions after edits.
- **Study notes:** Across all 8 files, structure is intentionally parallel; a parametric generation script could improve correctness and reduce edit overhead.

