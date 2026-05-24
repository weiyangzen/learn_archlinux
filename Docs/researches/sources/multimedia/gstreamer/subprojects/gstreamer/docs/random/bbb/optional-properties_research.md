# Research: sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/bbb/optional-properties

Source group: `group-025219-a61f5c5d3c16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/bbb/optional-properties`

### Purpose
This document is a policy note for **when adding new caps properties is safe or unsafe** in GStreamer (written in the 0.8 era), balancing bug fixes against negotiation compatibility and regression risk.

### Important Symbols / Configuration Concepts
- Decision split:
  - `Case 1`: missing property makes all usage fail → add as **required** immediately.
  - `Case 2`: missing property breaks only some usage → evaluate semantics carefully.
- `Case 2a` (missing means `ANY`/unknown):
  - Optional properties are acceptable.
  - Examples: `buffer-frames` (float audio), `framed` (MPEG audio), `rate/channels` behavior.
  - Uses set/subset reasoning (some explicit values are effectively invalid because they imply broader sets).
- `Case 2b` (missing means a specific default value):
  - Subtraction/intersection semantics matter; optionality can regress behavior.
  - `2bII` (temporary optional allowed): `pixel-aspect-ratio` (default `1/1`) where adding it fixes bugs without introducing new regressions.
  - `2bI` (optional disallowed): `stride` (raw video default implicit alignment), where mixed support can break existing pipelines.
- Additional examples:
  - Required-in-practice: WMA `extra_data`, `channel-positions` for `channels > 2`.
  - Rejected optional in stable behavior: `channel-positions` for `channels=1,2`.

### Dependencies
- Relies on GStreamer caps negotiation model:
  - caps intersection/subtraction behavior
  - implicit defaults vs explicit constraints
  - backward compatibility expectations in stable series

### Integration Role
- Acts as a **governance/design guideline** for contributors changing media caps schemas.
- Helps reviewers decide if a property change is:
  - safe as optional,
  - must be required,
  - or should be deferred until ecosystem-wide rollout.

### Risks Highlighted
- Misclassifying a property between 2a/2b can cause regressions or crashes.
- “Temporary optional” properties may persist too long and create long-term ambiguity.
- Mixed-element support for behavior-affecting defaults (e.g., `stride`) can break previously working pipelines.
- Decision process is partly social (“consensus/politics”), so inconsistent enforcement is possible.

### Study Notes
- Core heuristic: treat caps values as sets; ask whether “missing” means `ANY` or a concrete default.
- If missing = `ANY`, optionality is usually mathematically safe.
- If missing = concrete behavior/default, optional rollout is high risk unless proven non-regressive.
- Useful as historical rationale for current caps-evolution review standards.

