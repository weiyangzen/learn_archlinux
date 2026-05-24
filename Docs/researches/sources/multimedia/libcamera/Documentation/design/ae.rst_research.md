# Research: sources/multimedia/libcamera/Documentation/design/ae.rst

Source group: `group-025343-6876fa70655a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/Documentation/design/ae.rst`

**Purpose**
- Defines libcamera’s AE/AGC control model for exposure time and analogue gain, especially mixed auto/manual operation and flickerless transitions.
- Replaces ambiguous legacy behaviors (single `AeEnable`, magic values, lock-only flows) with explicit per-subcontrol modes and state semantics.

**Important symbols / configuration**
- `ExposureTime`, `AnalogueGain`: manual value controls.
- `ExposureTimeMode`, `AnalogueGainMode`: per-control levers (`Auto=0`, `Manual=1`).
- `AeEnable`: convenience control mapping to both modes at once (`true` => both auto, `false` => both manual); not returned in metadata.
- `AeState`: unified AE state metadata (`Idle`, `Searching`, `Converged`), replacing older `AeLocked` for reporting.
- Core rule: manual values set while corresponding mode is `Auto` are ignored and **not retained**; when switching to manual without a new value, last auto-computed applied value acts like a lock.

**Dependencies**
- Depends on a unified AEGC algorithm path that computes exposure and gain together.
- Depends on request/result pipeline timing (multi-frame sensor apply latency) and metadata feedback loop.
- Depends on camera capability matrix (some devices may not support manual for one or both subcontrols).

**Integration role**
- Serves as normative behavior contract between applications, libcamera controls API, IPA algorithm logic, and sensor programming.
- Enables independent auto/manual control for exposure and gain while preserving backward compatibility via `AeEnable`.
- Establishes forward-extensible design for future aperture subcontrol integration.

**Risks / edge cases**
- Transition timing remains frame-latency-bound; apps must sequence requests using metadata-confirmed state progression.
- If manual mode is entered before providing manual value, behavior intentionally “locks” to last auto-applied value; app authors may misinterpret this as stale/manual bug.
- Devices lacking manual support for one/both subcontrols may never report `AeState=Idle`.
- Startup in manual without supplied value relies on “best-effort default,” which can vary by platform.

**Study notes**
- Key conceptual split: mode controls decide source-of-truth; value controls only matter in manual mode.
- The no-retention-in-auto rule is the critical mechanism that removes flicker and avoids magic-value hacks.
- Validate understanding with transition traces: auto→manual (no value), auto→manual (with delayed value), manual→auto convergence behavior, and partial-manual (`ExposureTimeMode != AnalogueGainMode`).

