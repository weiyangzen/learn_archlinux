# Research: sources/desktop/gnome-control-center/panels/system/users/data/icons/right-little-finger.svg

Source group: `group-010137-4f256aa729d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `left-index-finger.svg`
- **Purpose:** Left-hand fingerprint guidance icon with the index finger highlighted.
- **Important symbols/config:** One base hand silhouette (`<path>` + shadow path) and one green highlight `<circle cx="26.461" cy="9.203" r="5.783">`; hand geometry is transformed with `matrix(-.22259 0 0 .22259 123.725 -22.001)`.
- **Dependencies:** Raw SVG rendering only; no script/fonts/external assets.
- **Integration role:** Likely selected by fingerprint enrollment UI state for “left index finger”.
- **Risks:** `<defs><linearGradient id="a">` exists but is unused; large inline path data is hard to maintain manually.
- **Study notes:** Left-side variants reuse identical hand paths and differ mainly by highlight circle position/size.

### `left-little-finger.svg`
- **Purpose:** Left-hand icon highlighting little finger.
- **Important symbols/config:** Same base hand paths as other left files; highlight circle at `cx="2.853" cy="11.617" r="5.207"`.
- **Dependencies:** Standalone SVG primitives.
- **Integration role:** Finger-specific asset for enrollment/verification prompt.
- **Risks:** Visual consistency depends on precise circle coordinates; tiny numeric edits can mislabel finger target.
- **Study notes:** Uses same transform and palette as left-index for consistent icon family look.

### `left-middle-finger.svg`
- **Purpose:** Left-hand icon highlighting middle finger.
- **Important symbols/config:** Shared hand paths; highlight circle `cx="18.281" cy="6.839" r="5.318"`, slightly different `stroke-width` on circle (`.885327`).
- **Dependencies:** SVG-only.
- **Integration role:** Finger target indicator for middle finger step.
- **Risks:** Slightly different stroke width may produce minor visual weight mismatch across set.
- **Study notes:** Keep circle stroke/radius harmonized if redesigning icon set.

### `left-ring-finger.svg`
- **Purpose:** Left-hand icon highlighting ring finger.
- **Important symbols/config:** Same hand path pair; circle at `cx="10.432" cy="6.745" r="5.247"`.
- **Dependencies:** Native SVG renderer.
- **Integration role:** Finger selection visual for ring finger stage.
- **Risks:** Precision float values (`.96279167`) suggest editor-export artifacts; normalization could simplify diffs.
- **Study notes:** Structurally identical to other left-finger assets except circle placement.

### `left-thumb.svg`
- **Purpose:** Left-hand icon highlighting thumb.
- **Important symbols/config:** Shared hand paths; highlight circle at lower-right area `cx="37.026" cy="28.463" r="5.706"`.
- **Dependencies:** SVG only.
- **Integration role:** Thumb-specific enrollment cue.
- **Risks:** If viewBox/layout changes, thumb marker is most likely to clip due to edge placement.
- **Study notes:** Largest perceived offset among left set; good reference for thumb positioning logic.

### `print_error.svg`
- **Purpose:** “Fingerprint/print failed” status icon.
- **Important symbols/config:** Gray fingerprint-like base path (`fill:#77767b`), red error badge group (`fill:#ed333b`), and diagonal strike line (`d="m9 36 25-25"`). Includes many gradient defs that are not referenced.
- **Dependencies:** Pure SVG paths; no runtime code.
- **Integration role:** Error-state badge/icon in user/fingerprint flow.
- **Risks:** Very verbose style attribute block is noisy and brittle for manual edits; unused defs increase file clutter.
- **Study notes:** Badge uses transformed coordinate system (`matrix(1.5 0 0 -1.5 ...)`), likely exported from vector tool.

### `print_ok.svg`
- **Purpose:** “Fingerprint/print successful” status icon.
- **Important symbols/config:** Gray base print path plus green circular success/check overlay (`fill:#26a269` path). Similar unused gradient defs as error icon.
- **Dependencies:** SVG-only asset.
- **Integration role:** Success confirmation icon after scan/verification.
- **Risks:** Complex base path may be hard to visually tweak without source design file; defs bloat remains.
- **Study notes:** `print_ok` and `print_error` share a common base motif, differing by overlay semantics (check vs error badge/strike).

### `right-index-finger.svg`
- **Purpose:** Right-hand icon highlighting index finger.
- **Important symbols/config:** Mirrored highlight circle uses `transform="scale(-1 1)"` with `cx="-14.102"`; hand path transform flips to positive scale `matrix(.22259 0 0 .22259 -83.162 -22.001)`.
- **Dependencies:** SVG rendering.
- **Integration role:** Right-hand counterpart to left-index.
- **Risks:** Dual mirroring methods (path transform + circle transform) can confuse future edits.
- **Study notes:** Right-side set appears derived from left via horizontal mirroring and offset adjustments.

### `right-little-finger.svg`
- **Purpose:** Right-hand icon highlighting little finger.
- **Important symbols/config:** Same right-hand base as peers; mirrored circle `cx="-37.541" cy="11.617" r="5.207" transform="scale(-1 1)"`.
- **Dependencies:** Standalone SVG.
- **Integration role:** Finger-specific right little finger prompt.
- **Risks:** Small base transform offset differs (`-83.332`) from other right files; accidental inconsistency risk.
- **Study notes:** Check alignment consistency across right assets because translation constants are not fully uniform.

### `right-middle-finger.svg`
- **Purpose:** Right-hand icon highlighting middle finger.
- **Important symbols/config:** Mirrored circle at `cx="-22.283" cy="6.839" r="5.318"`; shared right-hand path transform `-83.162`.
- **Dependencies:** SVG primitives.
- **Integration role:** Middle finger target on right hand.
- **Risks:** Same maintainability issue from duplicated large path data.
- **Study notes:** Matches left-middle geometry by reflection, preserving icon family symmetry.

### `right-ring-finger.svg`
- **Purpose:** Right-hand icon highlighting ring finger.
- **Important symbols/config:** Circle `cx="-30.132" cy="6.745" r="5.247"` with horizontal flip transform.
- **Dependencies:** No external dependencies.
- **Integration role:** Right ring finger enrollment indicator.
- **Risks:** Repeated inline styles across files increase batch-edit error probability.
- **Study notes:** Good candidate for generation from a template + per-finger coordinate metadata.

### `right-thumb.svg`
- **Purpose:** Right-hand icon highlighting thumb.
- **Important symbols/config:** Mirrored thumb circle `cx="-3.418" cy="28.463" r="5.706"`; hand transform `matrix(.22259 0 0 .22259 -83.281 -22.001)`.
- **Dependencies:** SVG renderer only.
- **Integration role:** Right thumb prompt icon.
- **Risks:** Like left-thumb, marker near edge can be sensitive to any viewBox/canvas changes.
- **Study notes:** Translation differs slightly from other right files; verify this is intentional visual centering, not export drift.

