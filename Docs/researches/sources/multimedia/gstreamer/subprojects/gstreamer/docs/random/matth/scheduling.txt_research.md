# Research: sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/matth/scheduling.txt

Source group: `group-025223-288f3bc17a0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/matth/scheduling.txt`

### Purpose
Design note for an `INCSCHED1` scheduler/state-transition redesign in GStreamer, focused on preventing liveness failures (deadlocks/blocking) during state changes in threaded pipelines.

### Important symbols and configuration ideas
- `GstThread` / `GstQueue` proposed rename to `GstPtThread` / `GstPtQueue` for pthread-specific variants.
- `GstPtQueue` must span a pthread boundary (pad peers must have different managers), otherwise error.
- State model constrained to `NULL <-> READY <-> PAUSED <-> PLAYING`.
- Split responsibilities by execution context:
- “Top half” = managing container caller context (likely app thread).
- “Bottom half” = managing container main loop.
- Element-level `change_state` performs actual state-variable transition and resource open/close.
- Cothread scheduler replans on transitions (examples given for `Paused->Playing` and `Ready->Paused`).

### Dependencies and assumptions
- Pthread-based container/queue model (`GstPtThread`, `GstPtQueue`).
- Cooperative scheduling primitives (`cothread_switch(0)`, plan/cothread pointers).
- Condition-variable signaling/waiting in queue and manager layers.
- A non-blocking or interruptible I/O helper library (select/poll style with wake FD).
- Optional signal-based thread interruption/escalation path for uncooperative blocking libraries.

### Integration role
- Sits as architecture guidance between pipeline/thread managers, queue synchronization, element I/O behavior, and scheduler replanning.
- Defines how state-change propagation should preempt blocked pull/push/I/O paths so `change_state` can complete.
- Clarifies who owns wakeup, waiting, and acknowledgment during transitions.

### Risks and open concerns
- Signal-killing blocked element threads is hazardous (async-signal-safety, resource corruption, portability).
- “Only one sleep condition” / “only one blocking I/O element” assumptions may not hold for complex graphs.
- Queue boundary enforcement could reject valid topologies if manager identity logic is ambiguous.
- Wiping element stack/state on transitions (e.g., `Paused->Ready`) risks data loss unless plugins persist state explicitly.
- Notes are proposal-level and branch-specific (`INCSCHED1`), not guaranteed to match final/mainline behavior.

### Study notes
- Treat this as historical scheduler intent, useful for understanding legacy deadlock handling strategy.
- Key pattern: every potentially blocking wait path must be wakeable by pending state transition.
- Verify modern code paths for equivalents of:
- pending-state checks after each element switch,
- wake FD integration in I/O,
- queue-level cond-wait interruption,
- scheduler plan reset/resume semantics across state transitions.

