# Research: sources/gaming/wine/dlls/dsound/tests/Makefile.in

Source group: `group-018791-b267b6b74b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dsound/tests/Makefile.in`
**Purpose**
Build manifest for the `dsound.dll` Wine test module.

**Important symbols/configuration**
- `TESTDLL = dsound.dll`: test binary target.
- `IMPORTS = dmoguids dsound msdmo ole32 version user32`: runtime link dependencies (DirectSound core + COM/Win32 support libs).
- `SOURCES`: test units compiled into one module (`capture.c`, `ds3d.c`, `ds3d8.c`, `dsound.c`, plus `dsound8.c`, `duplex.c`, `propset.c`).

**Integration role**
- Defines that these test files are linked together, enabling cross-object helper reuse (notably shared helpers declared in `dsound_test.h` and non-static functions in sibling files).

**Risks**
- Source-level coupling across files means refactors to shared helpers can break multiple tests at link/runtime.

**Study notes**
- Treat this as the “wiring map” before reading any single test file.

---

## `sources/gaming/wine/dlls/dsound/tests/capture.c`
**Purpose**
Covers DirectSound capture APIs: object creation, COM behavior, enumeration, capture-buffer semantics, notifications, and status transitions.

**Important symbols/configuration**
- `TIMESTAMP_NOTIFICATIONS`, `TOTAL_NOTIFICATIONS`: fixed notification cadence test model.
- `IDirectSoundCapture_test()`: lifecycle and initialization-state contract checks (`UNINITIALIZED`, `ALREADYINITIALIZED`, invalid args).
- `test_capture()`: COM and factory creation matrix (`CoCreateInstance`, `DirectSoundCaptureCreate`, default device GUIDs, invalid GUID path).
- `capture_state_t`, `capture_buffer_service()`: ring-buffer lock/unlock servicing tied to notification events.
- `test_capture_buffer()`: caps/format/status behavior, notify setup via `IDirectSoundNotify`, start/stop behavior checks.
- `dscenum_callback()` / `test_enumerate()`: per-device format-creation sweeps using shared `formats[]`.
- `test_COM()`: aggregation rejection, interface-specific refcount behavior, object lifetime across related interfaces.

**Dependencies**
- COM (`ole32`), Win32 sync (`CreateEvent`, waits), DirectSound capture interfaces, shared helpers from `dsound_test.h` (`formats`, `init_format`, `format_string`).

**Integration role**
- Validates capture-side API compatibility and error contracts against Windows behavior, including legacy struct fallback (`DSCBUFFERDESC1`).

**Risks**
- Hardware/driver variability heavily influences return codes (`DSERR_NODRIVER`, `DSERR_ALLOCATED`, `E_FAIL`), causing environment-sensitive outcomes.
- Timing-based notification waits (3s) can be flaky under load/VM.
- Some test branches are disabled (`if (0)`), leaving known gaps (non-PCM and intentionally invalid extreme formats).

**Study notes**
- Focus on error-code tolerance patterns and `broken()`/fallback usage; this is where Wine compatibility nuances are encoded.

---

## `sources/gaming/wine/dlls/dsound/tests/ds3d.c`
**Purpose**
Main DirectSound (non-8) playback/3D behavior suite: format handling, buffer controls, listener/buffer 3D motion, duplication, and Doppler correctness.

**Important symbols/configuration**
- Utility exports used broadly:
- `wave_generate_la()`: synthesizes 440 Hz PCM/float sample data (8/16/24/32-bit).
- `get_hwnd()`, `init_format()`, `getDSBCAPS()`.
- Playback engine:
- `play_state_t`, `buffer_refill()`, `buffer_silence()`, `buffer_service()`.
- Core verifier:
- `test_buffer()`: caps/format/frequency/status checks, SetFormat rules, 3D parameter paths, live playback duration validation.
- Scenario suites:
- `test_primary()`, `test_secondary()`, `test_primary_3d()`, `test_primary_3d_with_listener()`.
- Doppler/orientation math checks:
- `check_doppler()`, `test_doppler()`.
- Enumeration driver:
- `dsenum_callback()` dispatches full matrix per device.

**Dependencies**
- DirectSound + DirectSound3D interfaces, KS media GUIDs (`ks.h`, `ksmedia.h`), shared constants/macros from `dsound_test.h`.

**Integration role**
- Serves as the core helper/provider file for tone generation and generic DS test primitives reused by sibling tests.
- Encodes expected Win32 behavior for 3D APIs, including NaN/orientation edge handling and deferred-commit semantics.

**Risks**
- Highly timing/audio-device dependent; interactive checks rely on human listening.
- Frequency/duration assertions can be noisy on unstable timers/VM audio stacks.
- Wide acceptance windows and `broken()` clauses indicate cross-version/driver inconsistency.

**Study notes**
- Read `test_buffer()` first; most other tests are scenario wrappers around it.
- Doppler tests are particularly valuable for validating math/physics parity.

---

## `sources/gaming/wine/dlls/dsound/tests/ds3d8.c`
**Purpose**
DirectSound8-oriented variant of 3D/panning tests, mirroring `ds3d.c` but using `IDirectSound8` creation/control paths.

**Important symbols/configuration**
- `test_buffer8()`, `test_secondary8()`, `test_primary8()`, `test_primary_3d8()`, `test_primary_3d_with_listener8()`.
- Playback state helpers (`buffer_refill8`, `buffer_silence8`, `buffer_service8`) parallel non-8 versions.
- Validates DS8-specific constraints:
- 3D buffer format constraints (e.g., stereo 3D should fail).
- Invalid flag combinations (`CTRL3D` + incompatible controls) return `DSERR_INVALIDPARAM`.
- Duplicate buffer semantics through `IDirectSound8_DuplicateSoundBuffer`.

**Dependencies**
- Relies on shared helpers from sibling sources (`wave_generate_la`, `get_hwnd`, `init_format`, `format_string`, `getDSBCAPS`) plus `dsound_test.h`.

**Integration role**
- Ensures DS8 entry points preserve expected behavior and regressions are caught separately from classic DS interfaces.

**Risks**
- Near-duplicate logic vs `ds3d.c` risks drift/maintenance divergence.
- Same hardware/timing sensitivity as non-8 suite.

**Study notes**
- Compare with `ds3d.c` to identify intentional API-delta checks vs straight duplication.

---

## `sources/gaming/wine/dlls/dsound/tests/dsound.c`
**Purpose**
Broad DirectSound core conformance suite: COM creation/initialization, primary/secondary buffer behavior, format validation, notifications, locking semantics, hardware-buffer limits, and apartment-model side effects.

**Important symbols/configuration**
- COM + object lifecycle:
- `IDirectSound_test()`, `IDirectSound_tests()`, `test_dsound()`.
- Buffer/format suites:
- `test_primary()`, `test_primary_secondary()`, `test_secondary()`, `test_frequency()`, `test_block_align()`, `test_invalid_fmts()`.
- Invalid format matrix:
- `perform_invalid_fmt_tests()` + `do_invalid_fmt_test()` cover PCM/extensible edge rules, channel count semantics, valid-bits constraints.
- Notification behavior:
- `test_notify()`, `test_notifications()`, `test_notifications_noloop()`, `test_duplicate()`.
- Lock/unlock contract stress:
- `test_lock_one()`, `test_unlock_one()`, `test_lock()` include detailed pointer/size/error expectations.
- System-level behavior:
- `test_hw_buffers()` probes `DSCAPS` hardware mixing limits.
- `test_implicit_mta()` + `check_apttype()` validate implicit MTA behavior after DirectSound init.
- `test_primary_independent()` checks primary-buffer independence across two `IDirectSound` objects.

**Dependencies**
- Heavy use of DirectSound, COM apartment APIs, KS format GUIDs, shared helpers from `dsound_test.h` and utility functions from sibling files.

**Integration role**
- Central regression safety net for `dsound` behavior across API surface and edge conditions.
- Provides many cross-version compatibility expectations via permissive assertions (`broken()`, multi-code acceptance).

**Risks**
- Extensive driver/version branching can hide strict regressions if over-broad acceptance is added.
- Lock/unlock tests encode subtle behavior; easy to regress with internal buffer-management refactors.
- Apartment tests depend on COM initialization ordering; test ordering matters (`test_implicit_mta()` intentionally first).

**Study notes**
- Prioritize `test_lock()` and `perform_invalid_fmt_tests()` for implementation correctness details.
- This file is the best map of expected Win32 compatibility boundaries for `dsound`.

