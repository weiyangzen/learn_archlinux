# Research: sources/desktop/gtk/testsuite/svg/animation/cloned-animation-1.svg

Source group: `group-010789-ea956bca50fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/svg/animation/additive-0.svg`
- **Purpose:** Baseline snapshot at `0ms` for additive `cx` animation composition.
- **Important symbols/config:** `animate#one` runs (`0→10` over `5s`), `animate#two` inactive (starts `1000ms`), circle `cx='50'`, both `additive='sum'`.
- **Dependencies:** SVG SMIL `<animate>` timing model; `gpa:*` runtime metadata.
- **Integration role:** Expected renderer output for `additive.test` time `0`.
- **Risks:** Incorrect start-time handling could wrongly activate `#two` early.
- **Study notes:** Confirms inactive additive tracks do not contribute before `begin`.

### `sources/desktop/gtk/testsuite/svg/animation/additive-1.svg`
- **Purpose:** Snapshot at `1000ms` when both additive animations are active.
- **Important symbols/config:** Circle `cx='52'`; both animations `gpa:status='running'`.
- **Dependencies:** Additive interpolation and simultaneous animation summation.
- **Integration role:** Verifies overlap start boundary at exactly second animation `begin`.
- **Risks:** Off-by-one timing at `begin` instant can produce `51.x`/`52.x` mismatch.
- **Study notes:** Good boundary check for discrete activation + continuous interpolation.

### `sources/desktop/gtk/testsuite/svg/animation/additive-2.svg`
- **Purpose:** Mid-overlap additive snapshot at `2000ms`.
- **Important symbols/config:** `cx='55.6667'`; both tracks running.
- **Dependencies:** Linear interpolation precision and additive float summation.
- **Integration role:** Numeric regression anchor for interpolation math.
- **Risks:** Float rounding tolerance differences across backends.
- **Study notes:** Value reflects base `50` + progress from both anims.

### `sources/desktop/gtk/testsuite/svg/animation/additive-3.svg`
- **Purpose:** Later overlap snapshot at `3000ms`.
- **Important symbols/config:** `cx='59.3333'`; both animations still running.
- **Dependencies:** Time normalization over differing durations (`5s` vs `6s`).
- **Integration role:** Ensures additive contribution remains correctly phased.
- **Risks:** Mis-scaling second timeline can skew total.
- **Study notes:** Useful to validate non-equal-duration overlap behavior.

### `sources/desktop/gtk/testsuite/svg/animation/additive.svg`
- **Purpose:** Source SVG defining two additive `cx` animations.
- **Important symbols/config:** `#one begin=0 dur=5s`, `#two begin=1 dur=6s`, both `additive='sum'`.
- **Dependencies:** SMIL additive semantics.
- **Integration role:** Input fixture consumed by `additive.test`.
- **Risks:** If engine ignores additive mode, motion degenerates to override behavior.
- **Study notes:** Minimal repro for additive composition.

### `sources/desktop/gtk/testsuite/svg/animation/additive.test`
- **Purpose:** Test script driving additive fixture at 4 timestamps.
- **Important symbols/config:** `input: additive.svg`; outputs at `0/1000/2000/3000ms`.
- **Dependencies:** Test harness time-travel/snapshot facility.
- **Integration role:** Declares expected reference files for regression checks.
- **Risks:** Timestamp drift or non-deterministic stepping breaks expected diffs.
- **Study notes:** Straight time-sampling test without events.

### `sources/desktop/gtk/testsuite/svg/animation/animate-motion-0.svg`
- **Purpose:** Motion-path snapshot at start.
- **Important symbols/config:** Circle transform `translate(30,160)`; `animateMotion dur=10000ms fill=freeze`.
- **Dependencies:** Path geometry parsing and transform synthesis.
- **Integration role:** Baseline expected output for motion path.
- **Risks:** Path command normalization differences.
- **Study notes:** Start point equals first path coordinate.

### `sources/desktop/gtk/testsuite/svg/animation/animate-motion-1.svg`
- **Purpose:** Midpoint snapshot at `5000ms`.
- **Important symbols/config:** Transform at `translate(150,100)`.
- **Dependencies:** Motion interpolation along line segment.
- **Integration role:** Confirms halfway placement.
- **Risks:** Engine may incorrectly apply source `keyTimes/keyPoints` if unsupported.
- **Study notes:** Output suggests linear half distance behavior.

### `sources/desktop/gtk/testsuite/svg/animation/animate-motion-2.svg`
- **Purpose:** End-of-duration snapshot.
- **Important symbols/config:** Transform at `translate(270,40)`; `gpa:status='done'`.
- **Dependencies:** `fill='freeze'` post-animation hold.
- **Integration role:** Validates final pose and terminal status.
- **Risks:** Missing freeze could snap back.
- **Study notes:** End point equals path tail.

### `sources/desktop/gtk/testsuite/svg/animation/animate-motion-3.svg`
- **Purpose:** Late snapshot at `20000ms` after completion.
- **Important symbols/config:** Same final transform as `-2`, status remains done.
- **Dependencies:** Persistent frozen presentation value.
- **Integration role:** Verifies stable post-completion state over long delay.
- **Risks:** Incorrect cleanup may clear frozen transform.
- **Study notes:** Guards against time-overrun regressions.

### `sources/desktop/gtk/testsuite/svg/animation/animate-motion.svg`
- **Purpose:** Source fixture for basic `animateMotion`.
- **Important symbols/config:** Path line; motion has `keyTimes`/`keyPoints`, `fill='freeze'`, `dur='10s'`.
- **Dependencies:** SMIL motion, optional key-point handling.
- **Integration role:** Input for `animate-motion.test`.
- **Risks:** Partial key-point support could alter intermediate snapshots.
- **Study notes:** Test outputs imply effective linear midpoint in this engine/path case.

### `sources/desktop/gtk/testsuite/svg/animation/animate-motion.test`
- **Purpose:** Time-sampled motion test.
- **Important symbols/config:** Samples `0/5000/10000/20000ms`.
- **Dependencies:** Snapshot harness.
- **Integration role:** Compares runtime output to four references.
- **Risks:** Timing quantization around exact end (`10000ms`).
- **Study notes:** Includes one long-after-end assertion.

### `sources/desktop/gtk/testsuite/svg/animation/button-0.svg`
- **Purpose:** Initial interactive button/link state snapshot.
- **Important symbols/config:** Four rect quadrants, focus/blur-triggered fill animations; link css-state `link`.
- **Dependencies:** Focus model, hyperlink state, event-triggered SMIL begin values.
- **Integration role:** Baseline before click interaction.
- **Risks:** Focus event routing across `<a>` and child `<rect>`.
- **Study notes:** Uses `tabindex` targets and style pseudo-class assertions.

### `sources/desktop/gtk/testsuite/svg/animation/button-1.svg`
- **Purpose:** Post-click snapshot (`2000ms`) showing visited link state.
- **Important symbols/config:** `gpa:css-state='link,visited'` on anchor.
- **Dependencies:** Activation event handling and visited-state persistence.
- **Integration role:** Expected result after scripted button event.
- **Risks:** Security policies may suppress visited styling in some renderers.
- **Study notes:** Focus animations remain inactive; key check is link-state transition.

### `sources/desktop/gtk/testsuite/svg/animation/button.svg`
- **Purpose:** Source fixture for clickable animated quadrants.
- **Important symbols/config:** `rect1` focus/blur yellow↔red; link child yellow↔lightgreen.
- **Dependencies:** CSS pseudo-classes + SMIL event begin syntax.
- **Integration role:** Input for `button.test`.
- **Risks:** Coordinate percentages and hit-testing differences.
- **Study notes:** Designed to test both animation and activation behavior.

### `sources/desktop/gtk/testsuite/svg/animation/button.test`
- **Purpose:** Scripted interaction test for link activation.
- **Important symbols/config:** Click at `(48,16)` with expected `activate http://www.gtk.org`.
- **Dependencies:** Pointer/button event injection and activation assertion.
- **Integration role:** Couples behavior assertion with visual snapshot.
- **Risks:** Event coordinate mapping could miss target.
- **Study notes:** Combines functional and render validation.

### `sources/desktop/gtk/testsuite/svg/animation/clips-0.svg`
- **Purpose:** Start snapshot of `clip-path` animation between two clipPath refs.
- **Important symbols/config:** Rect `clip-path='url(#clip1)'`; animate to `url(#clip2)` over `1s`.
- **Dependencies:** Animated URL-valued presentation attributes.
- **Integration role:** Baseline for clip-path animation support.
- **Risks:** Many engines treat clip-path URL interpolation as discrete-only.
- **Study notes:** gpa marks animation running at `0ms`.

### `sources/desktop/gtk/testsuite/svg/animation/clips-1.svg`
- **Purpose:** End snapshot at `1000ms`.
- **Important symbols/config:** Rect clip-path resolved to `url(#clip2)`; animation done.
- **Dependencies:** End-state freeze semantics.
- **Integration role:** Confirms final target URL application.
- **Risks:** Failure to commit final discrete value.
- **Study notes:** Clean binary switch expected at end.

### `sources/desktop/gtk/testsuite/svg/animation/clips.svg`
- **Purpose:** Source for clip-path animation test.
- **Important symbols/config:** `values='url(#clip1);url(#clip2)'`, `fill='freeze'`.
- **Dependencies:** SMIL `values` handling on non-numeric attributes.
- **Integration role:** Input to `clips.test`.
- **Risks:** Parser acceptance of URL token formatting.
- **Study notes:** Minimal 2-keyframe discrete transition case.

### `sources/desktop/gtk/testsuite/svg/animation/clips.test`
- **Purpose:** Two-sample test for clip-path animation.
- **Important symbols/config:** Times `0` and `1000ms`.
- **Dependencies:** Snapshot harness.
- **Integration role:** Regression guard for clip-path animatability.
- **Risks:** Timing edge exactly at duration endpoint.
- **Study notes:** Small focused coverage.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation-0.svg`
- **Purpose:** Baseline for `<use>` clone + interaction-triggered animation scenario.
- **Important symbols/config:** Source group with link-triggered `animateTransform`; `<use href='#group' y='50'>`.
- **Dependencies:** Use-shadow-tree cloning, independent event/animation instances.
- **Integration role:** Initial state for complex clone behavior test.
- **Risks:** Engines often incorrectly share animation state between original and clone.
- **Study notes:** Embedded description explicitly documents expected independent triggering.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation-1.svg`
- **Purpose:** Hover-state snapshot after pointer enter original area.
- **Important symbols/config:** `gpa:css-state='hover'` on group/link/rect; rect fill turned green via CSS.
- **Dependencies:** Hover propagation through link/group in source tree.
- **Integration role:** Verifies style state before click trigger.
- **Risks:** Hover may incorrectly affect cloned instance too.
- **Study notes:** Animation still inactive here.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation-2.svg`
- **Purpose:** Snapshot after clicking original link; animation starts.
- **Important symbols/config:** `shift-on-click` running with start `2000ms`; transform begins at `translate(0,0)`.
- **Dependencies:** Event routing to correct tree instance.
- **Integration role:** Confirms original instance animation activation.
- **Risks:** Shared IDs in clone context can misroute `begin='shift.click'`.
- **Study notes:** Link also marked visited.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation-3.svg`
- **Purpose:** Mid-animation snapshot while pointer moved to clone area.
- **Important symbols/config:** Original rect at `translate(50,0)` mid-cycle; `<use>` marked hover.
- **Dependencies:** Concurrent animation + hover state updates across original/clone.
- **Integration role:** Checks independence of hover target and running transform.
- **Risks:** Hover on clone could unintentionally alter original style/anim state.
- **Study notes:** Critical regression surface for shadow-tree state isolation.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation-4.svg`
- **Purpose:** Snapshot after clicking clone area at animation end.
- **Important symbols/config:** Original animation status `done`; clone hover persists.
- **Dependencies:** Click handling on cloned link and animation completion retention.
- **Integration role:** Ensures first animation completed correctly before second interaction.
- **Risks:** Ambiguous event target if clone link ID resolution is wrong.
- **Study notes:** Good checkpoint for end-of-first-cycle behavior.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation-5.svg`
- **Purpose:** Post-pointer-leave snapshot.
- **Important symbols/config:** Hover removed; original remains visited; animation done.
- **Dependencies:** Proper hover teardown.
- **Integration role:** Tests CSS-state cleanup without mutating completed animation output.
- **Risks:** Sticky hover artifacts.
- **Study notes:** Confirms style reset on pointer leave.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation-6.svg`
- **Purpose:** Stable late snapshot at `6000ms`.
- **Important symbols/config:** Same as `-5` (done, non-hover).
- **Dependencies:** Long-term state persistence.
- **Integration role:** Catches delayed state churn bugs.
- **Risks:** Deferred invalidation could flip styles unexpectedly.
- **Study notes:** Final consistency checkpoint.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation.svg`
- **Purpose:** Source fixture for clone-tree animation/event test.
- **Important symbols/config:** `<g id='group'>` with link-triggered translate animation; `<use>` clone offset by `y=50`.
- **Dependencies:** SVG `<use>`, event-driven SMIL begin, CSS hover.
- **Integration role:** Input for multi-step interaction script.
- **Risks:** ID/reference collisions between source and clone subtrees.
- **Study notes:** Intentionally targets known browser weaknesses.

### `sources/desktop/gtk/testsuite/svg/animation/cloned-animation.test`
- **Purpose:** Event/timing script for clone animation behavior.
- **Important symbols/config:** Pointer enter/move/leave and button clicks across original and clone coordinates.
- **Dependencies:** Harness event injection + time control.
- **Integration role:** End-to-end behavioral regression for cloned interactive animations.
- **Risks:** Coordinate transforms/hit-testing inaccuracies.
- **Study notes:** Richest interaction scenario in this batch.

### `sources/desktop/gtk/testsuite/svg/animation/colors-0.svg`
- **Purpose:** Start snapshot of multi-stop color animation incl symbolic and `none`.
- **Important symbols/config:** `values` includes `url(#gpa:foreground)`, `none`; at `0ms` fill red.
- **Dependencies:** Color interpolation, symbolic color resolution, paint-none handling.
- **Integration role:** Baseline for color sequence test.
- **Risks:** Mixed value types may be mishandled across segments.
- **Study notes:** Harness likely injects symbolic palette via `.test` `colors:` line.

### `sources/desktop/gtk/testsuite/svg/animation/colors-1.svg`
- **Purpose:** `1000ms` snapshot in red→green segment.
- **Important symbols/config:** Fill `rgb(128,128,0)` (midpoint).
- **Dependencies:** sRGB interpolation.
- **Integration role:** Numeric interpolation checkpoint.
- **Risks:** Gamma-space confusion can alter midpoint.
- **Study notes:** Confirms default color interpolation (not linearRGB).

### `sources/desktop/gtk/testsuite/svg/animation/colors-10.svg`
- **Purpose:** End snapshot at `10000ms`.
- **Important symbols/config:** Fill returns red; animation status done.
- **Dependencies:** `fill='freeze'` final key value.
- **Integration role:** Terminal-state assertion.
- **Risks:** End boundary can show prior segment value if clock rounding is wrong.
- **Study notes:** Closes full keyframe cycle.

### `sources/desktop/gtk/testsuite/svg/animation/colors-2.svg`
- **Purpose:** `2000ms` snapshot at second key stop.
- **Important symbols/config:** Fill exactly green.
- **Dependencies:** KeyTimes alignment at `0.2`.
- **Integration role:** Exact keyframe value checkpoint.
- **Risks:** Floating-time mapping errors.
- **Study notes:** Segment switch location validation.

### `sources/desktop/gtk/testsuite/svg/animation/colors-3.svg`
- **Purpose:** `3000ms` snapshot transitioning toward symbolic/black segment.
- **Important symbols/config:** Fill `rgb(0,128,0)`.
- **Dependencies:** Interpolation from green to symbolic-resolved value.
- **Integration role:** Mid-segment mixed-value transition check.
- **Risks:** Symbolic color resolution timing ambiguities.
- **Study notes:** Indicates symbolic target resolves to black in this run.

### `sources/desktop/gtk/testsuite/svg/animation/colors-4.svg`
- **Purpose:** `4000ms` snapshot at symbolic/black key stop.
- **Important symbols/config:** `fill` attribute absent on circle (inherits group blue), animation still running.
- **Dependencies:** Handling of `url(#gpa:foreground) rgb(0,0,0)` composite value semantics.
- **Integration role:** Regression anchor for symbolic paint fallback behavior.
- **Risks:** Engines may keep explicit black instead of inherited/default behavior.
- **Study notes:** This is the most semantics-sensitive frame in this sequence.

### `sources/desktop/gtk/testsuite/svg/animation/colors-5.svg`
- **Purpose:** `5000ms` snapshot transitioning black→blue.
- **Important symbols/config:** Fill `rgb(0,0,128)`.
- **Dependencies:** Blue ramp interpolation.
- **Integration role:** Mid-transition check.
- **Risks:** Incorrect previous key interpretation affects this value.
- **Study notes:** Confirms continuous interpolation after symbolic segment.

### `sources/desktop/gtk/testsuite/svg/animation/colors-6.svg`
- **Purpose:** `6000ms` at blue key stop.
- **Important symbols/config:** Fill `rgb(0,0,255)`.
- **Dependencies:** KeyTimes exactness.
- **Integration role:** Keyframe correctness checkpoint.
- **Risks:** Segment boundary jitter.
- **Study notes:** End of explicit-color segment.

### `sources/desktop/gtk/testsuite/svg/animation/colors-7.svg`
- **Purpose:** `7000ms` transitioning blue→none.
- **Important symbols/config:** Fill becomes `none`.
- **Dependencies:** Discrete/non-interpolable handling toward `none`.
- **Integration role:** Tests paint deactivation.
- **Risks:** Some engines interpolate to transparent color instead of `none`.
- **Study notes:** Presence of exact `none` is intentional.

### `sources/desktop/gtk/testsuite/svg/animation/colors-8.svg`
- **Purpose:** `8000ms` at `none` key stop.
- **Important symbols/config:** Fill remains `none`.
- **Dependencies:** Stable maintenance of none value.
- **Integration role:** Confirms hold at non-paint keyframe.
- **Risks:** Fallback to inherited fill may occur incorrectly.
- **Study notes:** Important for paint server fallback rules.

### `sources/desktop/gtk/testsuite/svg/animation/colors-9.svg`
- **Purpose:** `9000ms` transition from none back to red.
- **Important symbols/config:** Fill already red here.
- **Dependencies:** Discrete jump timing from none to color.
- **Integration role:** Late-cycle reactivation check.
- **Risks:** Engines may delay jump until end.
- **Study notes:** Suggests discrete transition semantics for none/color boundary.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-0.svg`
- **Purpose:** Baseline for comparing `linearRGB` vs default color interpolation.
- **Important symbols/config:** Circle `#p` uses `color-interpolation='linearRGB'`; `#q` default interpolation.
- **Dependencies:** Color-space conversion logic.
- **Integration role:** Start frame for side-by-side interpolation comparison.
- **Risks:** Renderer may ignore `color-interpolation` on animated fill.
- **Study notes:** Clipped half-circles isolate visual difference.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-1.svg`
- **Purpose:** `1000ms` comparison frame.
- **Important symbols/config:** `#p` fill `124,124,124`; `#q` fill `51,51,51`.
- **Dependencies:** Distinct gamma behavior between linearRGB and sRGB.
- **Integration role:** Numeric evidence of interpolation-space difference.
- **Risks:** Color-management settings could alter exact numbers.
- **Study notes:** Strong discriminant frame.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-10.svg`
- **Purpose:** `10000ms` wrap-around frame for indefinite animation.
- **Important symbols/config:** Both circles back to start (no explicit fill).
- **Dependencies:** Repeat cycle reset at exact period.
- **Integration role:** Ensures periodic continuity.
- **Risks:** Phase drift on repeated cycles.
- **Study notes:** Since repeat is indefinite, status remains running.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-2.svg`
- **Purpose:** `2000ms` comparison frame.
- **Important symbols/config:** `#p=170`, `#q=102`.
- **Dependencies:** Correct eased progression from black to white.
- **Integration role:** Additional curve checkpoint.
- **Risks:** Quantization differences.
- **Study notes:** Maintains expected linearRGB brighter progression.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-3.svg`
- **Purpose:** `3000ms` comparison frame.
- **Important symbols/config:** `#p=203`, `#q=153`.
- **Dependencies:** Mid-ramp interpolation.
- **Integration role:** Detects non-linear drift.
- **Risks:** Premultiplied-alpha path could distort values.
- **Study notes:** Consistent differential trend.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-4.svg`
- **Purpose:** `4000ms` near-peak comparison.
- **Important symbols/config:** `#p=231`, `#q=204`.
- **Dependencies:** High-range interpolation handling.
- **Integration role:** Late-ramp precision checkpoint.
- **Risks:** Clamping/rounding near white.
- **Study notes:** LinearRGB still brighter.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-5.svg`
- **Purpose:** `5000ms` at white peak.
- **Important symbols/config:** Both circles `255,255,255`.
- **Dependencies:** Keyframe exactness.
- **Integration role:** Shared midpoint anchor.
- **Risks:** Off-by-one can miss full white.
- **Study notes:** Symmetry pivot for descending half.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-6.svg`
- **Purpose:** `6000ms` descending comparison.
- **Important symbols/config:** Mirrors `-4` values.
- **Dependencies:** Symmetric interpolation around midpoint.
- **Integration role:** Checks reversal consistency.
- **Risks:** Asymmetric interpolation implementation.
- **Study notes:** Expected mirror of ascending phase.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-7.svg`
- **Purpose:** `7000ms` descending frame.
- **Important symbols/config:** Mirrors `-3`.
- **Dependencies:** Time normalization on second half.
- **Integration role:** Additional symmetry checkpoint.
- **Risks:** Cumulative error across repeat cycles.
- **Study notes:** Values match expected mirrored ramp.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-8.svg`
- **Purpose:** `8000ms` descending frame.
- **Important symbols/config:** Mirrors `-2`.
- **Dependencies:** Same as above.
- **Integration role:** Regression point for later descent.
- **Risks:** Incorrect segment selection past midpoint.
- **Study notes:** Maintains distinct p/q delta.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear-9.svg`
- **Purpose:** `9000ms` near-cycle-end frame.
- **Important symbols/config:** Mirrors `-1`.
- **Dependencies:** Final segment interpolation.
- **Integration role:** Pre-wrap correctness check.
- **Risks:** End-of-cycle discontinuity.
- **Study notes:** Should transition cleanly to `-10`.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear.svg`
- **Purpose:** Source fixture for color interpolation-space comparison.
- **Important symbols/config:** Two `<animate>` elements targeting `#p` and `#q`; only `#p` sets `linearRGB`.
- **Dependencies:** SMIL target-by-`href`, color interpolation property.
- **Integration role:** Input for `colors-linear.test`.
- **Risks:** If property inheritance differs, both halves may look same.
- **Study notes:** Compact A/B experiment design.

### `sources/desktop/gtk/testsuite/svg/animation/colors-linear.test`
- **Purpose:** 0..10s sampling script for interpolation comparison.
- **Important symbols/config:** Samples every `1000ms` including `10000ms`.
- **Dependencies:** Deterministic sampling cadence.
- **Integration role:** Captures full cycle for both directions.
- **Risks:** Missing intermediate times would hide curve mismatch.
- **Study notes:** Dense sampling improves diagnosis.

### `sources/desktop/gtk/testsuite/svg/animation/colors.svg`
- **Purpose:** Source for mixed color value animation test.
- **Important symbols/config:** `values='red;...;url(#gpa:foreground);blue;none;red'`, `dur='10s'`, `fill='freeze'`.
- **Dependencies:** Symbolic color resolution and paint-type transitions.
- **Integration role:** Input to `colors.test`.
- **Risks:** Parsing of symbolic URL token and mixed paint types.
- **Study notes:** Exercises non-trivial fill value list.

### `sources/desktop/gtk/testsuite/svg/animation/colors.test`
- **Purpose:** Color animation test script with symbolic palette injection.
- **Important symbols/config:** `colors: black; green; blue; red; magenta` plus 11 timestamps.
- **Dependencies:** Harness support for symbolic color table.
- **Integration role:** Defines expected outputs `colors-0..10.svg`.
- **Risks:** Palette ordering mismatch changes symbolic resolution.
- **Study notes:** Critical for gpa symbolic color pipeline.

### `sources/desktop/gtk/testsuite/svg/animation/dashes-0.svg`
- **Purpose:** Start snapshot for dasharray animation incl transition to `none`.
- **Important symbols/config:** First animate `1 1→10 10` (running), second `10 10→none` inactive.
- **Dependencies:** Stroke dasharray interpolation and handling `none`.
- **Integration role:** Baseline for chained dash animations.
- **Risks:** Duplicate `id='dashes'` may stress ID lookup logic.
- **Study notes:** Tests sequential animation scheduling on same attribute.

### `sources/desktop/gtk/testsuite/svg/animation/dashes-1.svg`
- **Purpose:** Mid first phase (`5000ms`).
- **Important symbols/config:** `stroke-dasharray='5.5 5.5'`.
- **Dependencies:** Numeric interpolation.
- **Integration role:** Midpoint correctness check.
- **Risks:** String/list interpolation bugs.
- **Study notes:** Exact arithmetic midpoint.

### `sources/desktop/gtk/testsuite/svg/animation/dashes-2.svg`
- **Purpose:** Boundary at `10000ms` where second animation starts.
- **Important symbols/config:** First animation done (`10 10`), second running.
- **Dependencies:** Back-to-back begin alignment.
- **Integration role:** Verifies handoff between sequential anims.
- **Risks:** Race at same timestamp may skip second begin.
- **Study notes:** Important chain trigger frame.

### `sources/desktop/gtk/testsuite/svg/animation/dashes-3.svg`
- **Purpose:** End of second phase (`11000ms`) with dasharray removed.
- **Important symbols/config:** Path has no explicit `stroke-dasharray` (equivalent to none), both anims done.
- **Dependencies:** Finalization of `none` target.
- **Integration role:** Confirms non-dashed terminal state.
- **Risks:** Engine may leave stale numeric dasharray.
- **Study notes:** Endpoint for mixed numeric→keyword animation.

### `sources/desktop/gtk/testsuite/svg/animation/dashes.svg`
- **Purpose:** Source fixture for dasharray animation chain.
- **Important symbols/config:** Two animate elements on `#p` with begins at `0` and `10s`.
- **Dependencies:** SMIL list-valued attribute animation.
- **Integration role:** Input for `dashes.test`.
- **Risks:** Unsupported interpolation to `none`.
- **Study notes:** Minimal yet covers keyword transition.

### `sources/desktop/gtk/testsuite/svg/animation/dashes.test`
- **Purpose:** Sampling script for dash transitions.
- **Important symbols/config:** Samples `0`, `5000`, `10000`, `11000ms`.
- **Dependencies:** Time control.
- **Integration role:** Captures start/mid/handoff/end.
- **Risks:** Boundary frame sensitivity at `10000ms`.
- **Study notes:** Good temporal coverage with few frames.

### `sources/desktop/gtk/testsuite/svg/animation/discrete-0.svg`
- **Purpose:** Start snapshot for discrete gradient href swapping.
- **Important symbols/config:** `linearGradient#gradient href='#rg'`; animate `href` to `#yb` with repeat indefinite.
- **Dependencies:** Discrete animation semantics for non-interpolable attributes.
- **Integration role:** Baseline for discrete test.
- **Risks:** Engines may attempt interpolation or wrong switch timing.
- **Study notes:** Fill via `url(#gradient)` on rect exposes gradient link result.

### `sources/desktop/gtk/testsuite/svg/animation/discrete-1.svg`
- **Purpose:** Snapshot at `750ms` (in first 1s cycle).
- **Important symbols/config:** `gradient href='#yb'` already switched.
- **Dependencies:** Discrete mode often flips at segment start; confirms effective switch behavior.
- **Integration role:** Mid-cycle state check.
- **Risks:** Expected flip moment can differ by implementation.
- **Study notes:** Demonstrates non-linear timing compared to numeric interpolation.

### `sources/desktop/gtk/testsuite/svg/animation/discrete-2.svg`
- **Purpose:** Snapshot at `1500ms` in second cycle.
- **Important symbols/config:** `gradient href='#rg'` (switched back after repeat).
- **Dependencies:** Repeat cycle reset for discrete href animation.
- **Integration role:** Confirms periodic toggling.
- **Risks:** Repeat phase drift could stick on one gradient.
- **Study notes:** Useful to verify modulo-time behavior.

### `sources/desktop/gtk/testsuite/svg/animation/discrete.svg`
- **Purpose:** Source fixture for discrete href animation.
- **Important symbols/config:** Gradient animate from `#rg` to `#yb`, `dur='1s'`, `repeatCount='indefinite'`.
- **Dependencies:** Animated `href` support.
- **Integration role:** Input to `discrete.test`.
- **Risks:** SVG2 `href` vs legacy `xlink:href` compatibility.
- **Study notes:** Explicitly targets discrete updates.

### `sources/desktop/gtk/testsuite/svg/animation/discrete.test`
- **Purpose:** Three-sample discrete timing test.
- **Important symbols/config:** Samples at `0`, `750`, `1500ms`.
- **Dependencies:** Stable stepping.
- **Integration role:** Checks initial, within-cycle, and next-cycle states.
- **Risks:** Coarse sampling may miss transient errors.
- **Study notes:** Adequate for binary switching behavior.

### `sources/desktop/gtk/testsuite/svg/animation/filter-animation-0.svg`
- **Purpose:** Start frame for animated filter parameter.
- **Important symbols/config:** `feGaussianBlur` with animated `stdDeviation values='0;10;0'`.
- **Dependencies:** SMIL on filter primitive attributes.
- **Integration role:** Baseline for filter animation pipeline.
- **Risks:** Filter animation often has backend-specific performance/precision issues.
- **Study notes:** Filter region enlarged (`-100%..300%`) to avoid clipping.

### `sources/desktop/gtk/testsuite/svg/animation/filter-animation-1.svg`
- **Purpose:** Midpoint at `500ms`.
- **Important symbols/config:** `stdDeviation='10'` on blur node.
- **Dependencies:** Correct keyTime midpoint mapping.
- **Integration role:** Verifies peak blur reached.
- **Risks:** If animated value not materialized into DOM snapshot, mismatch appears.
- **Study notes:** Direct attribute materialization is asserted.

### `sources/desktop/gtk/testsuite/svg/animation/filter-animation-2.svg`
- **Purpose:** Full-cycle point at `1000ms`.
- **Important symbols/config:** Blur returns to implicit `0` (no `stdDeviation` attr), animation still running due to repeat.
- **Dependencies:** Repeat restart semantics.
- **Integration role:** Checks loop closure.
- **Risks:** Drift can keep residual blur.
- **Study notes:** Loop boundary frame.

### `sources/desktop/gtk/testsuite/svg/animation/filter-animation.svg`
- **Purpose:** Source fixture for blur animation.
- **Important symbols/config:** `feGaussianBlur stdDeviation='0'` animated `0→10→0` in `1s` indefinite.
- **Dependencies:** Filter and animation subsystems.
- **Integration role:** Input for `filter-animation.test`.
- **Risks:** Missing XML namespace in source may affect strict parsers.
- **Study notes:** Minimal but representative filter animation case.

### `sources/desktop/gtk/testsuite/svg/animation/filter-animation.test`
- **Purpose:** Sampling script for filter animation.
- **Important symbols/config:** Times `0`, `500`, `1000ms`.
- **Dependencies:** Snapshot harness.
- **Integration role:** Verifies start/peak/loop frames.
- **Risks:** Raster differences may complicate pixel-based comparisons.
- **Study notes:** Here snapshots are structural with gpa annotations.

### `sources/desktop/gtk/testsuite/svg/animation/focus-0.svg`
- **Purpose:** Initial state for keyboard focus traversal scenario.
- **Important symbols/config:** Toplevel `tabindex=-1`; focusable rects and link; focus/blur-triggered fill animations.
- **Dependencies:** Focus chain calculation and event-triggered animation.
- **Integration role:** Baseline for `focus*.test`.
- **Risks:** Toplevel focusability rules differ by platform.
- **Study notes:** Same core fixture reused across forward/backward tests.

### `sources/desktop/gtk/testsuite/svg/animation/focus-1.svg`
- **Purpose:** After first forward focus action.
- **Important symbols/config:** `rect1` has `gpa:css-state='focused'`, stroke applied, focus animation running.
- **Dependencies:** Focus event dispatch to `rect1`.
- **Integration role:** Verifies initial focus acquisition behavior.
- **Risks:** Focus may land on link first in some tab-order implementations.
- **Study notes:** Shows start of yellow→red fill transition.

### `sources/desktop/gtk/testsuite/svg/animation/focus-2.svg`
- **Purpose:** `1000ms` frame while rect1 remains focused.
- **Important symbols/config:** `rect1` fill now red; focus animation done.
- **Dependencies:** `fill='freeze'` retention after focus animation.
- **Integration role:** Confirms completed focused-state visual.
- **Risks:** Blur event misfire could prematurely revert.
- **Study notes:** Stable focused element state.

### `sources/desktop/gtk/testsuite/svg/animation/focus-3.svg`
- **Purpose:** After second forward focus to link.
- **Important symbols/config:** `rect1` blur animation done back to yellow; link focused and rect2 green.
- **Dependencies:** Focus transfer and link-focused event begin.
- **Integration role:** Checks chained focus/blur animation interplay.
- **Risks:** Missing blur on prior target can leave conflicting styles.
- **Study notes:** Also tests link-focused pseudo-state.

### `sources/desktop/gtk/testsuite/svg/animation/focus-4.svg`
- **Purpose:** Post-Return activation frame.
- **Important symbols/config:** Link marked `visited`; still focused with green rect2.
- **Dependencies:** Key event activation + visited-state update.
- **Integration role:** Functional activation assertion reflected in style state.
- **Risks:** Key routing could trigger wrong element.
- **Study notes:** Bridges accessibility input and animation states.

### `sources/desktop/gtk/testsuite/svg/animation/focus-5.svg`
- **Purpose:** Focus moved forward to `rect3`.
- **Important symbols/config:** Link blur animation done (rect2 back yellow), rect3 focused (stroke).
- **Dependencies:** Tab-order continuation through grouped content.
- **Integration role:** Validates focus progression after link activation.
- **Risks:** Visited link may retain focus unexpectedly.
- **Study notes:** Distinguishes focus from visited status.

### `sources/desktop/gtk/testsuite/svg/animation/focus-6.svg`
- **Purpose:** Next forward focus to `rect4`.
- **Important symbols/config:** `rect4` focused, others unfocused.
- **Dependencies:** Sequential focus navigation.
- **Integration role:** Continued focus-cycle verification.
- **Risks:** Group nesting can alter traversal order.
- **Study notes:** No animations active here, mostly css focus state.

### `sources/desktop/gtk/testsuite/svg/animation/focus-7.svg`
- **Purpose:** Next forward focus action after rect4.
- **Important symbols/config:** No element focused (cycle exit/clear in this snapshot).
- **Dependencies:** Focus wrap/clear policy.
- **Integration role:** Ensures end-of-cycle behavior is deterministic.
- **Risks:** Different toolkits wrap to first element instead of clearing.
- **Study notes:** Important platform-policy sensitive frame.

### `sources/desktop/gtk/testsuite/svg/animation/focus-8.svg`
- **Purpose:** Subsequent forward focus reacquires rect1.
- **Important symbols/config:** `rect1` focused and red; both focus/blur anims done from prior cycles.
- **Dependencies:** Focus cycle restart.
- **Integration role:** Confirms wrap-around to first focusable target.
- **Risks:** State carry-over from old animations may conflict.
- **Study notes:** Demonstrates idempotent focus-trigger behavior over cycles.

### `sources/desktop/gtk/testsuite/svg/animation/focus-backward 5.svg`
- **Purpose:** Backward traversal late-step snapshot (filename has space).
- **Important symbols/config:** Link no longer focused/visited reset to `link`; all fills yellow.
- **Dependencies:** Reverse tab traversal and style updates.
- **Integration role:** Reference for `focus-backward.test`.
- **Risks:** Space in filename can break tooling scripts.
- **Study notes:** Likely intentionally catches harness path handling robustness.

### `sources/desktop/gtk/testsuite/svg/animation/focus-backward 6.svg`
- **Purpose:** Final backward traversal snapshot.
- **Important symbols/config:** `rect4` focused with black stroke.
- **Dependencies:** Reverse-order focus wrap.
- **Integration role:** Terminal expected state after repeated backward actions.
- **Risks:** Ordering discrepancies across DOM/harness focus algorithm.
- **Study notes:** Another file with embedded space in path.

### `sources/desktop/gtk/testsuite/svg/animation/focus-backward-0.svg`
- **Purpose:** Backward test baseline.
- **Important symbols/config:** Same as initial focus fixture; no focused child.
- **Dependencies:** Focus controller initial state.
- **Integration role:** Start reference for reverse navigation script.
- **Risks:** If initial focus differs, entire sequence shifts.
- **Study notes:** Mirrors `focus-0.svg`.

### `sources/desktop/gtk/testsuite/svg/animation/focus-backward-1.svg`
- **Purpose:** After first backward focus.
- **Important symbols/config:** Focus lands on `rect4`.
- **Dependencies:** Reverse traversal from neutral state.
- **Integration role:** Ensures backward entry point is last focusable element.
- **Risks:** Could land on first element if reverse logic missing.
- **Study notes:** No animation active for rect4 (no animate nodes).

### `sources/desktop/gtk/testsuite/svg/animation/focus-backward-2.svg`
- **Purpose:** Second backward focus step.
- **Important symbols/config:** Focus on `rect3`.
- **Dependencies:** Reverse focus order through grouped elements.
- **Integration role:** Progression verification.
- **Risks:** Group boundaries may be mishandled.
- **Study notes:** Still animation-inactive target.

### `sources/desktop/gtk/testsuite/svg/animation/focus-backward-3.svg`
- **Purpose:** Later reverse step focusing link.
- **Important symbols/config:** Link focused; rect2 green; focus animation done.
- **Dependencies:** Link focus events in reverse traversal.
- **Integration role:** Checks reverse entry into anchor target.
- **Risks:** Keyboard focusability of `<a>` without tabindex may vary.
- **Study notes:** Mirrors forward behavior but reversed sequence.

### `sources/desktop/gtk/testsuite/svg/animation/focus-backward-4.svg`
- **Purpose:** Next reverse step focuses rect1.
- **Important symbols/config:** rect1 focused red; link blur done.
- **Dependencies:** Blur/focus animation chaining in reverse direction.
- **Integration role:** Validates correct handoff from link to rect1.
- **Risks:** Pending link animations may conflict with rect1 focus begin.
- **Study notes:** Key reverse counterpart to forward frame `focus-2`.

### `sources/desktop/gtk/testsuite/svg/animation/focus-backward.test`
- **Purpose:** Reverse focus traversal script.
- **Important symbols/config:** Repeated `focus: backward` commands with outputs including filenames containing spaces.
- **Dependencies:** Harness reverse focus action + path parsing.
- **Integration role:** Behavioral regression for backward navigation.
- **Risks:** Ambiguous output path tokens due to spaces.
- **Study notes:** Also exposes robustness of `.test` parser.

### `sources/desktop/gtk/testsuite/svg/animation/focus-backwards.test`
- **Purpose:** Alternate/duplicate forward focus script.
- **Important symbols/config:** Similar to `focus.test` but fewer frames (up to `focus-7.svg`).
- **Dependencies:** Same focus/key activation behavior.
- **Integration role:** Possibly legacy alias coverage.
- **Risks:** Divergence from `focus.test` can confuse maintenance.
- **Study notes:** Naming inconsistency (`backwards` vs actual forward actions).

### `sources/desktop/gtk/testsuite/svg/animation/focus.svg`
- **Purpose:** Core source fixture for focus and activation behavior.
- **Important symbols/config:** Focusable rects, link, focus/blur animations, toplevel tabindex.
- **Dependencies:** Keyboard focus engine, pseudo-class styling, SMIL begin events.
- **Integration role:** Shared input across forward/backward tests.
- **Risks:** Accessibility model differences across platforms/toolkits.
- **Study notes:** Central interactive fixture in this directory.

### `sources/desktop/gtk/testsuite/svg/animation/focus.test`
- **Purpose:** Full forward focus traversal script including wrap-around.
- **Important symbols/config:** `focus: forward`, `key: Return expect: activate ...`, outputs `focus-0..8`.
- **Dependencies:** Focus action and key activation injection.
- **Integration role:** Primary forward focus regression spec.
- **Risks:** Deterministic focus order required.
- **Study notes:** Complements backward script for bidirectional coverage.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations-0.svg`
- **Purpose:** Initial auto-generated GPA state animation snapshot with state `63` (out-of-state hidden).
- **Important symbols/config:** `gpa:states='0'`; synthesized `set` visibility + `animate stroke-dasharray`.
- **Dependencies:** GPA extension compiler/runtime (`StateChange(...)` timing syntax).
- **Integration role:** Baseline before switching to active state.
- **Risks:** Custom event syntax parsing is non-standard SVG.
- **Study notes:** Demonstrates generated machinery behind high-level `gpa:animation-*` attrs.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations-1.svg`
- **Purpose:** After state switch to `0`, animation running at `1000ms`.
- **Important symbols/config:** Circle visible; `stroke-dasharray='0.5 1'`.
- **Dependencies:** State change dispatch and automatic animation start.
- **Integration role:** Confirms state-controlled auto animation activation.
- **Risks:** Incorrect state-event ordering can keep visibility hidden.
- **Study notes:** Matches normal-direction animation midpoint.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations-2.svg`
- **Purpose:** Running snapshot at `1500ms`.
- **Important symbols/config:** `stroke-dasharray='0.75 0.5'`.
- **Dependencies:** Continuous interpolation under state-enabled interval.
- **Integration role:** Additional numeric checkpoint.
- **Risks:** Float precision and pathLength normalization issues.
- **Study notes:** Dash sum exceeds 1 due to pattern semantics, expected.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations-3.svg`
- **Purpose:** Boundary at `2000ms`.
- **Important symbols/config:** `stroke-dasharray='0 2'` loop reset point.
- **Dependencies:** Repeat-cycle restart.
- **Integration role:** Ensures periodic return in normal direction.
- **Risks:** End-state off by one frame.
- **Study notes:** Equivalent to cycle start pattern.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations-4.svg`
- **Purpose:** Next-cycle running snapshot (`3000ms`).
- **Important symbols/config:** `stroke-dasharray='0.5 1'`.
- **Dependencies:** Repeat consistency.
- **Integration role:** Confirms subsequent cycles stable.
- **Risks:** Cycle drift after repeats.
- **Study notes:** Mirrors `-1`.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations-5.svg`
- **Purpose:** Running snapshot at `3500ms`.
- **Important symbols/config:** `stroke-dasharray='0.75 0.5'`.
- **Dependencies:** Same as above.
- **Integration role:** Pre-state-change checkpoint.
- **Risks:** Pending state transition could prematurely stop animation.
- **Study notes:** Mirrors `-2`.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations-6.svg`
- **Purpose:** After switching state back to `63`; element hidden.
- **Important symbols/config:** Visibility hidden running `out-of-state` set; dash animation done.
- **Dependencies:** State-driven stop and out-of-state hide transition.
- **Integration role:** Validates teardown path.
- **Risks:** If hide is delayed, stale animated stroke may flash.
- **Study notes:** `current-start-time='3500ms'` reflects immediate post-change scheduling.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations-7.svg`
- **Purpose:** Late hidden-state snapshot.
- **Important symbols/config:** Same hidden/done state as `-6`.
- **Dependencies:** Persistent out-of-state enforcement.
- **Integration role:** Ensures no resurrection after stop.
- **Risks:** Re-entrancy bugs may restart finished animation.
- **Study notes:** Stability check.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations.svg`
- **Purpose:** High-level source fixture for GPA automatic normal-direction animation.
- **Important symbols/config:** `gpa:animation-type='automatic'`, `direction='normal'`, `duration='2000ms'`, `gpa:states='0'`.
- **Dependencies:** GPA preprocessing that expands to explicit SMIL.
- **Integration role:** Input for `gpa-animations.test`.
- **Risks:** Missing GPA expander would render static circle only.
- **Study notes:** Declarative shorthand for generated behavior.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations.test`
- **Purpose:** Script toggling GPA state and sampling auto animation.
- **Important symbols/config:** Start state `63`, then `state:0`, later back to `63`.
- **Dependencies:** Harness ability to set custom GPA state.
- **Integration role:** Verifies state-gated animation lifecycle.
- **Risks:** State-change delay/race conditions.
- **Study notes:** Covers both activation and deactivation.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2-0.svg`
- **Purpose:** Alternate-direction generated snapshot at start (hidden).
- **Important symbols/config:** `begin='gpa:states(0).begin'`, `end='...end'`, values `0 2;1 0;0 2`, duration `4000ms`.
- **Dependencies:** GPA state event namespace (`gpa:states(...)`).
- **Integration role:** Baseline for alternate-direction variant expansion.
- **Risks:** Event function syntax support is proprietary.
- **Study notes:** Shows different generated timeline than normal-direction set.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2-1.svg`
- **Purpose:** Running snapshot at `1000ms` after state 0.
- **Important symbols/config:** `stroke-dasharray='0.5 1'`; out-of-state set done.
- **Dependencies:** Same as above.
- **Integration role:** Early-cycle checkpoint for alternate behavior.
- **Risks:** Potential mismatch with expected source (test file references may be inconsistent).
- **Study notes:** Structural similarity to prior series.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2-2.svg`
- **Purpose:** `1500ms` running frame.
- **Important symbols/config:** `stroke-dasharray='0.75 0.5'`.
- **Dependencies:** Value-list interpolation.
- **Integration role:** Mid-cycle assertion.
- **Risks:** Non-uniform keyTimes could be misapplied.
- **Study notes:** Continues first half ramp.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2-3.svg`
- **Purpose:** `2000ms` midpoint peak.
- **Important symbols/config:** `stroke-dasharray='1 0'`.
- **Dependencies:** Proper interpolation to middle key in `values`.
- **Integration role:** Distinguishes alternate (there-and-back) curve from monotonic one.
- **Risks:** Renderer may treat values as pairwise linear over full duration.
- **Study notes:** Key discriminant frame for alternate direction.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2-4.svg`
- **Purpose:** `3000ms` descending frame.
- **Important symbols/config:** `stroke-dasharray='0.5 1'`.
- **Dependencies:** Second-half interpolation back to start.
- **Integration role:** Confirms symmetric return.
- **Risks:** Asymmetry due to timing errors.
- **Study notes:** Mirrors `-1`.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2-5.svg`
- **Purpose:** `3500ms` late descending frame.
- **Important symbols/config:** `stroke-dasharray='0.25 1.5'`.
- **Dependencies:** Correct interpolation near cycle end.
- **Integration role:** Pre-end numeric check.
- **Risks:** Rounding affects small values significantly.
- **Study notes:** Distinguishes alternate from normal series.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2-6.svg`
- **Purpose:** `4000ms` end of active interval, hidden again.
- **Important symbols/config:** Visibility hidden; animation done.
- **Dependencies:** State interval end handling.
- **Integration role:** Validates deactivation exactly at cycle completion.
- **Risks:** Could leave visible at end if out-of-state set misses trigger.
- **Study notes:** Transition back to hidden anchor.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2-7.svg`
- **Purpose:** Stable hidden snapshot after end.
- **Important symbols/config:** Same hidden/done state.
- **Dependencies:** Persistent out-of-state set.
- **Integration role:** Post-deactivation stability check.
- **Risks:** Unexpected re-trigger.
- **Study notes:** Final frame.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2.svg`
- **Purpose:** High-level source for GPA automatic **alternate** direction.
- **Important symbols/config:** `gpa:animation-direction='alternate'`, duration `2000ms`.
- **Dependencies:** GPA expansion pipeline.
- **Integration role:** Intended input for `gpa-animations2.test` conceptually.
- **Risks:** Test file currently references `gpa-animations.svg` (possible fixture mismatch).
- **Study notes:** Potential maintenance inconsistency worth follow-up.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-animations2.test`
- **Purpose:** Test script labeled alternate-direction but referencing normal input.
- **Important symbols/config:** `input: gpa-animations.svg` with outputs from `gpa-animations-*`.
- **Dependencies:** Harness script resolution.
- **Integration role:** Could be duplicate/erroneous copy; still a regression artifact.
- **Risks:** Mismatch between test description and input can hide alternate-direction regressions.
- **Study notes:** Flag for repo cleanup/audit.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment-0.svg`
- **Purpose:** Start snapshot for GPA attach-to-path with transition fade-in/out.
- **Important symbols/config:** Path `line` state-gated, dasharray transition anims; circle `red` attached via `animateMotion` keyPoints.
- **Dependencies:** GPA attachment synthesis + path transition + state-change delay.
- **Integration role:** Baseline for attachment behavior during state transition.
- **Risks:** Synchronization between line transition and attached marker motion.
- **Study notes:** Uses both static attachment (`keyPoints 1;1`) and transition attachments.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment-1.svg`
- **Purpose:** `500ms` after switching into state 0.
- **Important symbols/config:** Line fully drawn (`1 0`), red marker at end transform `(90,90)`.
- **Dependencies:** Fade-in transition progression and attachment end-point mapping.
- **Integration role:** Confirms attach-pos `1` behavior.
- **Risks:** Marker may lag if motion not coupled to line transition phase.
- **Study notes:** Here fade-in animation already marked done from scheduled window.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment-2.svg`
- **Purpose:** `1000ms` frame during fade-in transition window.
- **Important symbols/config:** Line dasharray `0 2`; marker at start `(10,10)` with running attach-transition.
- **Dependencies:** Transition time origin with `gpa:state-change-delay='1000ms'`.
- **Integration role:** Checks reverse/offset timing interpretation.
- **Risks:** Delay semantics are subtle; easy to invert expected positions.
- **Study notes:** Indicates this system may schedule transition around delayed state edge.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment-3.svg`
- **Purpose:** `1500ms` intermediate transition frame.
- **Important symbols/config:** Line `0.5 1`; marker at midpoint `(50,50)`.
- **Dependencies:** Coordinated interpolation line visibility + attached point.
- **Integration role:** Mid-transition coupling check.
- **Risks:** Nonlinear spline mismatch between dash and motion.
- **Study notes:** Good quantitative coupling sample.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment-4.svg`
- **Purpose:** After state changes back to 63 (`2000ms`), fade-out running.
- **Important symbols/config:** Line hidden with dash `1 0`; marker hidden-ish with running fade-out attachment from end→start.
- **Dependencies:** Outgoing transition scheduling.
- **Integration role:** Validates reverse transition path.
- **Risks:** Dual visibility and motion transitions can conflict.
- **Study notes:** Complex simultaneous status updates.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment-5.svg`
- **Purpose:** `2500ms` during fade-out.
- **Important symbols/config:** Line dash `0.5 1`; marker midpoint `(50,50)` while hidden state asserted.
- **Dependencies:** Reverse interpolation coherence.
- **Integration role:** Midpoint of deactivation transition.
- **Risks:** Marker may detach when line hidden flag applies.
- **Study notes:** Checks attachment still computes while becoming hidden.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment-6.svg`
- **Purpose:** `3000ms` end of fade-out; fully hidden/inactive.
- **Important symbols/config:** Line dash `0 2`; marker at start `(10,10)`, all transition anims done.
- **Dependencies:** Completion of reverse transition.
- **Integration role:** Terminal deactivated state assertion.
- **Risks:** Residual transform/dash values persisting beyond transition.
- **Study notes:** End-to-end closure for attach-pos 1 variant.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment.svg`
- **Purpose:** High-level GPA source for attached marker at path end.
- **Important symbols/config:** Path with `gpa:transition-type='animate'`; circle `gpa:attach-to='line'`, `gpa:attach-pos='1'`.
- **Dependencies:** GPA generator for transitions/attachments.
- **Integration role:** Input for `gpa-attachment.test`.
- **Risks:** Attachment semantics tightly coupled to generated helper animation IDs.
- **Study notes:** Declarative representation of complex generated output.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment.test`
- **Purpose:** Script for attachment transition behavior with state toggles.
- **Important symbols/config:** Starts state 63, switches to 0, later back to 63 with `500ms` sampling.
- **Dependencies:** State toggle and delayed transition handling.
- **Integration role:** Regression suite for attach-pos end-point behavior.
- **Risks:** Time/state ordering bugs likely.
- **Study notes:** Dense enough to capture both transition directions.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2-0.svg`
- **Purpose:** Start snapshot for attachment variant with `attach-pos=.5`.
- **Important symbols/config:** Static attachment keyPoints `0.5;0.5`; fade-in/out transition keyPoints `0↔0.5`.
- **Dependencies:** Fractional attach position resolution on path length.
- **Integration role:** Baseline for midpoint attachment behavior.
- **Risks:** Path-length normalization errors shift midpoint.
- **Study notes:** Similar structure to attachment-0 with different keyPoints.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2-1.svg`
- **Purpose:** `500ms` after activation.
- **Important symbols/config:** Line drawn; marker at midpoint `(50,50)`.
- **Dependencies:** Fractional path positioning.
- **Integration role:** Confirms attach-pos `.5` static point.
- **Risks:** Integer rounding might bias toward endpoint.
- **Study notes:** Key difference from attachment series (which used endpoint).

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2-2.svg`
- **Purpose:** `1000ms` transition frame.
- **Important symbols/config:** Line `0 2`; marker moved to start `(10,10)` via fade-in transition (`0→0.5` path point).
- **Dependencies:** Transition phase mapping with delayed state change.
- **Integration role:** Validates transition attachment keyPoints.
- **Risks:** Confusing temporal anchoring could invert direction.
- **Study notes:** Mirrors attachment-2 logic with midpoint target.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2-3.svg`
- **Purpose:** `1500ms` mid-transition frame.
- **Important symbols/config:** Line half-drawn; marker at `(30,30)` (quarter path).
- **Dependencies:** Linear mapping of keyPoints to geometry.
- **Integration role:** Quantitative midpoint-check for `.5` attachment transitions.
- **Risks:** Nonlinear mapping if path parameterization is arc-length-incorrect.
- **Study notes:** Strong diagnostic frame.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2-4.svg`
- **Purpose:** After state back to 63 (`2000ms`), fade-out running.
- **Important symbols/config:** Marker hidden and moving `0.5→0`.
- **Dependencies:** Reverse transition under midpoint attachment.
- **Integration role:** Deactivation path for `.5` case.
- **Risks:** Hidden state may suppress needed intermediate transform updates.
- **Study notes:** Parallel to attachment-4 but different keyPoints.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2-5.svg`
- **Purpose:** `2500ms` during fade-out.
- **Important symbols/config:** Marker at `(30,30)` while line partially dashed.
- **Dependencies:** Reverse interpolation consistency.
- **Integration role:** Mid reverse transition checkpoint.
- **Risks:** Endpoint clamping mistakes.
- **Study notes:** Symmetric with activation mid-frame.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2-6.svg`
- **Purpose:** `3000ms` end of fade-out.
- **Important symbols/config:** Marker at start `(10,10)`, hidden; transitions done.
- **Dependencies:** Proper completion and hidden-state persistence.
- **Integration role:** Terminal assertion for midpoint attachment scenario.
- **Risks:** Marker lingering at midpoint despite deactivation.
- **Study notes:** Closing frame for second attachment variant.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2.svg`
- **Purpose:** High-level GPA source for midpoint attachment.
- **Important symbols/config:** `gpa:attach-pos='.5'` on `red` circle.
- **Dependencies:** GPA attachment compiler.
- **Integration role:** Input to `gpa-attachment2.test`.
- **Risks:** Decimal parsing of `.5` in attribute value.
- **Study notes:** Direct comparative pair with `gpa-attachment.svg`.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment2.test`
- **Purpose:** State/timing script for midpoint attachment transitions.
- **Important symbols/config:** Same timeline as attachment.test with outputs `gpa-attachment2-*`.
- **Dependencies:** Identical harness features.
- **Integration role:** Regression coverage for fractional attach position.
- **Risks:** Duplicate structure may hide if expected files accidentally copied.
- **Study notes:** Useful A/B with attach-pos `1`.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3-0.svg`
- **Purpose:** Start snapshot for third attachment variant including animated dashoffset.
- **Important symbols/config:** Adds fade-in/out `stroke-dashoffset` animations; marker transition keyPoints `1↔0.5`.
- **Dependencies:** Combined dasharray + dashoffset transitions and attachment sync.
- **Integration role:** Baseline for more complex path reveal direction behavior.
- **Risks:** Coupling two stroke attributes with marker motion is fragile.
- **Study notes:** Designed to test reveal-from-end style transitions.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3-1.svg`
- **Purpose:** Post-activation frame (`2500ms`) for attachment3 variant.
- **Important symbols/config:** Line fully visible with dashoffset settled; marker at midpoint.
- **Dependencies:** Correct application of both dasharray and dashoffset end states.
- **Integration role:** Confirms combined transition reaches intended steady state.
- **Risks:** Dashoffset sign conventions can flip reveal direction and marker path assumptions.
- **Study notes:** Only one follow-up frame provided here, so this is the main validation point.

