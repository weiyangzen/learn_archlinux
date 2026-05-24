# Research: sources/virtualization-containers/qemu/tests/audio/modinfo-stub.c

Source group: `group-036799-c7f42dd6d6d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/audio/audio-stubs.c`

**Purpose**
- Provides linker stubs so `test-audio` can build/run standalone without full system/UI/runtime pieces.

**Important symbols/config**
- Globals: `using_spice`, `using_dbus_display`, `qemu_spice`.
- `dbus_display_error_quark()` returns static GLib quark `"dbus-display-error-quark"`.
- `WIN32` stub: `dbus_win32_import_socket(...)` always returns `true`.
- Replay stubs: `replay_audio_out`, `replay_audio_in_start`, `replay_audio_in_sample_lr`, `replay_audio_in_finish` are no-ops.
- VM state hooks: `qemu_add_vm_change_state_handler(...)` returns dummy pointer; delete is no-op.
- `runstate_is_running()` always returns `true`.

**Dependencies**
- Includes DBus/SPICE/replay/runstate headers from QEMU plus GLib quark API via included headers.

**Integration role**
- Test-only shim layer to satisfy symbols expected by audio/backend code when full QEMU runtime is absent.

**Risks**
- Behavior is intentionally fake; can mask bugs that rely on real runstate transitions, replay flow, or DBus/socket semantics.
- Dummy VM handler pointer is non-functional and only safe if never dereferenced.

**Study notes**
- If tests evolve to validate replay/runstate/UI interactions, these stubs must be replaced with richer fakes or real components.

---

## `sources/virtualization-containers/qemu/tests/audio/meson.build`

**Purpose**
- Defines build logic for manual `test-audio` binary under system-mode builds.

**Important symbols/config**
- Early exit: `if not have_system subdir_done()`.
- Module metadata handling when `enable_modules`:
  - Default source `modinfo-stub.c`.
  - If `audio_modinfo_files` present, generates `modinfo.c` via `modinfo_generate --skip-missing-deps`.
  - Wraps into static library and `declare_dependency`.
- Builds executable `test-audio` from `test-audio.c`, `audio-stubs.c`, and `dbus_display1`.

**Dependencies**
- Links with `audio`, `qemuutil`, optional `modinfo_dep`, `gio`, `spice`, `sdl`.

**Integration role**
- Keeps test outside automated suite (commented rationale: depends on host audio stack), but still integrated into QEMU build graph.

**Risks**
- Manual-only test can regress unnoticed in CI.
- Host/environment dependency (audio backend availability, SDL/SPICE/DBus) may cause inconsistent behavior across machines.

**Study notes**
- `--audiodev` runtime option in test source is important for reproducibility (e.g., forcing `none` backend).

---

## `sources/virtualization-containers/qemu/tests/audio/modinfo-stub.c`

**Purpose**
- Minimal fallback module info table when generated modinfo is unavailable.

**Important symbols/config**
- Defines `const QemuModinfo qemu_modinfo[] = { { /* end of list */ } };`.

**Dependencies**
- `qemu/module.h` type definition; `qemu/osdep.h` common portability header.

**Integration role**
- Satisfies `module_init_info(qemu_modinfo)` call path in `test-audio` without requiring generated module metadata.

**Risks**
- Empty modinfo means module discovery/init beyond built-ins is not exercised.

**Study notes**
- Paired with Meson conditional: generated modinfo is preferred when available.

---

## `sources/virtualization-containers/qemu/tests/audio/test-audio.c`

**Purpose**
- Manual GLib test program validating QEMU audio backend APIs for output/input behavior, capture, null-safety, multi-voice handling, and invalid settings.

**Important symbols/config**
- Audio constants: `SAMPLE_RATE=44100`, stereo, 16-bit, 2s sine at `440Hz`, `BUFFER_FRAMES=1024`.
- CLI options:
  - `--audiodev/-a` to select backend spec (`id=test` appended unless help form).
  - `--trace/-T` to configure tracing.
- Core helpers:
  - `get_test_audio_backend()` chooses named/default backend and hard-fails on error.
  - `open_test_voice_out/in()` uses shared `default_test_settings`.
  - `generate_sine_samples()` and `test_sine_callback()` produce/feed PCM.
- Capture path:
  - `TestCaptureState`, capture ops (`notify/capture/destroy`), `compare_sine_samples()` with tolerance and 90% match assertion.
- Test cases registered under `/audio/...` for prio list, out/in state, sine playback, buffer size, volume, capture, null handling, multiple voices, invalid settings.
- Initialization flow:
  - GLib test init, trace/module init, `QEMU_MODULE_DIR` env setup, `module_init_info(qemu_modinfo)`.
  - Main loop init, optional audiodev parse, default audiodev creation/init.
  - `audio_cleanup()` after `g_test_run()`.

**Dependencies**
- QEMU subsystems: audio core/internal API, module/trace/log/config/main-loop.
- GLib test and options framework.
- Math (`sin`), optional SDL include behavior under `CONFIG_SDL`.

**Integration role**
- Exercises backend-facing API contract in near-runtime conditions (main loop + audio_run), without full VM execution.

**Risks**
- Timing-sensitive loops (`main_loop_wait`, sleeps, timeouts) can be flaky under load/slow hosts.
- Assertions assume deterministic frame production/capture ratios; backend differences may cause false failures.
- `test_audio_multiple_voices` calls `audio_be_set_active_in`/`close_in` even if `in1` could be `NULL`; safety relies on backend null-handling.
- Manual test status means limited automatic regression coverage.

**Study notes**
- Good map of expected backend API behavior, especially null semantics and active-state toggling.
- `audio_be_write` return-based frame accounting is key for understanding partial-write handling.
- Capture comparison tolerance (`100`) and threshold (`>=90%`) encode practical acceptance criteria for mixer/format variance.

