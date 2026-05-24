# Research: sources/input/xkeyboard-config/changes/misc/+evdev-keycodes.features.md

Source group: `group-022801-4750bec221cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/changes/misc/+evdev-keycodes.features.md`

### Purpose
Documents newly added `evdev` keycodes in xkeyboard-config change notes, aligning keyboard keycode definitions with newer Linux kernel input codes.

### Important symbols / configuration
- New internal keycode identifiers:
  - `<I602>` → `KEY_EPRIVACY_SCREEN_ON` (Linux 6.18)
  - `<I603>` → `KEY_EPRIVACY_SCREEN_OFF` (Linux 6.18)
  - `<I604>` → `KEY_ACTION_ON_SELECTION` (Linux 7.0)
  - `<I605>` → `KEY_CONTEXTUAL_INSERT` (Linux 7.0)
  - `<I606>` → `KEY_CONTEXTUAL_QUERY` (Linux 7.0)

### Dependencies
- Linux kernel input header namespace (`KEY_*` constants), specifically versions 6.18 and 7.0 for these additions.
- xkeyboard-config `evdev` keycode tables (implied by note).

### Integration role
This is a release/change tracking artifact that signals upstream/input-stack alignment. It provides the keycode layer prerequisite for later symbol mapping and user-visible key behavior.

### Risks
- Kernel/userspace version skew: systems without these kernel definitions may not emit these events.
- Partial adoption risk: keycodes added without symbol/action mapping can leave keys non-functional at higher layers.

### Study notes
- Treat this as keycode-layer enablement only; validate corresponding symbols/actions in related change notes (see next file).


## FILE: `sources/input/xkeyboard-config/changes/misc/+evdev-symbols.feature.md`

### Purpose
Records `inet` symbol mappings for newly introduced keysyms, enabling user-space symbolic handling of the new evdev keys.

### Important symbols / configuration
Added mappings for:
- `XF86ElectronicPrivacyScreenOn`
- `XF86ElectronicPrivacyScreenOff`
- `XF86ActionOnSelection`
- `XF86ContextualInsert`
- `XF86ContextualQuery`

References upstream protocol work:
- `xorgproto` MR 109
- `xorgproto` MR 112

### Dependencies
- Availability of these keysyms in `xorgproto` (explicitly linked MRs).
- Prior keycode definitions/events from evdev layer for end-to-end functionality.

### Integration role
Bridges kernel/input key events to X keyboard symbol semantics (`inet`), completing the next layer above raw keycodes for desktop/environment consumers.

### Risks
- Protocol mismatch risk if xkeyboard-config ships before required `xorgproto` versions.
- Desktop/tooling may still need explicit bindings to make new symbols actionable.

### Study notes
- Verify packaging/build dependency minimums for `xorgproto` include MR 109/112 content.
- Cross-check symbol names against any compositor/DE shortcut handling expectations.


## FILE: `sources/input/xkeyboard-config/changes/misc/.gitignore`

### Purpose
Repository ignore configuration file for this subdirectory.

### Important symbols / configuration
- Empty file (no ignore patterns defined in provided content).

### Dependencies
- None visible from current content.

### Integration role
Currently neutral; does not alter ignore behavior for this directory unless populated elsewhere/history.

### Risks
- If generated artifacts are expected here, absence of patterns may allow accidental tracking.

### Study notes
- Confirm whether emptiness is intentional placeholder or missing cleanup policy for this changes directory.

