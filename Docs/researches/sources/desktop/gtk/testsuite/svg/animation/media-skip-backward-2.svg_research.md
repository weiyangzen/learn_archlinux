# Research: sources/desktop/gtk/testsuite/svg/animation/media-skip-backward-2.svg

Source group: `group-010790-0f0b470c46ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3-2.svg`
- **Purpose:** Mid-transition snapshot (`time-since-load=3000ms`) for attachment behavior when state is `0`.
- **Important symbols/config:** `line` uses `stroke-dasharray/-dashoffset` fade-in/out anims; `red` circle uses `animateMotion` with `mpath href='#line'` and transition-linked begin/end.
- **Dependencies / integration:** Output target from `gpa-attachment3.test`; generated from `gpa-attachment3.svg` via GPA expansion.
- **Risks / study notes:** Attachment timing is coupled to animation IDs (`...line.begin/end`), so ID/clock drift would break sync.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3-3.svg`
- **Purpose:** Later in same fade-in (`3500ms`), showing interpolated line dash values and attached circle position.
- **Important symbols/config:** `stroke-dasharray='0.5 1'`, `stroke-dashoffset='-0.5'`, circle transform moved to `translate(70,70)`.
- **Dependencies / integration:** Same scenario as above; verifies interpolation continuity.
- **Risks / study notes:** Confirms attachment follows animated path-progress, not static geometry.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3-4.svg`
- **Purpose:** Start of fade-out after state switch to `63` (`5000ms`).
- **Important symbols/config:** `visibility='hidden'` from out-of-state set, fade-out anims `status='running'`, attachment fade-out motion running.
- **Dependencies / integration:** Driven by `state: 63` step in `.test`.
- **Risks / study notes:** Tests overlap of out-of-state visibility and in-flight transition values.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3-5.svg`
- **Purpose:** Mid fade-out (`5500ms`) for same state-63 phase.
- **Important symbols/config:** Dash properties at half-progress; circle moved to midpoint (`translate(70,70)`), still hidden by state set.
- **Dependencies / integration:** Continuation snapshot of fade-out.
- **Risks / study notes:** Ensures computed style can still advance while visibility is hidden.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3-6.svg`
- **Purpose:** End fade-out (`6000ms`) with fully removed line/attachment visuals.
- **Important symbols/config:** `stroke-dasharray='0 2'`, `stroke-dashoffset='-1'`, all transition anims `done`.
- **Dependencies / integration:** Final expected frame for `gpa-attachment3.test`.
- **Risks / study notes:** Validates terminal values and status cleanup.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3.svg`
- **Purpose:** Source test input for attachment transitions.
- **Important symbols/config:** `line` has `gpa:transition-type='animate'`, `duration=1000ms`, `origin='1'`; `red` has `gpa:attach-to='line'`, `attach-pos='.5'`.
- **Dependencies / integration:** Expanded into `gpa-attachment3-*.svg` by serializer.
- **Risks / study notes:** Attachment semantics depend on generated `animateMotion` linking to path transition IDs.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-attachment3.test`
- **Purpose:** Timeline/state script for the attachment3 scenario.
- **Important symbols/config:** Input file, time checkpoints (2000/2500/3000/3500/5000/5500/6000), state flip to `63`.
- **Dependencies / integration:** Consumed by `test-svg-animation.c` parser/replayer/serializer.
- **Risks / study notes:** Coverage focuses on transition boundaries and midpoints.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-states-0.svg`
- **Purpose:** Snapshot before entering matching states (`state=63`).
- **Important symbols/config:** Three circles with `gpa:states` (`0`, `1`, `0 1`) all hidden via generated out-of-state `<set>`.
- **Dependencies / integration:** Output for `gpa-states.test`.
- **Risks / study notes:** Verifies default-hidden behavior when state not matched.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-states-1.svg`
- **Purpose:** Snapshot after switching to `state=0`.
- **Important symbols/config:** `red` and `blue` visible; `yellow` remains hidden with running out-of-state set.
- **Dependencies / integration:** Confirms state-membership evaluation.
- **Risks / study notes:** Checks multi-state membership (`0 1`) precedence.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-states-2.svg`
- **Purpose:** Snapshot at `state=1`.
- **Important symbols/config:** `yellow` and `blue` visible, `red` hidden/running out-of-state.
- **Dependencies / integration:** Follows `state: 1` in test script.
- **Risks / study notes:** Ensures updates correctly replace prior-state visibility.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-states-3.svg`
- **Purpose:** Snapshot at `state=2` where no element matches.
- **Important symbols/config:** All circles hidden; all out-of-state sets running.
- **Dependencies / integration:** Final output of `gpa-states.test`.
- **Risks / study notes:** Good negative case for state mask handling.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-states.svg`
- **Purpose:** Minimal source defining state-scoped visibility via `gpa:states`.
- **Important symbols/config:** Three circles mapped to states `0`, `1`, and `0 1`.
- **Dependencies / integration:** Expanded to generated out-of-state `<set>` elements.
- **Risks / study notes:** No transitions; pure state gating baseline.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-states.test`
- **Purpose:** Scripted state-change test for GPA state machinery.
- **Important symbols/config:** Time at 500/1500/2500/3500 with state changes at 1000/2000/3000.
- **Dependencies / integration:** Drives generated outputs `gpa-states-[0..3].svg`.
- **Risks / study notes:** Exercises immediate state toggles (`delay=0ms`).

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions-0.svg`
- **Purpose:** Initial hidden state for fade transition case (`state=63`).
- **Important symbols/config:** Generated fade-in/out `<animate opacity>` with `dur=2000ms`, both inactive.
- **Dependencies / integration:** Output from `gpa-transitions.svg`.
- **Risks / study notes:** Baseline for transition activation correctness.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions-1.svg`
- **Purpose:** Transition start frame after `state=0` at 2000ms.
- **Important symbols/config:** `opacity='0'`; fade-in status running (`2000-4000ms`).
- **Dependencies / integration:** Scripted by `.test` state/time.
- **Risks / study notes:** Ensures begin event aligns exactly with state-change time.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions-2.svg`
- **Purpose:** Mid fade-in frame (`opacity=0.5` at 3000ms).
- **Important symbols/config:** Fade-in still running.
- **Dependencies / integration:** Interpolation checkpoint.
- **Risks / study notes:** Detects easing/interpolation regressions.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions-3.svg`
- **Purpose:** Fade-in completed frame (`opacity=1` at 4000ms).
- **Important symbols/config:** Fade-in `done`, fade-out inactive.
- **Dependencies / integration:** Verifies fill/freeze finalization.
- **Risks / study notes:** Confirms post-animation stable style.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions-4.svg`
- **Purpose:** Mid fade-out after switch back to `state=63`.
- **Important symbols/config:** Hidden by state, `opacity=0.5`, fade-out running `4000-6000ms`.
- **Dependencies / integration:** State flip event in `.test`.
- **Risks / study notes:** Checks reverse transition path and hidden-state interaction.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions-5.svg`
- **Purpose:** Fade-out finished (`opacity=0`, hidden).
- **Important symbols/config:** Both transition anims `done`.
- **Dependencies / integration:** Final expected output.
- **Risks / study notes:** Terminal consistency for repeated fade cycles.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions.svg`
- **Purpose:** Source for GPA `transition-type='fade'` behavior.
- **Important symbols/config:** One circle, `transition-duration='2000ms'`, `gpa:states='0'`.
- **Dependencies / integration:** Expands into opacity-based SMIL anims.
- **Risks / study notes:** Simple fixture isolating fade logic.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions.test`
- **Purpose:** Timeline/state script for fade transition outputs.
- **Important symbols/config:** State enter at 2000, leave at 5000, snapshots at key points.
- **Dependencies / integration:** Used by serializer/replayer.
- **Risks / study notes:** Good boundary coverage at start/mid/end both directions.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions2-0.svg`
- **Purpose:** Initial hidden frame for `transition-type='animate'` stroke reveal.
- **Important symbols/config:** Uses `stroke-dasharray` fade anims and fixed `pathLength=1`.
- **Dependencies / integration:** Output for `gpa-transitions2`.
- **Risks / study notes:** Depends on dash semantics rather than opacity.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions2-1.svg`
- **Purpose:** Fade-in start after entering state 0.
- **Important symbols/config:** `stroke-dasharray='0 2'`, fade-in running.
- **Dependencies / integration:** Checkpoint at 2000ms.
- **Risks / study notes:** Detects missing pathLength normalization bugs.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions2-2.svg`
- **Purpose:** Mid animate transition (`stroke-dasharray='0.5 1'`).
- **Important symbols/config:** Interpolated dash pair.
- **Dependencies / integration:** Midpoint snapshot.
- **Risks / study notes:** Validates non-opacity transition interpolation.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions2-3.svg`
- **Purpose:** End of fade-in (`stroke-dasharray='1 0'`).
- **Important symbols/config:** Fade-in done.
- **Dependencies / integration:** Freeze-end correctness.
- **Risks / study notes:** Ensures visually “fully drawn” line state.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions2-4.svg`
- **Purpose:** Mid fade-out after state leaves.
- **Important symbols/config:** Hidden + `stroke-dasharray='0.5 1'`, fade-out running.
- **Dependencies / integration:** Reverse transition snapshot.
- **Risks / study notes:** Hidden/animated style coexistence check.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions2-5.svg`
- **Purpose:** End fade-out (`stroke-dasharray='0 2'`).
- **Important symbols/config:** Both anims done.
- **Dependencies / integration:** Final expected output.
- **Risks / study notes:** Confirms proper reverse terminal value.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions2.svg`
- **Purpose:** Source fixture for `gpa:transition-type='animate'`.
- **Important symbols/config:** Stroked circle, duration 2000ms, state-gated.
- **Dependencies / integration:** Expanded into dasharray animations.
- **Risks / study notes:** Exercises alternate transition mode distinct from fade/morph.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions2.test`
- **Purpose:** Script for animate-transition checkpoints.
- **Important symbols/config:** Same timing pattern as `gpa-transitions.test`.
- **Dependencies / integration:** Produces `gpa-transitions2-[0..5].svg`.
- **Risks / study notes:** Parallel structure helps diff transition-type behavior.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions3-0.svg`
- **Purpose:** Initial hidden frame for `transition-type='morph'`.
- **Important symbols/config:** Complex generated filter `gpa:morph-filter:red` with animated blur/stdDeviation and alpha transfer (`slope/intercept`).
- **Dependencies / integration:** Source from `gpa-transitions3.svg`.
- **Risks / study notes:** Filter pipeline is fragile; many animated parameters tied to state events.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions3-1.svg`
- **Purpose:** Morph fade-in starts at 2000ms.
- **Important symbols/config:** Filter anims running with start/end times; circle visible with filter applied.
- **Dependencies / integration:** Enter-state snapshot.
- **Risks / study notes:** Multiple concurrent anim tracks must stay synchronized.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions3-2.svg`
- **Purpose:** Mid morph transition (`3000ms`).
- **Important symbols/config:** Interpolated filter params (e.g., `stdDeviation='2'`, adjusted alpha transfer).
- **Dependencies / integration:** Midpoint verification.
- **Risks / study notes:** Numeric interpolation drift likely spot here.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions3-3.svg`
- **Purpose:** Morph fade-in complete (`4000ms`).
- **Important symbols/config:** Filter anims `done` for fade-in, fade-out inactive.
- **Dependencies / integration:** End-enter-state frame.
- **Risks / study notes:** Ensures filter settles to crisp final style.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions3-4.svg`
- **Purpose:** Mid morph fade-out after state leaves.
- **Important symbols/config:** Hidden + running fade-out filter anims.
- **Dependencies / integration:** Reverse transition test.
- **Risks / study notes:** Hidden nodes still carry active filter timeline.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions3-5.svg`
- **Purpose:** Morph fade-out complete at 6000ms.
- **Important symbols/config:** Filter values back to initial blurred/high-slope state; all anims done.
- **Dependencies / integration:** Final output of morph test.
- **Risks / study notes:** Important for regressions in filter result caching.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions3.svg`
- **Purpose:** Source fixture for GPA morph transition.
- **Important symbols/config:** Circle with `transition-type='morph'`, duration 2000ms, state 0.
- **Dependencies / integration:** Expands into generated filter + set/animate nodes.
- **Risks / study notes:** Highest complexity among GPA transition modes.

### `sources/desktop/gtk/testsuite/svg/animation/gpa-transitions3.test`
- **Purpose:** Timeline/state script for morph transition.
- **Important symbols/config:** Same checkpoints as other transition tests.
- **Dependencies / integration:** Drives `gpa-transitions3-[0..5].svg`.
- **Risks / study notes:** Comparable timing makes cross-mode comparisons straightforward.

### `sources/desktop/gtk/testsuite/svg/animation/gradient-animation-0.svg`
- **Purpose:** Initial frame for animated gradient stop-color.
- **Important symbols/config:** Middle stop has animate `values yellow;blue;yellow`, `dur=1000ms`, `repeatCount=indefinite`.
- **Dependencies / integration:** Output from `gradient-animation.svg`.
- **Risks / study notes:** Ensures animation inside `<defs>/<linearGradient>` is serialized.

### `sources/desktop/gtk/testsuite/svg/animation/gradient-animation-1.svg`
- **Purpose:** Mid-cycle frame at 500ms.
- **Important symbols/config:** Mid stop becomes blue.
- **Dependencies / integration:** Expected periodic interpolation sample.
- **Risks / study notes:** Catches gradient-stop animation evaluation bugs.

### `sources/desktop/gtk/testsuite/svg/animation/gradient-animation-2.svg`
- **Purpose:** Full-cycle frame at 1000ms.
- **Important symbols/config:** Mid stop returns yellow.
- **Dependencies / integration:** Confirms loop boundary behavior.
- **Risks / study notes:** Repeat timing must align exactly with duration.

### `sources/desktop/gtk/testsuite/svg/animation/gradient-animation.svg`
- **Purpose:** Input SVG for stop-color animation test.
- **Important symbols/config:** Animated stop color on offset `0.5`.
- **Dependencies / integration:** Used by `gradient-animation.test`.
- **Risks / study notes:** Uses shorthand color names in source; outputs normalize to `rgb(...)`.

### `sources/desktop/gtk/testsuite/svg/animation/gradient-animation.test`
- **Purpose:** Time script for gradient color animation snapshots.
- **Important symbols/config:** Samples at 0/500/1000ms.
- **Dependencies / integration:** Parsed by test harness.
- **Risks / study notes:** Minimal test with clear periodic expectation.

### `sources/desktop/gtk/testsuite/svg/animation/hover-0.svg`
- **Purpose:** Baseline before pointer interaction.
- **Important symbols/config:** CSS `circle:hover { fill:red; }`; `<use href='#circ'>` clone present.
- **Dependencies / integration:** Start frame for pointer-event test.
- **Risks / study notes:** Width/height 0px in output indicates snapshot-focused serialization, not visual layout testing.

### `sources/desktop/gtk/testsuite/svg/animation/hover-1.svg`
- **Purpose:** After pointer enter; hovered circle turns red.
- **Important symbols/config:** `gpa:css-state='hover'` on `circle` plus `fill='rgb(255,0,0)'`.
- **Dependencies / integration:** Triggered by `pointer: enter`.
- **Risks / study notes:** Verifies hover resolution on referenced geometry.

### `sources/desktop/gtk/testsuite/svg/animation/hover-2.svg`
- **Purpose:** Pointer moved away from hover target; hover cleared.
- **Important symbols/config:** `fill` and `gpa:css-state` removed from circle.
- **Dependencies / integration:** `pointer: move` case.
- **Risks / study notes:** Ensures move handling updates pseudo-class state.

### `sources/desktop/gtk/testsuite/svg/animation/hover-3.svg`
- **Purpose:** Hover applied to `<use>` clone instead of source circle.
- **Important symbols/config:** `gpa:css-state='hover'` appears on `<use>`, not `<circle>`.
- **Dependencies / integration:** Pointer moved over clone location.
- **Risks / study notes:** Important for hit-testing with `<use>` indirection.

### `sources/desktop/gtk/testsuite/svg/animation/hover-4.svg`
- **Purpose:** After pointer leave; no hover state.
- **Important symbols/config:** No `gpa:css-state` marker.
- **Dependencies / integration:** Terminal frame for hover sequence.
- **Risks / study notes:** Confirms leave event cleanup.

### `sources/desktop/gtk/testsuite/svg/animation/hover.svg`
- **Purpose:** Source fixture for CSS hover + `<use>` hit testing.
- **Important symbols/config:** One circle and one `<use>` offset.
- **Dependencies / integration:** Driven by `hover.test` pointer commands.
- **Risks / study notes:** Good case for style/state propagation with reused elements.

### `sources/desktop/gtk/testsuite/svg/animation/hover.test`
- **Purpose:** Pointer event script (enter/move/leave) for hover behavior.
- **Important symbols/config:** Coordinates chosen to hit original circle then clone.
- **Dependencies / integration:** Exercised via `STEP_POINTER` in C harness.
- **Risks / study notes:** Interaction logic depends on correct event coordinate mapping.

### `sources/desktop/gtk/testsuite/svg/animation/masks-0.svg`
- **Purpose:** Start frame for animating `mask` URL reference.
- **Important symbols/config:** `rect` has animate on `attributeName='mask'` from `url(#mask1)` to `url(#mask2)`.
- **Dependencies / integration:** Generated from `masks.svg`.
- **Risks / study notes:** URL-valued attribute animation can be parser-sensitive.

### `sources/desktop/gtk/testsuite/svg/animation/masks-1.svg`
- **Purpose:** End frame at 1000ms where mask switched to `mask2`.
- **Important symbols/config:** `mask='url(#mask2)'`, animation `status='done'`.
- **Dependencies / integration:** Terminal check.
- **Risks / study notes:** Verifies reference switching and freeze behavior.

### `sources/desktop/gtk/testsuite/svg/animation/masks.svg`
- **Purpose:** Source test for animated mask reference.
- **Important symbols/config:** Two masks with different circle positions/opacities; rect animates mask via `values`.
- **Dependencies / integration:** Input for `masks.test`.
- **Risks / study notes:** Combines defs reference resolution + SMIL interpolation of URL token list.

### `sources/desktop/gtk/testsuite/svg/animation/masks.test`
- **Purpose:** Timing script for mask animation outputs.
- **Important symbols/config:** Samples at 0 and 1000ms.
- **Dependencies / integration:** Serializer comparison.
- **Risks / study notes:** Binary start/end snapshot; no midpoint coverage.

### `sources/desktop/gtk/testsuite/svg/animation/media-skip-backward-0.svg`
- **Purpose:** Initial icon-state snapshot (`state=1`) with one path hidden and one visible.
- **Important symbols/config:** `path4` hidden by out-of-state set; symbolic paint refs (`url("#gpa:foreground")`).
- **Dependencies / integration:** GPA state-based icon variant test.
- **Risks / study notes:** Mixes static icon data with GPA symbolics/state machinery.

### `sources/desktop/gtk/testsuite/svg/animation/media-skip-backward-1.svg`
- **Purpose:** After switching to state 0, `path4` visible and `path1` hidden.
- **Important symbols/config:** `path4` now fill red; `path1` out-of-state set block commented out.
- **Dependencies / integration:** Expected state flip output.
- **Risks / study notes:** Commented-out set in expected output suggests known serializer behavior edge.

### `sources/desktop/gtk/testsuite/svg/animation/media-skip-backward-2.svg`
- **Purpose:** Later snapshot with both paths hidden due state/output evolution.
- **Important symbols/config:** Both out-of-state sets active/running.
- **Dependencies / integration:** Final frame in this sub-sequence.
- **Risks / study notes:** Useful for validating long-lived state timers.

### `sources/desktop/gtk/testsuite/svg/animation/media-skip-backward.svg`
- **Purpose:** Source symbolic icon with two mutually state-gated paths.
- **Important symbols/config:** `gpa:states='0'` and `'1'`, `gpa:stroke/gpa:fill='foreground'`.
- **Dependencies / integration:** Tied to state-based icon rendering tests.
- **Risks / study notes:** Icon metadata (`gpa:keywords`) present; state logic is core check.

### `sources/desktop/gtk/testsuite/svg/animation/meson.build`
- **Purpose:** Build and register SVG animation tests.
- **Important symbols/config:** Builds `test-svg-animation`; `test_data` enumerates `.test` files; sets TAP protocol and env dirs.
- **Dependencies / integration:** Links against `testutils_lib` and `libgtk_static_dep`.
- **Risks / study notes:** New test files must be added to `test_data` to run in CI.

### `sources/desktop/gtk/testsuite/svg/animation/negative-delay-1.svg`
- **Purpose:** Initial frame for negative transition delay scenario.
- **Important symbols/config:** `gpa:transition-delay='-250ms'` compiled into begin offsets and dedicated negative-duration delay `<set>` nodes.
- **Dependencies / integration:** Generated from `negative-delay.svg`.
- **Risks / study notes:** Negative `dur/repeatDur` on helper sets is non-standard and engine-specific.

### `sources/desktop/gtk/testsuite/svg/animation/negative-delay-2.svg`
- **Purpose:** 250ms snapshot after switching to state 1.
- **Important symbols/config:** Both lines at halfway dash state (`0.5 1`), with delay sets marked done and reversed times.
- **Dependencies / integration:** Tests “already in-progress at start” semantics.
- **Risks / study notes:** Start/end timestamps can invert (`current-end-time` < start), good edge-case coverage.

### `sources/desktop/gtk/testsuite/svg/animation/negative-delay-3.svg`
- **Purpose:** 500ms snapshot in same phase.
- **Important symbols/config:** line2 fully visible (`1 0`), line1 hidden (`0 2`).
- **Dependencies / integration:** Confirms delayed state transition completion.
- **Risks / study notes:** Ensures negative delay does not skip finalization.

### `sources/desktop/gtk/testsuite/svg/animation/negative-delay-4.svg`
- **Purpose:** 1250ms snapshot after switching back to state 0.
- **Important symbols/config:** Roles of line1/line2 reversed; out-of-state timers running accordingly.
- **Dependencies / integration:** Reverse-path validation.
- **Risks / study notes:** Good regression target for asymmetric enter/leave handling.

### `sources/desktop/gtk/testsuite/svg/animation/negative-delay-5.svg`
- **Purpose:** 1500ms later snapshot, transition stabilized further.
- **Important symbols/config:** line1 visible, line2 hidden; helper delay sets done.
- **Dependencies / integration:** Final expected frame in test.
- **Risks / study notes:** Confirms consistency after multiple negative-delay transitions.

### `sources/desktop/gtk/testsuite/svg/animation/negative-delay.svg`
- **Purpose:** Source fixture for state transitions with negative delay.
- **Important symbols/config:** Two crossed paths in states 0/1; `transition-type='animate'`, `duration=500ms`, `delay=-250ms`.
- **Dependencies / integration:** Expanded heavily by GPA serializer.
- **Risks / study notes:** Core edge-case input for temporal model.

### `sources/desktop/gtk/testsuite/svg/animation/negative-delay.test`
- **Purpose:** Scripted timing/state sequence for negative-delay behavior.
- **Important symbols/config:** Includes state switch at 250ms and 1000ms plus outputs at 0/250/500/1250/1500.
- **Dependencies / integration:** Parsed by harness; note one line typo `time 1000` (no colon).
- **Risks / study notes:** Parser currently ignores unknown lines; typo may silently reduce intended coverage if not tolerated.

### `sources/desktop/gtk/testsuite/svg/animation/paths-0.svg`
- **Purpose:** Start frame of path `d` morph from small box to large box.
- **Important symbols/config:** `<animate attributeName='d' dur='10000ms' from=... to=...>`.
- **Dependencies / integration:** Output of `paths.svg`.
- **Risks / study notes:** Tests path-command interpolation and normalization.

### `sources/desktop/gtk/testsuite/svg/animation/paths-1.svg`
- **Purpose:** Midpoint frame at 5000ms.
- **Important symbols/config:** `d` expanded to interpolated coordinates (`105`, `55`).
- **Dependencies / integration:** Midpoint expected serialization.
- **Risks / study notes:** Checks numeric interpolation precision.

### `sources/desktop/gtk/testsuite/svg/animation/paths-2.svg`
- **Purpose:** End frame at 10000ms.
- **Important symbols/config:** Final `d` matches target rectangle.
- **Dependencies / integration:** Terminal output check.
- **Risks / study notes:** Ensures freeze final path.

### `sources/desktop/gtk/testsuite/svg/animation/paths.svg`
- **Purpose:** Source path-morph test with simple line commands.
- **Important symbols/config:** Uses shorthand path commands in source (`h/v`).
- **Dependencies / integration:** Serializer expands to absolute command output.
- **Risks / study notes:** Validates parser/serializer command canonicalization.

### `sources/desktop/gtk/testsuite/svg/animation/paths.test`
- **Purpose:** Timing script for path morph checkpoints.
- **Important symbols/config:** 0/5000/10000ms outputs.
- **Dependencies / integration:** Used by standard render/compare flow.
- **Risks / study notes:** Simple three-point sampling.

### `sources/desktop/gtk/testsuite/svg/animation/paths2-0.svg`
- **Purpose:** Start frame for complex path morph (`C` + `A` commands).
- **Important symbols/config:** Animates `d` between two compatible complex path strings.
- **Dependencies / integration:** Output of `paths2.svg`.
- **Risks / study notes:** Arc interpolation is common failure point.

### `sources/desktop/gtk/testsuite/svg/animation/paths2-1.svg`
- **Purpose:** Midpoint complex-path frame.
- **Important symbols/config:** Interpolated cubic control points and arc params (`A 25 25 72.5 ...`).
- **Dependencies / integration:** Mid-sample check.
- **Risks / study notes:** Angle/radius interpolation precision tested here.

### `sources/desktop/gtk/testsuite/svg/animation/paths2-2.svg`
- **Purpose:** End frame of complex-path morph.
- **Important symbols/config:** Final `d` equals target shape.
- **Dependencies / integration:** Terminal expected output.
- **Risks / study notes:** Confirms compatibility handling for mixed segment types.

### `sources/desktop/gtk/testsuite/svg/animation/paths2.svg`
- **Purpose:** Source for complex `d` morph with `C` and `A`.
- **Important symbols/config:** Input path shown with shorthand `h` in element and explicit `from/to` in animate.
- **Dependencies / integration:** Drives `paths2-*.svg`.
- **Risks / study notes:** Tests parser handling of mixed shorthand/explicit forms.

### `sources/desktop/gtk/testsuite/svg/animation/paths2.test`
- **Purpose:** Timeline script for complex path morph.
- **Important symbols/config:** 0/5000/10000ms.
- **Dependencies / integration:** Standard harness input.
- **Risks / study notes:** Mirrors `paths.test` for comparability.

### `sources/desktop/gtk/testsuite/svg/animation/priority-0.svg`
- **Purpose:** Baseline for overlapping `<set>` animation priority.
- **Important symbols/config:** `one` (500ms..5500ms, freeze to 0.5), `two` (1500ms..3500ms to 1, no freeze).
- **Dependencies / integration:** Output of `priority.svg`.
- **Risks / study notes:** Tests compositing priority among concurrent animations.

### `sources/desktop/gtk/testsuite/svg/animation/priority-1.svg`
- **Purpose:** At 1000ms only `one` active.
- **Important symbols/config:** Circle opacity `0.5`.
- **Dependencies / integration:** Snapshot point 1.
- **Risks / study notes:** Baseline for later override by `two`.

### `sources/desktop/gtk/testsuite/svg/animation/priority-2.svg`
- **Purpose:** At 2000ms both animations active.
- **Important symbols/config:** Effective opacity `1` from `two`.
- **Dependencies / integration:** Demonstrates higher-priority later animation.
- **Risks / study notes:** Priority resolution rule validated.

### `sources/desktop/gtk/testsuite/svg/animation/priority-3.svg`
- **Purpose:** At 3000ms, both still active.
- **Important symbols/config:** Opacity remains `1`.
- **Dependencies / integration:** Stability check during overlap.
- **Risks / study notes:** Detects time-dependent flicker issues.

### `sources/desktop/gtk/testsuite/svg/animation/priority-4.svg`
- **Purpose:** At 4000ms `two` ended, `one` still running.
- **Important symbols/config:** Opacity falls back to `0.5`.
- **Dependencies / integration:** Post-overlap check.
- **Risks / study notes:** Confirms fill/remove semantics of `two`.

### `sources/desktop/gtk/testsuite/svg/animation/priority-5.svg`
- **Purpose:** At 5000ms still under `one`.
- **Important symbols/config:** Opacity `0.5`.
- **Dependencies / integration:** Near end of long animation.
- **Risks / study notes:** Checks long-running freeze behavior.

### `sources/desktop/gtk/testsuite/svg/animation/priority-6.svg`
- **Purpose:** At 6000ms both sets done; frozen result remains.
- **Important symbols/config:** Final opacity `0.5`, `one` done.
- **Dependencies / integration:** Terminal expectation.
- **Risks / study notes:** Verifies end-state persistence.

### `sources/desktop/gtk/testsuite/svg/animation/priority.svg`
- **Purpose:** Source for animation priority interaction.
- **Important symbols/config:** Two `<set>` nodes with overlapping times and different `fill`.
- **Dependencies / integration:** Generates `priority-[0..6].svg`.
- **Risks / study notes:** Sensitive to SMIL priority algorithm implementation.

### `sources/desktop/gtk/testsuite/svg/animation/priority.test`
- **Purpose:** Time sampling script for priority behavior.
- **Important symbols/config:** Dense checkpoints from 0 to 6000ms.
- **Dependencies / integration:** Used by harness comparisons.
- **Risks / study notes:** Good temporal coverage across overlap and teardown.

### `sources/desktop/gtk/testsuite/svg/animation/priority2-0.svg`
- **Purpose:** Start frame for CSS `!important` vs animation precedence.
- **Important symbols/config:** Top rect class `imp` stays blue despite fill animation; bottom rect animates (red at t=0).
- **Dependencies / integration:** Output from `priority2.svg`.
- **Risks / study notes:** Style cascade priority test, not animation timing only.

### `sources/desktop/gtk/testsuite/svg/animation/priority2-1.svg`
- **Purpose:** Mid frame at 1000ms.
- **Important symbols/config:** Top rect still blue (`!important`), bottom rect green.
- **Dependencies / integration:** Confirms only non-important element animates.
- **Risks / study notes:** Validates CSS override of animated presentation attrs.

### `sources/desktop/gtk/testsuite/svg/animation/priority2-2.svg`
- **Purpose:** Cycle end at 2000ms.
- **Important symbols/config:** Top blue unchanged; bottom returns red.
- **Dependencies / integration:** Loop-boundary snapshot.
- **Risks / study notes:** Ensures important rule remains dominant through repeats.

### `sources/desktop/gtk/testsuite/svg/animation/priority2.svg`
- **Purpose:** Source fixture for `!important` cascade precedence.
- **Important symbols/config:** Two rects with identical animate fill; only top has class with `fill: blue !important`.
- **Dependencies / integration:** Drives `priority2.test`.
- **Risks / study notes:** Separates CSS engine correctness from SMIL engine correctness.

### `sources/desktop/gtk/testsuite/svg/animation/priority2.test`
- **Purpose:** Snapshot schedule for priority2 case.
- **Important symbols/config:** 0/1000/2000ms outputs.
- **Dependencies / integration:** Standard harness input.
- **Risks / study notes:** Compact but effective precedence check.

### `sources/desktop/gtk/testsuite/svg/animation/states-0.svg`
- **Purpose:** Start of plain SMIL state progression test.
- **Important symbols/config:** `fade-in` running 0..1000ms; `fade-out` scheduled at 10000ms.
- **Dependencies / integration:** Output from `states.svg`.
- **Risks / study notes:** Baseline for non-GPA SMIL timing.

### `sources/desktop/gtk/testsuite/svg/animation/states-1.svg`
- **Purpose:** Mid fade-in at 500ms.
- **Important symbols/config:** Opacity `0.5`.
- **Dependencies / integration:** Midpoint sample.
- **Risks / study notes:** Verifies linear interpolation.

### `sources/desktop/gtk/testsuite/svg/animation/states-2.svg`
- **Purpose:** Fade-in complete at 1000ms.
- **Important symbols/config:** Opacity `1`, fade-in done.
- **Dependencies / integration:** Early terminal check.
- **Risks / study notes:** Checks freeze persists until late fade-out.

### `sources/desktop/gtk/testsuite/svg/animation/states-3.svg`
- **Purpose:** Long idle frame before fade-out.
- **Important symbols/config:** Opacity still `1`; fade-out inactive.
- **Dependencies / integration:** Snapshot at 5000ms.
- **Risks / study notes:** Ensures no unintended drift during inactivity.

### `sources/desktop/gtk/testsuite/svg/animation/states-4.svg`
- **Purpose:** Fade-out start at 10000ms.
- **Important symbols/config:** Fade-out running (10000..11000ms).
- **Dependencies / integration:** Transition boundary check.
- **Risks / study notes:** Begin-time accuracy test.

### `sources/desktop/gtk/testsuite/svg/animation/states-5.svg`
- **Purpose:** Mid fade-out at 10500ms.
- **Important symbols/config:** Opacity `0.5`.
- **Dependencies / integration:** Midpoint validation.
- **Risks / study notes:** Symmetry against fade-in interpolation.

### `sources/desktop/gtk/testsuite/svg/animation/states-6.svg`
- **Purpose:** Fade-out complete at 11000ms.
- **Important symbols/config:** Opacity `0`, both anims done.
- **Dependencies / integration:** Final output.
- **Risks / study notes:** Confirms terminal zero-opacity persistence.

### `sources/desktop/gtk/testsuite/svg/animation/states.svg`
- **Purpose:** Source SMIL timing fixture with two sequential opacity animations.
- **Important symbols/config:** `begin +0`, `begin +10s`, both `fill=freeze`.
- **Dependencies / integration:** Used by `states.test`.
- **Risks / study notes:** Manual baseline to compare against GPA-generated patterns.

### `sources/desktop/gtk/testsuite/svg/animation/states.test`
- **Purpose:** Time checkpoints for `states.svg`.
- **Important symbols/config:** 0/500/1000/5000/10000/10500/11000.
- **Dependencies / integration:** Render/compare script.
- **Risks / study notes:** Covers both active animations and long idle gap.

### `sources/desktop/gtk/testsuite/svg/animation/states2.svg`
- **Purpose:** Variant using `gpa:states(0).begin/end` as animation triggers.
- **Important symbols/config:** Fade-in begins on state begin; fade-out on state end.
- **Dependencies / integration:** Not paired with provided `.test` here; likely manual/aux fixture.
- **Risks / study notes:** Validates custom GPA event syntax inside standard SMIL begin fields.

### `sources/desktop/gtk/testsuite/svg/animation/symbolics-0.svg`
- **Purpose:** Snapshot with first symbolic color set.
- **Important symbols/config:** `gpa:fill='foreground'` resolved to black-like default; `warning` resolved to yellow.
- **Dependencies / integration:** Output from `symbolics.test` after first `colors:` step.
- **Risks / study notes:** Confirms symbolic token resolution at serialization time.

### `sources/desktop/gtk/testsuite/svg/animation/symbolics-1.svg`
- **Purpose:** Snapshot after symbolic color palette change.
- **Important symbols/config:** Foreground now white, warning now brown, fixed blue unchanged.
- **Dependencies / integration:** Second `colors:` step in test.
- **Risks / study notes:** Distinguishes symbolic-mapped vs literal fills.

### `sources/desktop/gtk/testsuite/svg/animation/symbolics.svg`
- **Purpose:** Source fixture for symbolic color substitution.
- **Important symbols/config:** `gpa:fill='foreground'`, `gpa:fill='warning'`, all `gpa:states='all'`.
- **Dependencies / integration:** Consumed with `colors:` directives in `.test`.
- **Risks / study notes:** Requires harness support for color injection.

### `sources/desktop/gtk/testsuite/svg/animation/symbolics.test`
- **Purpose:** Script changing symbolic palette and snapshotting results.
- **Important symbols/config:** Two `colors:` sets then outputs at 1000/2000ms.
- **Dependencies / integration:** Parser stores up to 5 colors; serializer applies in `gtk_svg_serialize_full`.
- **Risks / study notes:** In replay path colors are marked `FIXME`; render path supports them.

### `sources/desktop/gtk/testsuite/svg/animation/test-svg-animation.c`
- **Purpose:** Core test harness for parsing `.test` scripts, applying events/time/state, serializing SVG, and comparing outputs.
- **Important symbols/config:**  
  - `parse_test_file()` supports `input/time/state/colors/output/focus/key/button/pointer`.  
  - `render_svg_file()` for deterministic snapshot compare/generate.  
  - `play_svg_test()` interactive replay via GTK window/events.  
  - CLI modes: `--generate/--regenerate`, `--replay`, normal `g_test_run`.
- **Dependencies / integration:** GTK private SVG APIs (`gtksvgprivate.h`, serialization helpers), GDK event constructors, testutils `diff_bytes_with_file`.
- **Risks / study notes:**  
  - `STEP_COLORS` replay path is `FIXME` (not applied in interactive replay).  
  - Parser silently skips unknown lines; malformed test lines can reduce coverage unnoticed.  
  - Uses private GTK APIs; brittle against internal refactors.

### `sources/desktop/gtk/testsuite/svg/animation/transform-animation-0.svg`
- **Purpose:** Start frame for animate-on-transform additive sum test.
- **Important symbols/config:** Rect base `rotate(45...)` plus animated `rotate(0..360)` repeated 3 times with `additive='sum'`.
- **Dependencies / integration:** Output from `transform-animation.svg`.
- **Risks / study notes:** Comment in source notes SVG spec concern; implementation-specific behavior is being validated.

### `sources/desktop/gtk/testsuite/svg/animation/transform-animation-1.svg`
- **Purpose:** Frame at 1000ms (end of first repeat).
- **Important symbols/config:** Effective second rotation returns to `0` due full 360 cycle.
- **Dependencies / integration:** Repeat boundary sample.
- **Risks / study notes:** Checks modulo handling across repeats.

### `sources/desktop/gtk/testsuite/svg/animation/transform-animation-2.svg`
- **Purpose:** Frame at 1500ms.
- **Important symbols/config:** Animated additive rotation at `180`.
- **Dependencies / integration:** Mid-second-cycle sample.
- **Risks / study notes:** Validates additive transform interpolation.

### `sources/desktop/gtk/testsuite/svg/animation/transform-animation-3.svg`
- **Purpose:** Frame at 1750ms.
- **Important symbols/config:** Animated additive rotation at `270`.
- **Dependencies / integration:** Another mid-cycle sample.
- **Risks / study notes:** Helps catch transform matrix rounding/order issues.

### `sources/desktop/gtk/testsuite/svg/animation/transform-animation.svg`
- **Purpose:** Source fixture animating `transform` directly on rect.
- **Important symbols/config:** `repeatCount='3'`, additive transform animation.
- **Dependencies / integration:** Drives `transform-animation.test`.
- **Risks / study notes:** Intentionally probes behavior some SVG profiles disallow.

### `sources/desktop/gtk/testsuite/svg/animation/transform-animation.test`
- **Purpose:** Time samples for transform animation behavior.
- **Important symbols/config:** 0/1000/1500/1750ms.
- **Dependencies / integration:** Standard harness script.
- **Risks / study notes:** Focused on repeat-cycle and interpolation points.

### `sources/desktop/gtk/testsuite/svg/animation/use-0.svg`
- **Purpose:** Start frame for animating `<use href>`.
- **Important symbols/config:** `<use href='#circle1'>` with animate `href` to `#circle2`.
- **Dependencies / integration:** Output from `use.svg`.
- **Risks / study notes:** Reference-valued animation path similar to mask URL tests.

### `sources/desktop/gtk/testsuite/svg/animation/use-1.svg`
- **Purpose:** End frame at 1000ms after href switch.
- **Important symbols/config:** `<use href='#circle2'>`, animation done.
- **Dependencies / integration:** Terminal expected output.
- **Risks / study notes:** Validates target clone replacement, not geometry morph.

### `sources/desktop/gtk/testsuite/svg/animation/use.svg`
- **Purpose:** Source fixture for `<use>` href animation.
- **Important symbols/config:** Two circles in `<defs>`; `<use>` animates `href` via `values`.
- **Dependencies / integration:** Input for `use.test`.
- **Risks / study notes:** Ensures href animation works without initial explicit href attribute.

### `sources/desktop/gtk/testsuite/svg/animation/use.test`
- **Purpose:** Timing script for use/href animation outputs.
- **Important symbols/config:** Snapshots at 0 and 1000ms.
- **Dependencies / integration:** Parsed/executed by test harness.
- **Risks / study notes:** Simple start/end check; no midpoint coverage.

