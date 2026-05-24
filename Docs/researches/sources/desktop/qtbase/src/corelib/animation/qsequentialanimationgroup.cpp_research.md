# Research: sources/desktop/qtbase/src/corelib/animation/qsequentialanimationgroup.cpp

Source group: `group-014136-fe8b9a5632cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/animation/qabstractanimation.cpp`
- **Purpose:** Core runtime of Qt animation framework: state machine (`Stopped/Paused/Running`), unified ticking, loop/direction/time progression, and driver abstraction.
- **Important symbols/config:** `QAbstractAnimationPrivate::setState`, `QAbstractAnimation::setCurrentTime`, `QUnifiedTimer`, `QAnimationTimer`, `QAnimationDriver`, `QDefaultAnimationDriver`, `mulSaturating`, `DEFAULT_TIMER_INTERVAL=16`, `PAUSE_TIMER_COARSE_THRESHOLD=2000`.
- **Dependencies:** `qabstractanimation.h`, `qanimationgroup.h`, private property/binding infra (`qproperty_p.h`), timers/events (`QElapsedTimer`, `QBasicTimer`, queued `invokeMethod`), optional WASM driver.
- **Integration role:** Central scheduler for all `QAbstractAnimation` subclasses (`QVariantAnimation`, property/group/pause animations); thread-local singleton timers coordinate C++/QML timing via `QAbstractAnimationTimer`.
- **Risks:** Reentrancy-sensitive loops (`insideTick`, `insideRestart` guards), subtle stop/finished emission conditions, binding invalidation side effects, potential drift/negative-delta behavior when custom drivers installed, saturation to `INT_MAX` may hide logical overflow.
- **Study notes:** Follow control path `start()` -> `setState(Running)` -> timer registration -> `updateAnimationsTime()` -> `setCurrentTime()` -> subclass `updateCurrentTime()`; also inspect how pause animations trigger coarse/precise pause timer switching.

## `sources/desktop/qtbase/src/corelib/animation/qabstractanimation.h`
- **Purpose:** Public API contract for base animation and animation driver.
- **Important symbols/config:** `QAbstractAnimation` enums (`Direction`, `State`, `DeletionPolicy`), properties (`state`, `loopCount`, `currentTime`, `currentLoop`, `direction`, `duration`), pure virtuals `duration()`/`updateCurrentTime()`, hooks `updateState()`/`updateDirection()`, `QAnimationDriver`.
- **Dependencies:** `QObject`, Qt property/bindable system, `QT_REQUIRE_CONFIG(animation)`.
- **Integration role:** ABI-facing surface subclasses must implement; consumed by groups, variant/property animation classes, and user code.
- **Risks:** API allows undefined durations (`-1`) and infinite loops (`-1`), so callers must handle non-terminating animations correctly.
- **Study notes:** Treat this as semantic source-of-truth; behavior details are in `.cpp` private state transitions.

## `sources/desktop/qtbase/src/corelib/animation/qabstractanimation_p.h`
- **Purpose:** Private internals for animation state storage and timer/driver plumbing.
- **Important symbols/config:** `QAbstractAnimationPrivate` bindable/compat properties (`state`, `direction`, `totalCurrentTime`, `loopCount`, `currentLoop`), flags (`isPause`, `isGroup`, `hasRegisteredTimer`), `QUnifiedTimer`, `QAnimationTimer`, `QDefaultAnimationDriver`, `QAnimationDriverPrivate`.
- **Dependencies:** `QObjectPrivate`, `qproperty_p.h`, timers (`QBasicTimer`, `QElapsedTimer`), WASM-specific driver include.
- **Integration role:** Backbone for all animation subclasses; private flags influence scheduler behavior (e.g., pause/group handling).
- **Risks:** Private header not API-stable; misuse of flags or direct private reliance outside Qt internals is brittle.
- **Study notes:** Map each private flag to behavior in `qabstractanimation.cpp` (especially registration and pause-group logic).

## `sources/desktop/qtbase/src/corelib/animation/qanimationgroup.cpp`
- **Purpose:** Generic container behavior for animation groups (ownership, insertion/removal, child-event synchronization).
- **Important symbols/config:** `addAnimation`, `insertAnimation`, `removeAnimation`, `takeAnimation`, `clear`, `QAnimationGroupPrivate::clear`, `animationRemoved`.
- **Dependencies:** `qanimationgroup_p.h`, `QAbstractAnimationPrivate`, `QEvent::ChildAdded/ChildRemoved`, STL `std::find`.
- **Integration role:** Base class used by parallel and sequential groups; enforces parent-child ownership and group pointer linkage.
- **Risks:** Explicit warning: no loop-cycle detection when adding animations; child removal during destruction is carefully handled to avoid UB.
- **Study notes:** Understand ownership transfer semantics (`takeAnimation` vs `removeAnimation`) before modifying group lifecycle logic.

## `sources/desktop/qtbase/src/corelib/animation/qanimationgroup.h`
- **Purpose:** Public API for animation containers.
- **Important symbols/config:** Abstract `QAnimationGroup` with list management methods and protected `event()` override.
- **Dependencies:** `qabstractanimation.h`, `QT_REQUIRE_CONFIG(animation)`.
- **Integration role:** Shared interface for `QParallelAnimationGroup` and `QSequentialAnimationGroup`.
- **Risks:** Public insertion APIs can create logical cycles; caller responsibility.
- **Study notes:** Minimal header; most behavior and constraints are in cpp/private classes.

## `sources/desktop/qtbase/src/corelib/animation/qanimationgroup_p.h`
- **Purpose:** Private base internals for group subclasses.
- **Important symbols/config:** `QAnimationGroupPrivate::animations`, virtual hooks `animationInsertedAt`/`animationRemoved`, `clear`, uncontrolled-animation signal connect/disconnect helper.
- **Dependencies:** `qanimationgroup.h`, private abstract animation internals.
- **Integration role:** Extension point for sequential/parallel policy implementations.
- **Risks:** Signal-slot string-based connect/disconnect (legacy macros) is more fragile than pointer syntax.
- **Study notes:** Derived private classes override only the policy hooks; core storage/lifecycle remains here.

## `sources/desktop/qtbase/src/corelib/animation/qparallelanimationgroup.cpp`
- **Purpose:** Executes child animations concurrently and coordinates completion semantics.
- **Important symbols/config:** `duration()` as max child total duration, `updateCurrentTime`, `updateState`, `updateDirection`, uncontrolled tracking via `uncontrolledFinishTime`, helpers `shouldAnimationStart`, `applyGroupState`.
- **Dependencies:** `qparallelanimationgroup_p.h`, `QHash`, inherited group/base animation APIs.
- **Integration role:** Parallel policy layer atop `QAnimationGroup`; interoperates with infinite/uncontrolled child animations.
- **Risks:** Complex loop/direction transitions can double-start/late-stop edges; uncontrolled animations need finish bookkeeping to avoid never-ending group.
- **Study notes:** Validate forward/backward seek semantics and when children are started/stopped near duration boundaries.

## `sources/desktop/qtbase/src/corelib/animation/qparallelanimationgroup.h`
- **Purpose:** Public class declaration for parallel grouping behavior.
- **Important symbols/config:** Overrides `duration`, `updateCurrentTime`, `updateState`, `updateDirection`; private slot `_q_uncontrolledAnimationFinished`.
- **Dependencies:** `qanimationgroup.h`.
- **Integration role:** Public parallel orchestration type used directly by applications.
- **Risks:** Behavior depends heavily on private state in `_p.h`; API itself is thin.
- **Study notes:** Pair with cpp/private for real semantics.

## `sources/desktop/qtbase/src/corelib/animation/qparallelanimationgroup_p.h`
- **Purpose:** Private state for parallel group policy.
- **Important symbols/config:** `uncontrolledFinishTime` hash, `lastLoop`, `lastCurrentTime`, lifecycle helpers.
- **Dependencies:** `qparallelanimationgroup.h`, `qanimationgroup_p.h`, `QHash`.
- **Integration role:** Tracks indefinite child completion and loop transition state.
- **Risks:** Hash key lifetime assumptions rely on strict add/remove/disconnect discipline.
- **Study notes:** Focus on `uncontrolledFinishTime` state transitions for infinite-duration children.

## `sources/desktop/qtbase/src/corelib/animation/qpauseanimation.cpp`
- **Purpose:** Implements a no-op animation representing elapsed delay.
- **Important symbols/config:** `QPauseAnimationPrivate::duration` (bindable compat property), `isPause=true`, `updateCurrentTime` no-op, duration validation (`>=0`).
- **Dependencies:** `qabstractanimation_p.h`, private property support.
- **Integration role:** Used directly and via `QSequentialAnimationGroup::addPause/insertPause`; timer layer treats pause animations specially.
- **Risks:** Negative duration rejected with warning; otherwise straightforward.
- **Study notes:** Key effect is not value updates, but timer scheduling behavior via `isPause`.

## `sources/desktop/qtbase/src/corelib/animation/qpauseanimation.h`
- **Purpose:** Public API declaration for pause animation.
- **Important symbols/config:** `duration` property/bindable, constructors with optional `msecs`, overrides `duration()` and `updateCurrentTime`.
- **Dependencies:** Includes `qanimationgroup.h` (for framework context).
- **Integration role:** Public delay primitive in sequential timelines.
- **Risks:** None beyond duration misuse.
- **Study notes:** Simple class; semantic behavior mostly inherited from base state machine.

## `sources/desktop/qtbase/src/corelib/animation/qpropertyanimation.cpp`
- **Purpose:** Animates a QObject property through QVariant interpolation.
- **Important symbols/config:** `QPropertyAnimationPrivate::updateMetaProperty`, `updateProperty`, target/property setters guarded to `Stopped` state, destroyed-target handling, `updateState` conflict resolution via static hash+mutex (one animation per target/property).
- **Dependencies:** `QVariantAnimation`, `QMetaObject::metacall`, `QMetaProperty`, `QMutex`/`QBasicMutex`, `QHash`.
- **Integration role:** Bridges generic interpolation (`QVariantAnimation`) to Qt property system.
- **Risks:** Runtime warnings for missing/non-writable properties; concurrent animations on same target/property forcibly stop previous top-level group; state assumptions around object destruction are delicate.
- **Study notes:** Read `updateState` carefully; it is where collision policy and default start-value behavior are enforced.

## `sources/desktop/qtbase/src/corelib/animation/qpropertyanimation.h`
- **Purpose:** Public API for property animation specialization.
- **Important symbols/config:** Properties `propertyName`, `targetObject`; overrides `updateCurrentValue` and `updateState`.
- **Dependencies:** `qvariantanimation.h`.
- **Integration role:** Common high-level animation class used by app/UI code.
- **Risks:** Cannot change target/property while running (enforced at runtime).
- **Study notes:** API is intentionally small; important behavior lives in private helper logic.

## `sources/desktop/qtbase/src/corelib/animation/qpropertyanimation_p.h`
- **Purpose:** Private storage/logic for property animation metadata and target lifecycle.
- **Important symbols/config:** compat properties `targetObject`, `propertyName`, fields `propertyType`, `propertyIndex`, `targetObjectDestroyed`.
- **Dependencies:** `qvariantanimation_p.h`, `qproperty_p.h`.
- **Integration role:** Caches reflection info and ensures safe stop on target destruction.
- **Risks:** If metadata gets stale due to dynamic property changes, update path depends on explicit `updateMetaProperty` calls.
- **Study notes:** Internal invariant: non-stopped states require non-null target object.

## `sources/desktop/qtbase/src/corelib/animation/qsequentialanimationgroup.cpp`
- **Purpose:** Executes child animations serially, including seek/rewind/loop behavior and pause insertion helpers.
- **Important symbols/config:** `indexForCurrentTime`, `advanceForwards`, `rewindForwards`, `setCurrentAnimation`, `activateCurrentAnimation`, uncontrolled duration tracking (`actualDuration`), `addSaturating`.
- **Dependencies:** `qsequentialanimationgroup_p.h`, `qpauseanimation.h`, overflow helpers (`qAddOverflow`).
- **Integration role:** Sequential policy layer atop `QAnimationGroup`, with current-animation signal and precise timeline-to-child mapping.
- **Risks:** Highly stateful transitions; note inline comment `//### WRONG,` near forward loop indicates known questionable logic point; undefined-duration children complicate duration/seek semantics.
- **Study notes:** Start with `updateCurrentTime` and trace index mapping + loop transitions; this file has the densest correctness surface in the group set.

## `sources/desktop/qtbase/src/corelib/animation/qsequentialanimationgroup.h`
- **Purpose:** Public declaration for sequential animation container.
- **Important symbols/config:** `currentAnimation` bindable property, `addPause`, `insertPause`, `currentAnimationChanged` signal, overrides for state/time/direction updates.
- **Dependencies:** `qanimationgroup.h`.
- **Integration role:** User-facing ordered timeline composition class.
- **Risks:** Public insertion/removal during playback can trigger constrained behavior/warnings from private logic.
- **Study notes:** API promises one active child at a time; implementation details are in private/cpp.

## `sources/desktop/qtbase/src/corelib/animation/qsequentialanimationgroup_p.h`
- **Purpose:** Private state and algorithms for sequential policy.
- **Important symbols/config:** `AnimationIndex {index,timeOffset}`, `currentAnimation` bindable, `currentAnimationIndex`, `actualDuration`, `lastLoop`, transition helpers and uncontrolled finish slot.
- **Dependencies:** `qanimationgroup_p.h`, `qproperty_p.h`.
- **Integration role:** Encapsulates timeline partitioning and active-child switching.
- **Risks:** Mixed responsibilities (indexing, state transitions, duration caching) increase chance of edge regressions.
- **Study notes:** Verify invariants around `currentAnimationIndex/currentAnimation` coherence after insert/remove.

## `sources/desktop/qtbase/src/corelib/animation/qvariantanimation.cpp`
- **Purpose:** Generic QVariant interpolation engine with keyframes, easing, and interpolator registry.
- **Important symbols/config:** `QVariantAnimationPrivate::recalculateCurrentInterval`, `setCurrentValueForProgress`, `setValueAt`, `convertValues`, `getInterpolator`, global registered interpolators + mutex, default built-in interpolations for scalar/geometry types.
- **Dependencies:** `qvariantanimation_p.h`, `QEasingCurve`, QVariant/QMetaType, `std::lower_bound`, static globals with locking.
- **Integration role:** Base for `QPropertyAnimation` and custom animation subclasses; translates time into value progression.
- **Risks:** Type mismatch falls back to default invalid interpolator output; custom interpolator registration is global and impacts future animations process-wide; zero-duration and easing extrapolation edge cases.
- **Study notes:** The interval recalculation logic is central; understand boundary behavior when keyframes omit step `0`/`1`.

## `sources/desktop/qtbase/src/corelib/animation/qvariantanimation.h`
- **Purpose:** Public API for keyframe/easing/value animation over QVariant.
- **Important symbols/config:** Properties (`startValue`, `endValue`, `currentValue`, `duration`, `easingCurve`), keyframe APIs, virtual `updateCurrentValue`/`interpolated`, template `qRegisterAnimationInterpolator`.
- **Dependencies:** `qabstractanimation.h`, `qeasingcurve.h`, QVariant container types.
- **Integration role:** Core extensibility point for non-property value animation and subclass customization.
- **Risks:** Global interpolator registration can create hidden cross-component coupling.
- **Study notes:** Prefer subclass override of `interpolated` for localized behavior when global registration would be risky.

## `sources/desktop/qtbase/src/corelib/animation/qvariantanimation_p.h`
- **Purpose:** Private data model/interpolation helpers for `QVariantAnimation`.
- **Important symbols/config:** current/default values, current keyframe interval, bindable `easing`/`duration`, interpolator pointer, template `_q_interpolate` specializations.
- **Dependencies:** `qabstractanimation_p.h`, `qproperty_p.h`, type traits.
- **Integration role:** Implements internal value progression math and type conversion support.
- **Risks:** Interpolator function-pointer casting and type assumptions are performance-oriented but fragile if misused.
- **Study notes:** Keep mental model of two-stage progress: raw time -> eased progress -> local interval progress -> interpolation.

