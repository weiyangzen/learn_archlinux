# Research: sources/input/libxkbcommon/changes/api/+out-of-range-group-policy.feature.md

Source group: `group-022720-824bece569b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/changes/api/+controls-actions.feature.md`
- **Purpose:** Makes `SetControls()` and `LockControls()` actions actually take effect.
- **Important symbols/config:** `xkb_keyboard_control_flags` defines which controls are supported.
- **Dependencies:** Depends on control-flag support in state/machine processing.
- **Integration role:** Enables action-driven control changes during key handling.
- **Risks/study notes:** Only partial control coverage; verify behavior per-flag instead of assuming full XKB control parity.

### `sources/input/libxkbcommon/changes/api/+explicit-values.feature.md`
- **Purpose:** Adds explicit-value serialization mode for debugging/inspection.
- **Important symbols/config:** `XKB_KEYMAP_SERIALIZE_EXPLICIT` in `xkb_keymap_serialize_flags`.
- **Dependencies:** Affects keymap text serialization path.
- **Integration role:** Useful for deterministic dumps and diagnostics tooling.
- **Risks/study notes:** Likely larger/noisier output; confirm consumers tolerate explicitized output.

### `sources/input/libxkbcommon/changes/api/+initialize-derived-state.bugfix.md`
- **Purpose:** Fixes LED state initialization in specific activation scenarios.
- **Important symbols/config:** Derived LED state when effective group is `1` or when controls activate LEDs.
- **Dependencies:** State initialization and LED derivation logic.
- **Integration role:** Prevents incorrect initial LED indicators in edge configurations.
- **Risks/study notes:** Rare in standard `xkeyboard-config`; still important for custom layouts/control setups.

### `sources/input/libxkbcommon/changes/api/+key-repetition.feature.md`
- **Purpose:** Introduces explicit repeated-key direction handling.
- **Important symbols/config:** `XKB_KEY_REPEATED` added to `xkb_key_direction`.
- **Dependencies:** Compositor/server key repeat pipeline.
- **Integration role:** Lets callers represent hardware press/release vs compositor-managed repeats correctly.
- **Risks/study notes:** Existing switch logic on `xkb_key_direction` must be audited for new enum value.

### `sources/input/libxkbcommon/changes/api/+new-keysyms.feature.md`
- **Purpose:** Syncs keysyms with newer `xorgproto` and updates canonical naming.
- **Important symbols/config:** New keysyms (`dead_apostrophe`, `SSHARP`, `XF86...` set); canonical name changed to `ISO_Group_Shift` (from `Mode_switch`).
- **Dependencies:** Upstream `xorgproto` merges (`109`, `110`, `112`).
- **Integration role:** Expands symbol coverage and aligns naming with modern XKB semantics.
- **Risks/study notes:** Name canonicalization can affect string-based lookup/serialization expectations.

### `sources/input/libxkbcommon/changes/api/+out-of-range-group-policy.feature.md`
- **Purpose:** Makes out-of-range layout handling configurable.
- **Important symbols/config:** `xkb_state_update::layout_policy`, `xkb_layout_policy_update`, `xkb_layout_out_of_range_policy` with `WRAP` (default), `CLAMP`, `REDIRECT`.
- **Dependencies:** State update/event processing that computes effective layout.
- **Integration role:** Gives server/app policy control for invalid layout indices.
- **Risks/study notes:** Behavior changes are policy-sensitive; verify compatibility with legacy wrap assumptions.

### `sources/input/libxkbcommon/changes/api/+phone-keysyms-utf.feature.md`
- **Purpose:** Adds UTF translations for `XF86Numeric[0-9]`.
- **Important symbols/config:** Keysym-to-UTF mapping table coverage expanded.
- **Dependencies:** UTF conversion helpers and keysym database.
- **Integration role:** Improves text/input interpretation for phone-style numeric keys.
- **Risks/study notes:** Confirm reverse/forward conversion expectations where numeric keysyms were previously unmapped.

### `sources/input/libxkbcommon/changes/api/+reject-unsupported-flags.bugfix.md`
- **Purpose:** Ensures constructors reject unsupported flags instead of accepting silently.
- **Important symbols/config:** Affected APIs: `xkb_context_new()`, `xkb_rmlvo_builder_new()`, `xkb_compose_state_new()`, `rxkb_context_new()`.
- **Dependencies:** Argument validation/error-reporting paths.
- **Integration role:** Hardens API contracts and fail-fast behavior.
- **Risks/study notes:** Callers relying on permissive behavior may now fail at init; audit flag usage.

### `sources/input/libxkbcommon/changes/api/+rename-long-keys.breaking.md`
- **Purpose:** Renames serialized keys/aliases longer than 4 chars for X11 compatibility.
- **Important symbols/config:** Applies when serializing with `XKB_KEYMAP_FORMAT_TEXT_V1`.
- **Dependencies:** Keymap serializer and X11 naming constraints.
- **Integration role:** Improves interoperability with X11 ecosystem tools/parsers.
- **Risks/study notes:** Breaking for consumers expecting previous long names in serialized output.

### `sources/input/libxkbcommon/changes/api/+state-controls.feature.md`
- **Purpose:** Adds explicit keyboard-control state APIs.
- **Important symbols/config:** `xkb_keyboard_control_flags`, `xkb_state_update_synthetic()`, `xkb_state_serialize_enabled_controls()`, `XKB_STATE_CONTROLS`.
- **Dependencies:** State component tracking and synthetic updates.
- **Integration role:** Enables control toggles/serialization as first-class state components.
- **Risks/study notes:** Control-state transitions now observable; ensure event/state diff logic handles `XKB_STATE_CONTROLS`.

### `sources/input/libxkbcommon/changes/api/+state-event-api.feature.md`
- **Purpose:** Introduces server-focused machine/event API for atomic event sequences.
- **Important symbols/config:** New `xkb_machine`, `xkb_machine_builder`, `xkb_events`, `xkb_event`, related flags, and `xkb_state_update_event()`.
- **Dependencies:** Full server-side key processing stack; key actions handling.
- **Integration role:** Recommended API for server apps (e.g., Wayland servers) needing action/event generation beyond component diffs.
- **Risks/study notes:** Major API surface addition; migration needed from plain `xkb_state` flows to benefit from full feature set.

### `sources/input/libxkbcommon/changes/api/+test-feature-availability.feature.md`
- **Purpose:** Adds runtime feature probing for dynamically linked environments.
- **Important symbols/config:** `xkb_feature_supported()`, `enum xkb_feature`, header `xkbcommon-features.h`.
- **Dependencies:** Versioned feature registry in library ABI.
- **Integration role:** Allows capability checks before using newer enums/values.
- **Risks/study notes:** Current scope is limited (enumerations/values only); callers still need fallback paths.

### `sources/input/libxkbcommon/changes/api/+xkb_state_match.breaking.md`
- **Purpose:** Tightens validation for mod-active matching APIs.
- **Important symbols/config:** `xkb_state_mod_names_are_active()` and `xkb_state_mod_indices_are_active()` now reject invalid `xkb_state_match` flags.
- **Dependencies:** Match-flag validation logic.
- **Integration role:** Prevents undefined/ambiguous matching behavior.
- **Risks/study notes:** Breaking for callers passing accidental/legacy invalid combinations.

### `sources/input/libxkbcommon/changes/api/+xkb_state_new_with_mode.feature.md`
- **Purpose:** Adds mode-specific state construction with memory/safety benefits.
- **Important symbols/config:** `xkb_state_new_with_mode()`, `xkb_state_mode`.
- **Dependencies:** Split server/client API invariants in state internals.
- **Integration role:** Prevents server/client API mixing and reduces footprint.
- **Risks/study notes:** Integration must choose correct mode up front; mode mismatch may block previously permissive usage.

### `sources/input/libxkbcommon/changes/api/.gitignore`
- **Purpose:** No substantive content in provided view.
- **Important symbols/config:** None shown.
- **Dependencies:** N/A.
- **Integration role:** Likely housekeeping only.
- **Risks/study notes:** No research signal from this file excerpt.

### `sources/input/libxkbcommon/changes/api/124.feature.md`
- **Purpose:** Adds full keyboard overlay support.
- **Important symbols/config:** v1 format supports up to 2 disjoint overlays; v2 supports up to 8 overlappable overlays; includes related control flags.
- **Dependencies:** Requires `xkb_machine` API.
- **Integration role:** Enables advanced layered key behavior and overlay controls in server processing.
- **Risks/study notes:** Format-dependent limits are critical; v1/v2 behavior differs materially.

### `sources/input/libxkbcommon/changes/api/145.feature.md`
- **Purpose:** Adds `RedirectKey()` action support.
- **Important symbols/config:** `redirect-key-action` support path.
- **Dependencies:** Full support requires `xkb_machine` API.
- **Integration role:** Enables key-action remapping/redirection semantics in event processing.
- **Risks/study notes:** Partial support if not using machine API; document behavior by API path.

### `sources/input/libxkbcommon/changes/api/596.feature.md`
- **Purpose:** Adds sticky keys accessibility support.
- **Important symbols/config:** `XKB_KEYBOARD_CONTROL_A11Y_STICKY_KEYS`.
- **Dependencies:** Keyboard controls/state toggling infrastructure.
- **Integration role:** Accessibility feature integrated into control model.
- **Risks/study notes:** Accessibility semantics often interact with modifier logic; verify with shortcut and remap features.

### `sources/input/libxkbcommon/changes/api/753.feature.md`
- **Purpose:** Adds shortcut-layout remapping based on active modifiers.
- **Important symbols/config:** `xkb_machine_builder_update_shortcut_mods()`, `xkb_machine_builder_remap_shortcut_layout()`, modifier watch mask, source→target layout mapping.
- **Dependencies:** `xkb_machine_builder` pipeline and effective modifier tracking.
- **Integration role:** Supports layout-independent shortcuts and cross-layout shortcut consistency.
- **Risks/study notes:** Policy can override user expectations of active layout; test overlapping mappings and partial-mask triggers.

### `sources/input/libxkbcommon/changes/api/914.feature.md`
- **Purpose:** Adds modifier-combo remapping for compatibility.
- **Important symbols/config:** `xkb_machine_builder_remap_mods()` (example: `Control+Alt` -> `LevelThree`/`AltGr`).
- **Dependencies:** Modifier interpretation in machine builder.
- **Integration role:** Bridges platform-specific modifier conventions.
- **Risks/study notes:** Can conflict with native shortcut semantics; validate platform profile defaults carefully.

### `sources/input/libxkbcommon/changes/api/925.feature.md`
- **Purpose:** Adds lazy keymap key iterator API.
- **Important symbols/config:** `xkb_keymap_key_iterator_flags`, `xkb_keymap_key_iterator_new()`, `..._destroy()`, `..._next()`.
- **Dependencies:** Keymap traversal internals.
- **Integration role:** Replaces/augments `xkb_keymap_key_for_each()` when early exit/order control is needed.
- **Risks/study notes:** Iterator lifecycle management required; verify ordering flags in consumers relying on traversal determinism.

### `sources/input/libxkbcommon/changes/api/982.breaking.md`
- **Purpose:** Changes parser default to lenient mode for forward compatibility.
- **Important symbols/config:** Strict behavior now opt-in via `XKB_KEYMAP_COMPILE_STRICT_MODE`.
- **Dependencies:** Keymap parser/compile flags behavior.
- **Integration role:** Improves tolerance to newer keymap syntax (notably v2 evolution).
- **Risks/study notes:** Silent acceptance risk increases; strict mode should be used in validation/testing pipelines.

### `sources/input/libxkbcommon/changes/api/982.feature.md`
- **Purpose:** Introduces compile flag for strict parsing.
- **Important symbols/config:** `XKB_KEYMAP_COMPILE_STRICT_MODE` in `xkb_keymap_compile_flags`.
- **Dependencies:** Parser flag dispatch.
- **Integration role:** Enables opt-in hard validation where needed.
- **Risks/study notes:** Must be explicitly set after lenient-default change; otherwise behavior differs from older releases.

### `sources/input/libxkbcommon/changes/api/993.feature.md`
- **Purpose:** Adds UTF-to-keysym conversion API.
- **Important symbols/config:** `xkb_utf8_to_keysym()` as inverse of `xkb_keysym_to_utf8()`.
- **Dependencies:** Keysym/UTF conversion tables and normalization rules.
- **Integration role:** Completes round-trip conversion toolkit for text/input processing.
- **Risks/study notes:** “Inverse” may not be perfectly bijective for all Unicode/codepoint cases; test ambiguous mappings.

