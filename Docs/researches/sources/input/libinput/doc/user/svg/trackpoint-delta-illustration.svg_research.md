# Research: sources/input/libinput/doc/user/svg/trackpoint-delta-illustration.svg

Source group: `group-022660-4aed89a478b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/doc/user/svg/tablet-eraser-button.svg`
- **Purpose:** Diagram comparing pen vs eraser ends, with an extra hand/pen overlay likely illustrating button use on eraser side.
- **Important symbols/config:** Shared pen geometry groups (`g4304`, `g3`), labels (`Pen`, `Eraser`), dark baseline bars (`rect4136`, `rect5709`), gradient defs (`linearGradient4294`, `linearGradient4300`, `linearGradient3`).
- **Dependencies:** Pure SVG; authored in Inkscape 1.4; uses `xlink:href` gradient references and Inkscape/Sodipodi metadata.
- **Integration role:** User-doc illustration asset for stylus mode/button behavior explanation.
- **Risks:** Heavy duplicated path data and generic IDs (`path1`, `g3`) make manual edits error-prone; orientation depends on transform matrices.
- **Study notes:** Pen shape is reused via transform, not re-drawn semantically; keep gradient IDs stable when editing cloned objects.

## `sources/input/libinput/doc/user/svg/tablet-eraser-invert.svg`
- **Purpose:** Pen/eraser comparison where one stylus is inverted/flipped to visualize eraser detection by orientation.
- **Important symbols/config:** Left stylus `g4304`, inverted stylus `g5701` (negative scale transform), labeled bars and text, gradient alias `linearGradient5721`.
- **Dependencies:** Inkscape 1.4 SVG conventions; `xlink` gradient reuse.
- **Integration role:** Companion figure to eraser-mode docs, focused on physical inversion rather than explicit button overlay.
- **Risks:** Mirroring via matrix can confuse coordinate edits; duplicated long path payload increases maintenance cost.
- **Study notes:** Compared to `tablet-eraser-button.svg`, this file is cleaner (no extra hand drawing), emphasizing orientation semantics.

## `sources/input/libinput/doc/user/svg/tablet-interfaces.svg`
- **Purpose:** Annotated tablet anatomy map (pad buttons, pad ring, tool buttons, tool tip).
- **Important symbols/config:** Tablet body in `g4309`, stylus in `g4304`, annotation layer `g3663-9-5` with connector lines (`path6270` etc.) and text labels.
- **Dependencies:** Inkscape 0.91-era SVG; shared stylus gradient (`linearGradient4300`).
- **Integration role:** Foundational “interface vocabulary” figure for user documentation.
- **Risks:** Duplicate labels (`Pad buttons` repeated), many absolute coordinates, and rotated text transforms reduce readability/editability.
- **Study notes:** Treat this as the labeling reference model; many other tablet SVGs reuse its tablet/stylus primitives without labels.

## `sources/input/libinput/doc/user/svg/tablet-intuos-modes.svg`
- **Purpose:** Explains Intuos mode indicators and mode-toggle button locations.
- **Important symbols/config:** Red callouts (`#ff0000`) with arrows/lines (`path5015`, `path5051`), small indicator circles (`path5001` etc.), labels “mode indicators” and “mode toggle button.”
- **Dependencies:** Inkscape 0.91; marker defs for arrows (`marker5774`), shared stylus gradient.
- **Integration role:** Device-specific behavior illustration in tablet docs.
- **Risks:** Relies on subtle tiny circles and thin red strokes that may degrade when rasterized/scaled.
- **Study notes:** Geometry is a scaled-down derivative of the generic tablet asset; red overlays are the only semantic delta.

## `sources/input/libinput/doc/user/svg/tablet-left-handed.svg`
- **Purpose:** Side-by-side right/left-handed tablet orientation with origin/zero direction callouts.
- **Important symbols/config:** Two mirrored tablet renderings (`g5394`, `g5413`), red coordinate arrows and labels (`origin`, `zero`), mirrored stylus group (`g5435`).
- **Dependencies:** Inkscape 0.91; marker-based arrows (`Arrow1Lend`, `marker5732`), gradient reuse.
- **Integration role:** Documents coordinate/frame changes for handedness settings.
- **Risks:** Multiple nested transforms and mirrored groups can cause accidental reversed semantics if edited without matrix awareness.
- **Study notes:** This is largely compositional reuse of `tablet.svg` components plus red pedagogical overlays.

## `sources/input/libinput/doc/user/svg/tablet-out-of-bounds.svg`
- **Purpose:** Visualizes active area/out-of-bounds behavior on a tablet-like surface.
- **Important symbols/config:** Base tablet rectangle, red-toned active area (`rect4140`), black inner rectangle (`rect7078`), mirrored side controls (`g7041`, `g7054`).
- **Dependencies:** Inkscape 0.91; no gradients, mostly flat fills.
- **Integration role:** Clarifies when tool position is outside effective sensing bounds.
- **Risks:** Semantic meaning of red vs black regions is not self-documenting in SVG alone; requires surrounding doc text.
- **Study notes:** Good example of mirrored control clusters via `matrix(-1,0,0,1,...)`.

## `sources/input/libinput/doc/user/svg/tablet-touch-arbitration.svg`
- **Purpose:** Shows tablet touch arbitration regions with two stylus positions.
- **Important symbols/config:** Separate `layer2` “area” rectangles (`rect1`, `rect3`) in red tint over tablet, mirrored stylus groups in `layer3`.
- **Dependencies:** Inkscape 1.4.3; layered structure (`tablet`, `area`, `stylus`) and gradient refs.
- **Integration role:** Behavioral figure for touch/stylus interaction precedence.
- **Risks:** Large filled overlays may obscure base details; semantic meaning depends on color interpretation.
- **Study notes:** Layer separation is cleaner than older files and useful for selective export/edit.

## `sources/input/libinput/doc/user/svg/tablet.svg`
- **Purpose:** Canonical base tablet + stylus illustration.
- **Important symbols/config:** Tablet body cluster `g4309`, stylus `g4304`, core gradient `linearGradient4294/4300`.
- **Dependencies:** Inkscape 0.91 format, shared IDs reused by derivative assets.
- **Integration role:** Reusable source art for many tablet-related diagrams.
- **Risks:** Acts as template; if IDs/geometry are changed, downstream consistency across sibling SVGs may break.
- **Study notes:** Treat as baseline geometry reference when comparing specialized tablet diagrams.

## `sources/input/libinput/doc/user/svg/tap-n-drag.svg`
- **Purpose:** Multi-panel gesture sequence diagram for tap-and-drag (steps a–f).
- **Important symbols/config:** Repeated trackpad/hand scenes grouped (`g6226`, `g5747`, `g6193`, `g6251`), arrows/markers indicating movement and direction, caption texts for each step.
- **Dependencies:** Inkscape 0.91; extensive marker defs and repeated transformed groups.
- **Integration role:** Procedural UX documentation for gesture state progression.
- **Risks:** Very high duplication and coordinate complexity; easy to desync one panel from others during edits.
- **Study notes:** Best maintained by editing one canonical panel then cloning transforms, rather than hand-editing all panels.

## `sources/input/libinput/doc/user/svg/thumb-detection.svg`
- **Purpose:** Demonstrates thumb-detection zones on a touchpad with hand contact.
- **Important symbols/config:** Base pad rectangle, highlighted lower bands (`rect4788`, `rect4149`) in dark red tint, overlaid hand/thumb shape group (`g4151`).
- **Dependencies:** Inkscape 0.91; flat fills/strokes.
- **Integration role:** Explains palm/thumb rejection heuristics spatially.
- **Risks:** Zone meaning depends on external textual explanation; color subtlety may be lost in low-contrast renderers.
- **Study notes:** Uses both detailed stylus/hand template and custom thumb patch to indicate contact morphology.

## `sources/input/libinput/doc/user/svg/top-software-buttons.svg`
- **Purpose:** Illustrates top software button regions across multiple panel states with stylus positions.
- **Important symbols/config:** Three dark rectangular device panels, red top guide lines, dashed central divider, multiple transformed hand/stylus overlays.
- **Dependencies:** Inkscape 0.91; no external assets.
- **Integration role:** Likely supports docs on software-defined top-button segmentation/interactions.
- **Risks:** Missing textual labels inside SVG makes interpretation doc-dependent; repeated near-identical groups can drift.
- **Study notes:** Visual semantics are positional (top-edge zones), not textual; keep panel alignment consistent when modifying.

## `sources/input/libinput/doc/user/svg/touchscreen-gestures.svg`
- **Purpose:** Side-by-side touchscreen gesture illustration (two-finger relative movement/arrows).
- **Important symbols/config:** Two touchscreens, highlighted contact regions (light yellow rects), two stylus/finger instances per panel, opposing arrow markers (`Arrow2Lstart`/`Arrow2Lend` and variants).
- **Dependencies:** Inkscape 0.91; heavy marker usage for directionality.
- **Integration role:** Documents gesture direction semantics and multi-touch motion relation.
- **Risks:** Marker direction semantics can invert if paths are reversed; duplicated group blocks increase inconsistency risk.
- **Study notes:** Arrows are the core semantic layer; geometry reuse is secondary.

## `sources/input/libinput/doc/user/svg/trackpoint-delta-illustration.svg`
- **Purpose:** Quantitative explanatory plot of event timing vs delta values under varying physical pressure.
- **Important symbols/config:** Gnuplot-generated canvas with two series: red “time between events” and blue “(x, y) delta values,” annotated arrows/text (“minimum possible interval”, “delta is 1”).
- **Dependencies:** Generated by GNUPLOT 5.0 patchlevel 6, not Inkscape; uses raw path polylines and SVG defs for point styles.
- **Integration role:** Conceptual performance/algorithm explanation figure in trackpoint docs.
- **Risks:** Regeneration likely required for data changes; manual path editing is impractical.
- **Study notes:** Unlike hand-drawn assets, this is data-driven; preserve source plotting script/workflow if available.

## `sources/input/libinput/doc/user/svg/twofinger-scrolling.svg`
- **Purpose:** Two-panel demonstration of two-finger scrolling directions (horizontal vs vertical emphasis).
- **Important symbols/config:** Two large pad scenes (`g10781`, `g10793`), arrowed motion paths (`path3702`, `path8036`) using `Arrow1Lstart/Arrow1Lend`, two finger/stylus contact groups per panel.
- **Dependencies:** Plain SVG (older style), marker defs for bidirectional arrows.
- **Integration role:** User-facing gesture tutorial asset for two-finger scroll mechanics.
- **Risks:** Ambiguity if arrows are visually subtle at small sizes; transform-heavy finger glyphs can be hard to reposition precisely.
- **Study notes:** Clear pedagogical structure: same device art reused, only motion vector differs between panels.

