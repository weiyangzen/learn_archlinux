# Research: sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-front-right-of-center.svg

Source group: `group-010095-2bc5b0c9a12d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-center-back.svg`
- **Purpose:** Symbolic icon for a *center-back* speaker position in GNOME sound UI.
- **Important symbols/config:** Single `<path id="path2">`; 16x16 canvas (`width/height/viewBox`); hardcoded `fill="#2e3436"`; Inkscape/Sodipodi metadata present.
- **Dependencies:** Standard SVG 1.1 rendering; no external assets, fonts, or CSS references.
- **Integration role:** Filename-based asset likely selected by channel-position mapping in the sound panel.
- **Risks:** Hardcoded fill (not `currentColor`) can reduce theme flexibility; editing path geometry can break visual consistency with adjacent channel icons.
- **Study notes:** Shape combines cabinet body + upper arc cue indicating “back/center orientation.”

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-center.svg`
- **Purpose:** Symbolic icon for a *center/front-center* speaker position.
- **Important symbols/config:** Single path, 16x16 viewbox, fill `#2e3436`, Inkscape metadata.
- **Dependencies:** Pure inline SVG path data.
- **Integration role:** Companion to center-back icon; used where center channel is represented in layout/testing UI.
- **Risks:** Similarity to `audio-speaker-center-back.svg` means small path edits can invert semantics.
- **Study notes:** Appears as a vertical mirror/variant of center-back motif, signaling opposite directionality.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-front-left-of-center.svg`
- **Purpose:** Symbolic icon for *front-left-of-center* speaker channel.
- **Important symbols/config:** Single complex path with angled/diagonal geometry; 16x16; fill `#2e3436`; metadata includes `sodipodi:docname="audio-speaker-left-of-center.svg"` (name mismatch vs filename).
- **Dependencies:** SVG renderer only.
- **Integration role:** Positional icon for surround setups with extra front channels.
- **Risks:** Filename/docname mismatch may confuse maintainers; highly detailed path harder to tweak safely.
- **Study notes:** Encodes both speaker glyph and directional wave toward front-left-of-center.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-front-right-of-center.svg`
- **Purpose:** Symbolic icon for *front-right-of-center* speaker channel.
- **Important symbols/config:** Single path; 16x16; fill `#2e3436`; metadata docname is `audio-speaker-right-of-center.svg` (mismatch with filename).
- **Dependencies:** Inline SVG path only.
- **Integration role:** Right-side counterpart to front-left-of-center icon in channel maps.
- **Risks:** Metadata/file naming inconsistency; minor geometric edits can break left/right mirror parity.
- **Study notes:** Designed as mirrored pair with front-left-of-center for visual symmetry.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-left-back.svg`
- **Purpose:** Symbolic icon for *left-back* speaker position.
- **Important symbols/config:** Single path; 16x16; fill `#2e3436`; includes Inkscape editor metadata.
- **Dependencies:** SVG path rendering only.
- **Integration role:** Used in surround/back-channel visualization and possibly speaker-test selection.
- **Risks:** Dense path data makes manual edits error-prone; semantic confusion possible with `left.svg`/`left-side.svg`.
- **Study notes:** Combines a cabinet-like segment and curved propagation cue oriented to left-back.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-left-side.svg`
- **Purpose:** Symbolic icon for *left-side* speaker position.
- **Important symbols/config:** Single path; 16x16; fill `#2e3436`; metadata from Inkscape.
- **Dependencies:** No external references.
- **Integration role:** Represents side channel in multichannel layouts (e.g., 5.1/7.1 variants).
- **Risks:** Hardcoded color may limit automatic recolor behavior depending on icon pipeline.
- **Study notes:** More horizontal speaker body cue than `left.svg`; intended to distinguish “side” from “front/back left.”

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-left.svg`
- **Purpose:** Symbolic icon for *left* speaker position.
- **Important symbols/config:** Single path; 16x16; fill `#2e3436`; Inkscape metadata.
- **Dependencies:** SVG-only.
- **Integration role:** Base left-channel icon in stereo/surround representations.
- **Risks:** Very similar family styling requires strict consistency; accidental asymmetry with `audio-speaker-right.svg` is a maintenance hazard.
- **Study notes:** Acts as canonical left-channel glyph; other left variants extend/rotate its directional language.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-right-back.svg`
- **Purpose:** Symbolic icon for *right-back* speaker channel.
- **Important symbols/config:** Single path; 16x16; fill `#2e3436`; Inkscape metadata.
- **Dependencies:** Standard SVG rendering.
- **Integration role:** Right-back counterpart in surround channel diagrams.
- **Risks:** Mirror-pair drift risk relative to `left-back`; geometry is complex for hand edits.
- **Study notes:** Appears as mirrored analog of left-back icon with equivalent visual weight.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-right-side.svg`
- **Purpose:** Symbolic icon for *right-side* speaker channel.
- **Important symbols/config:** Single path; 16x16; fill `#2e3436`; Inkscape metadata.
- **Dependencies:** Self-contained SVG.
- **Integration role:** Side-right representation paired with left-side in multichannel setups.
- **Risks:** The “side” vs “right/front-right” distinction is subtle; icon regressions could reduce channel clarity.
- **Study notes:** Path is near-mirror counterpart of left-side with directional wave on opposite side.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-speaker-right.svg`
- **Purpose:** Symbolic icon for *right* speaker channel.
- **Important symbols/config:** Single path; 16x16; fill `#2e3436`; Inkscape metadata.
- **Dependencies:** Inline geometry only.
- **Integration role:** Core right-channel icon (stereo baseline, also used in larger layouts).
- **Risks:** Must stay visually balanced with `audio-speaker-left.svg`; hardcoded fill may constrain theming paths.
- **Study notes:** Canonical right-channel glyph; a reference point for validating mirrored siblings.

### `sources/desktop/gnome-control-center/panels/sound/icons/audio-subwoofer.svg`
- **Purpose:** Symbolic icon for *subwoofer/LFE* channel.
- **Important symbols/config:** Uses nested `<g>` transforms (`matrix(3.7795...)` and translate), one visible rounded `<rect>`, one curved `<path>`, plus an invisible rectangle (`fill-opacity:0`) likely as alignment frame; fill `#2e3436`.
- **Dependencies:** SVG groups/transforms; no external resources.
- **Integration role:** Distinct low-frequency speaker glyph in channel selection/testing UI.
- **Risks:** Transform-heavy construction is harder to edit than single-path icons; hidden frame rect can be mistakenly removed and affect alignment.
- **Study notes:** Unlike other speaker icons, this is built from primitive shapes and transform scaling, not one monolithic path.

### `sources/desktop/gnome-control-center/panels/sound/icons/org.gnome.Settings-sound-symbolic.svg`
- **Purpose:** Main symbolic icon for GNOME Settings “Sound” panel/application context.
- **Important symbols/config:** Single `<path>` containing speaker body plus “mute/volume control” marks (slash/line motifs); 16x16 viewbox; no Inkscape metadata block.
- **Dependencies:** Pure SVG path; self-contained.
- **Integration role:** High-level panel icon (`org.gnome.Settings-sound-symbolic`) used outside per-channel mapping.
- **Risks:** Dense all-in-one path complicates partial edits; semantically overloaded glyph can lose clarity at 16px if altered.
- **Study notes:** Stylistically aligned with GNOME symbolic icon set; combines device and state/action cues in one mark.

