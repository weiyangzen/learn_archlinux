# Research: sources/input/libxkbcommon/test/server-state.c

Source group: `group-022751-746bd124261d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/test/server-state.c`

### Purpose
Comprehensive integration/ABI test for the newer server-side keyboard state APIs (`xkb_machine`, `xkb_events`, synthetic state updates) and their compatibility with legacy `xkb_state` behavior. It validates control toggles, latched/locked mods/layouts, layout out-of-range policy, key redirection, overlay behavior, shortcut tweaks, and modifier remapping.

### Important symbols and configuration
- `GOLDEN_TESTS_OUTPUTS "keymaps/"`: test asset base path for file-backed keymaps.
- Helper wrappers:
  - `xkb_state_update_enabled_controls(...)`: direct legacy-state synthetic control updates.
  - `xkb_machine_update_enabled_controls(...)`: machine-side synthetic control updates via `xkb_machine_process_synthetic`.
  - `xkb_machine_update_latched_locked(...)`: machine-side synthetic latched/locked mods/layout updates.
  - `update_key(...)`, `update_controls(...)`: run same scenarios via event pipeline (`xkb_machine_process_key` + `xkb_state_update_event`) or legacy direct state update.
- ABI compatibility harness (`test_state_update`):
  - Simulates “newer” structs with extra tail fields and checks:
    - too-small struct sizes -> `XKB_ERROR_ABI_INVALID_STRUCT_SIZE`
    - larger structs with zeroed unknown fields -> success
    - larger structs with unknown bits set -> `XKB_ERROR_ABI_FORWARD_COMPAT`
- Builder tweak APIs exercised:
  - `xkb_machine_builder_update_a11y_flags`
  - `xkb_machine_builder_update_shortcut_mods`
  - `xkb_machine_builder_remap_shortcut_layout`
  - `xkb_machine_builder_remap_mods`

### Dependencies
- Public libxkbcommon headers: core, names, keysyms, errors.
- Internal/private headers used by tests: `src/state-priv.h`, `src/keymap.h`, `src/keysym.h`.
- Test infrastructure utilities:
  - keymap compilers/loaders (`test_compile_rules`, `test_compile_file`, `test_compile_buffer`, `test_compile_rmlvo`)
  - event/key sequence assertions (`test_key_seq2`, `check_events`, `check_events_`, `assert_eq`)
  - evdev constants (`evdev-scancodes.h`, `EVDEV_OFFSET`)
- Relies on specific test keymaps, e.g. `keymaps/redirect-key-1.xkb`, `keymaps/overlays-v2-2.xkb`.

### Integration role
- Acts as a behavioral contract test between:
  - state machine input (`xkb_machine_process_key` / synthetic updates),
  - emitted event stream (`xkb_events`),
  - reconstructed client state (`xkb_state_update_event`),
  - and expected modifier/layout/LED/control outcomes.
- Verifies that machine-side APIs preserve legacy semantics where intended while adding server/event-driven capabilities.
- Guards ABI-forward/backward compatibility for state-update structs through explicit size and unknown-field tests.

### Risks and fragile areas
- High coupling to exact event ordering and component-change bitmasks; internal refactors can break tests without true behavioral regressions.
- Uses internal/private headers/macros, increasing brittleness against internal layout changes.
- Very large scenario matrix; maintenance cost is high and failures can be noisy/hard to localize.
- Some helpers note “no error handling” and rely on `assert`, so diagnosis is optimized for CI correctness, not graceful recovery.

### Study notes
- Good entry points:
  1. `test_state_update` for ABI contract logic.
  2. `test_sticky_keys` for a11y control semantics and latch/lock transitions.
  3. `test_shortcuts_tweak` and `test_modifiers_tweak` for complex remap interactions.
- Pattern to understand throughout: machine emits events -> apply to `xkb_state` -> compare serialized mods/layout/controls/LEDs and event payloads.
- `main()` is a clear checklist of supported behaviors and null-safe destructors (`*_unref(NULL)`, destroy NULL).

