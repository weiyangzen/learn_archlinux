# Research: sources/desktop/kwin/autotests/integration/effects/scripts/grabAlreadyGrabbedWindowForcedTest_owner.js

Source group: `group-010905-5658d466f370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/effects/scripts/animationTest.js`
- **Purpose:** Verifies single-property animation creation via `effect.animate(...)`, plus runtime control with `retarget` and `cancel` on minimize/unminimize.
- **Key symbols/config:** `Effect.Scale`, duration `100`, target scale `1.4`, easing `QEasingCurve.OutCubic`; expects animation handle type `number`.
- **Dependencies/integration:** Uses `effects.windowAdded`, per-window `minimizedChanged`, global helpers `retarget`, `cancel`, `sendTestResponse`.
- **Risks/study notes:** Assumes handle identity remains valid across minimize state transitions; no guard for repeated minimize toggles causing repeated retarget/cancel calls.

## `sources/desktop/kwin/autotests/integration/effects/scripts/animationTestMulti.js`
- **Purpose:** Tests multi-animation API shape and control flow for grouped animations.
- **Key symbols/config:** `animate({ window, duration, animations:[Scale, Opacity] })`; expects return type `object` and `Array.isArray(...) === true`.
- **Dependencies/integration:** Same event pattern as above; uses array handle with `retarget`/`cancel`.
- **Risks/study notes:** Type assertion focuses on container type, not element validity; retarget semantics on composite animations are implicit and worth cross-checking in engine-side tests.

## `sources/desktop/kwin/autotests/integration/effects/scripts/completeTest.js`
- **Purpose:** Validates `complete()` behavior on a `set(...)` animation when a window is minimized.
- **Key symbols/config:** `set` with `Effect.Opacity`, linear curve, `animationTime(1000)`, `keepAlive:false`; emits `ok`/`fail`.
- **Dependencies/integration:** Hooks `windowAdded` then reacts in `minimizedChanged`.
- **Risks/study notes:** Only tests completion path after minimize; does not verify visual end state or idempotency of calling `complete` multiple times.

## `sources/desktop/kwin/autotests/integration/effects/scripts/effectContext.js`
- **Purpose:** Smoke-test of script execution context and exposed globals/enums.
- **Key symbols/config:** `displayWidth()`, `displayHeight()`, `animationTime(100)`, `Effect.Saturation`, `QEasingCurve.Linear`.
- **Dependencies/integration:** Pure context probe; communicates only via `sendTestResponse`.
- **Risks/study notes:** Confirms presence/accessibility, not correctness bounds (e.g., numeric ranges or scaling rules).

## `sources/desktop/kwin/autotests/integration/effects/scripts/effectsHandler.js`
- **Purpose:** Verifies core effect signal wiring and state visibility.
- **Key symbols/config:** `effects.windowAdded`, `windowClosed`, `desktopChanged`; inspects `effects.stackingOrder`.
- **Dependencies/integration:** Uses window captions and desktop numbers as observable payload.
- **Risks/study notes:** Accesses `stackingOrder[0]` without empty-check; test assumes at least one window when signal fires.

## `sources/desktop/kwin/autotests/integration/effects/scripts/effectsHandlerPerOutputDesktops.js`
- **Purpose:** Tests `desktopChanged` signal variant carrying per-output context.
- **Key symbols/config:** Handler signature `(old, current, w, output)` and output name logging.
- **Dependencies/integration:** Depends on per-output desktop mode and `output.name` availability.
- **Risks/study notes:** Unused `w` parameter suggests API compatibility check; nullability of `output` is not guarded.

## `sources/desktop/kwin/autotests/integration/effects/scripts/fullScreenEffectTest.js`
- **Purpose:** Ensures fullscreen-flagged legacy `effect.animate` calls can be applied across stacking order during desktop switch.
- **Key symbols/config:** Loop over `effects.stackingOrder`; `Effect.Scale`, 1000ms, `QEasingCurve.Linear`, trailing `true` fullscreen flag.
- **Dependencies/integration:** Triggered by `effects.desktopChanged`.
- **Risks/study notes:** Applies animation to all windows indiscriminately; can mask per-window eligibility constraints.

## `sources/desktop/kwin/autotests/integration/effects/scripts/fullScreenEffectTestGlobal.js`
- **Purpose:** Tests global fullscreen flag in object-style `animate`.
- **Key symbols/config:** `fullScreen:true` at top level; dual animations (Scale + Opacity) with `Effect.GaussianCurve`.
- **Dependencies/integration:** Desktop-change-driven bulk animation.
- **Risks/study notes:** Uses `Effect.GaussianCurve` (not `QEasingCurve`), so enum namespace behavior is part of what is effectively being exercised.

## `sources/desktop/kwin/autotests/integration/effects/scripts/fullScreenEffectTestMulti.js`
- **Purpose:** Tests per-animation fullscreen flags instead of global fullscreen config.
- **Key symbols/config:** `fullScreen:true` inside each animation entry.
- **Dependencies/integration:** Same desktop-change, stacking-order iteration model.
- **Risks/study notes:** Useful for precedence testing vs global flag, but this script alone does not assert precedence outcomes.

## `sources/desktop/kwin/autotests/integration/effects/scripts/grabAlreadyGrabbedWindowForcedTest_owner.js`
- **Purpose:** Establishes initial grab ownership for `WindowAddedGrabRole`.
- **Key symbols/config:** `effect.grab(window, Effect.WindowAddedGrabRole)`; emits `ok`/`fail`.
- **Dependencies/integration:** Intended to run with a competing “thief” script.
- **Risks/study notes:** On its own, only checks basic grab success; conflict scenario validation depends on multi-script orchestration.

## `sources/desktop/kwin/autotests/integration/effects/scripts/grabAlreadyGrabbedWindowForcedTest_thief.js`
- **Purpose:** Tests forced grab override when role is already owned.
- **Key symbols/config:** Third arg `true` in `effect.grab(..., ..., true)` indicates force.
- **Dependencies/integration:** Requires prior owner grab to be meaningful.
- **Risks/study notes:** Outcome depends on script load/timing order; race sensitivity should be controlled by harness.

## `sources/desktop/kwin/autotests/integration/effects/scripts/grabAlreadyGrabbedWindowTest_grabber.js`
- **Purpose:** Companion script to take a non-forced grab.
- **Key symbols/config:** Standard `effect.grab(window, Effect.WindowAddedGrabRole)`.
- **Dependencies/integration:** Used in pairwise conflict tests without force semantics.
- **Risks/study notes:** Alone duplicates basic `grabTest`; value is in simultaneous execution context.

## `sources/desktop/kwin/autotests/integration/effects/scripts/grabAlreadyGrabbedWindowTest_owner.js`
- **Purpose:** Owner-side non-forced grab in already-grabbed-window scenario.
- **Key symbols/config:** Same `effect.grab` call and pass/fail response.
- **Dependencies/integration:** Must be coordinated with `..._grabber.js`.
- **Risks/study notes:** Distinction from grabber file is role in scenario orchestration, not logic differences.

## `sources/desktop/kwin/autotests/integration/effects/scripts/grabTest.js`
- **Purpose:** Baseline grab API success test.
- **Key symbols/config:** `effect.grab(window, Effect.WindowAddedGrabRole)`.
- **Dependencies/integration:** Triggered on `windowAdded`, reports singular success/failure.
- **Risks/study notes:** Does not test release path or contention.

## `sources/desktop/kwin/autotests/integration/effects/scripts/keepAliveTest.js`
- **Purpose:** Confirms default keep-alive behavior for close-time animation.
- **Key symbols/config:** `animate` on `windowClosed` with no explicit `keepAlive` (comment states default true).
- **Dependencies/integration:** Depends on ability to animate a closing window object.
- **Risks/study notes:** Only asserts callback trigger, not whether animation actually persists/render-completes after close.

## `sources/desktop/kwin/autotests/integration/effects/scripts/keepAliveTestDontKeep.js`
- **Purpose:** Tests explicit `keepAlive:false` path on close-time animation.
- **Key symbols/config:** Same scale animation as keepAlive test, but with `keepAlive:false`.
- **Dependencies/integration:** Same `windowClosed` hook.
- **Risks/study notes:** Response signal does not distinguish runtime behavior differences; harness must verify effect lifecycle externally.

## `sources/desktop/kwin/autotests/integration/effects/scripts/redirectAnimateDontTerminateTest.js`
- **Purpose:** Tests redirecting an active `animate` animation backward without terminating at source.
- **Key symbols/config:** `redirect(window.animation, Effect.Backward, Effect.DontTerminate)`.
- **Dependencies/integration:** Starts animation on add, redirects on minimize.
- **Risks/study notes:** Assumes animation is still active at minimize time; timing-sensitive in fast environments.

## `sources/desktop/kwin/autotests/integration/effects/scripts/redirectAnimateTerminateTest.js`
- **Purpose:** Same redirect scenario but with `TerminateAtSource`.
- **Key symbols/config:** `redirect(..., Effect.Backward, Effect.TerminateAtSource)`.
- **Dependencies/integration:** Same signal flow as previous file.
- **Risks/study notes:** Good for behavior matrix with DontTerminate variant; still only binary success/fail, no terminal state assertions.

## `sources/desktop/kwin/autotests/integration/effects/scripts/redirectSetDontTerminateTest.js`
- **Purpose:** Redirect test for `set(...)` animation handle with non-terminating policy.
- **Key symbols/config:** `set` + `keepAlive:false`, then `redirect(...DontTerminate)`.
- **Dependencies/integration:** Window minimize event drives redirect.
- **Risks/study notes:** Exercises API parity between `set` and `animate`; coverage still lacks post-redirect value verification.

## `sources/desktop/kwin/autotests/integration/effects/scripts/redirectSetTerminateTest.js`
- **Purpose:** Redirect test for `set(...)` with terminate-at-source policy.
- **Key symbols/config:** `redirect(...TerminateAtSource)` on a `set` animation.
- **Dependencies/integration:** Same lifecycle as other redirect tests.
- **Risks/study notes:** Completes terminate/non-terminate matrix for `set`; same timing caveats apply.

## `sources/desktop/kwin/autotests/integration/effects/scripts/screenEdgeTest.js`
- **Purpose:** Verifies scriptable screen-edge trigger registration.
- **Key symbols/config:** `registerScreenEdge(1, callback)`.
- **Dependencies/integration:** Requires test harness to activate edge `1`.
- **Risks/study notes:** Uses numeric edge id directly; readability depends on external enum mapping.

## `sources/desktop/kwin/autotests/integration/effects/scripts/screenEdgeTouchTest.js`
- **Purpose:** Verifies touch-screen-edge registration path.
- **Key symbols/config:** `registerTouchScreenEdge(1, callback)`.
- **Dependencies/integration:** Needs touch-capable edge trigger simulation.
- **Risks/study notes:** Mirrors non-touch test; potential environment dependency (touch support enabled).

## `sources/desktop/kwin/autotests/integration/effects/scripts/shortcutsTest.js`
- **Purpose:** Tests dynamic global shortcut registration and callback execution.
- **Key symbols/config:** `registerShortcut("testShortcut", "Test Shortcut", "Meta+Shift+Y", ...)`.
- **Dependencies/integration:** Depends on shortcut manager and non-conflicting key chord.
- **Risks/study notes:** Hardcoded accelerator may conflict in broader environments; test harness should isolate input mapping.

## `sources/desktop/kwin/autotests/integration/effects/scripts/ungrabTest.js`
- **Purpose:** End-to-end grab then ungrab validation.
- **Key symbols/config:** `effect.grab(...WindowAddedGrabRole)` on add, `effect.ungrab(...)` on minimize.
- **Dependencies/integration:** Multi-step state transition through `minimizedChanged`.
- **Risks/study notes:** Assumes minimize event occurs after successful grab; does not validate behavior of duplicate ungrab calls or post-ungrab ownership state.

