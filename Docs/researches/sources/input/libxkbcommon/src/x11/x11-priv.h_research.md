# Research: sources/input/libxkbcommon/src/x11/x11-priv.h

Source group: `group-022743-00ac0e1e74d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/src/x11/keymap.c`

- **Purpose**
  - Builds an internal `struct xkb_keymap` from X11/XKB wire data for one device.
  - Orchestrates a multi-request fetch (`GetMap`, `GetIndicatorMap`, `GetCompatMap`, `GetNames`, `GetControls`) and decodes replies into libxkbcommon structures.

- **Important symbols/configuration**
  - Validation/error macros: `FAIL_UNLESS`, `FAIL_IF_BAD_REPLY`, `ALLOC_OR_FAIL`.
  - Required protocol masks: `get_map_required_components`, `get_names_wanted`, `get_names_required`.
  - Translation helpers: `translate_mods`, `translate_controls_mask`, `translate_action`.
  - Core loaders: `get_types`, `get_sym_maps`, `get_actions`, `get_vmods`, `get_explicits`, `get_modmaps`, `get_vmodmaps`, `get_indicators`, `get_sym_interprets`, name loaders.
  - Entry point: `xkb_x11_keymap_new_from_device(...)`.

- **Dependencies**
  - XCB XKB protocol (`<xcb/xkb.h>`) and many `xcb_xkb_*` iterators/unpack helpers.
  - Internal model/API from `keymap.h`, atom conversion via `x11_atom_interner` from `util.c`.
  - Keysym utilities (`xkb_keysym_to_upper`) and atom interners (`xkb_atom_intern`).

- **Integration role**
  - Main X11-to-libxkbcommon bridge for keymap materialization.
  - Produces data consumed by state handling (`state.c`) and higher-level key processing.

- **Risks / sharp edges**
  - Heavy trust-boundary parsing from server data; many bounds checks exist, but any missing check would be high-impact.
  - Action decoding is complex and version-sensitive; includes explicit workaround note for historical Xorg vmod swap bug in redirect actions.
  - Partial-failure cleanup relies on reply discard sequencing; fragile if request ordering changes.
  - Device-id range here is `0..127`, while `state.c` allows `0..255` (potential inconsistency to track).

- **Study notes**
  - Read top-down by pipeline: `xkb_x11_keymap_new_from_device` -> `get_map` family -> names/controls.
  - Focus first on `translate_action` and invariants (`FAIL_UNLESS`) to understand behavioral correctness.
  - Map each decoded field to `struct xkb_keymap` members to see how wire protocol shapes runtime behavior.

---

## FILE: `sources/input/libxkbcommon/src/x11/state.c`

- **Purpose**
  - Creates and initializes `struct xkb_state` for an X11 device using current server controls and current modifier/group state.

- **Important symbols/configuration**
  - `update_initial_state(...)`: fetches `GetState`, applies controls through `xkb_state_update_synthetic`, then applies masks via `xkb_state_update_mask`.
  - `get_controls(...)`: fetches enabled controls and converts via `translate_controls_mask`.
  - Public constructor: `xkb_x11_state_new_from_device(...)`.
  - Local error macro: `FAIL_IF_BAD_REPLY`.

- **Dependencies**
  - Uses `translate_controls_mask` declared in `x11-priv.h` and implemented in `keymap.c`.
  - Depends on core state APIs (`xkb_state_new`, `xkb_state_update_*`) and XCB XKB control/state replies.

- **Integration role**
  - Runtime-state counterpart to keymap loading: keymap defines structure, this file seeds live state from server snapshot.

- **Risks / sharp edges**
  - `update_initial_state` returns early on synthetic update failure without freeing `reply` (local leak risk on that path).
  - Device-id validity differs from keymap constructor (`0..255` vs `0..127`).
  - Accessibility translation is marked TODO/disabled (`#if 0`), so some XKB a11y semantics may be intentionally unmodeled.

- **Study notes**
  - Verify state semantics by comparing `enabledControls` handling and mask fields (`base/latched/locked` mods/groups) with XKB protocol docs.
  - Track leak/error paths in `update_initial_state` during review or tests.

---

## FILE: `sources/input/libxkbcommon/src/x11/util.c`

- **Purpose**
  - Utility layer for X11/XKB setup and atom-name interning/caching used by keymap name resolution.

- **Important symbols/configuration**
  - `xkb_x11_setup_xkb_extension(...)`: checks XKB extension presence and negotiates protocol version.
  - `xkb_x11_get_core_keyboard_device_id(...)`: retrieves core keyboard device id.
  - Atom cache: `struct x11_atom_cache` stored in `ctx->x11_atom_cache`, reset on connection change.
  - Interner workflow: `x11_atom_interner_init`, `x11_atom_interner_adopt_atom`, `x11_atom_interner_get_escaped_atom_name`, `x11_atom_interner_round_trip`.

- **Dependencies**
  - XCB extension queries (`xcb_get_extension_data`, `xcb_xkb_use_extension`, `xcb_get_atom_name`).
  - libxkbcommon atom and map-name helpers (`xkb_atom_intern`, `XkbEscapeMapName`).
  - Internal context field `ctx->x11_atom_cache`.

- **Integration role**
  - Supports `keymap.c` by batching atom lookups and avoiding repeated round trips.
  - Provides initial XKB extension setup expected before using X11-specific APIs.

- **Risks / sharp edges**
  - Fixed-size interner arrays (`pending[128]`, `copies[128]`, `escaped[4]`) rely on bounded call patterns.
  - Cache is connection-scoped heuristic (safe reset on conn change), but capacity-limited (`256` entries).
  - Several setup errors intentionally return `0` without logging in this file (commented logging), reducing observability unless caller logs.

- **Study notes**
  - Understand deferred-write semantics: `adopt_atom`/`get_escaped_atom_name` schedule work, `round_trip` commits outputs.
  - Useful to trace one keymap load to see how pending/copies/escaped queues are consumed.

---

## FILE: `sources/input/libxkbcommon/src/x11/x11-priv.h`

- **Purpose**
  - Private X11 integration header exposing shared internals across X11 source files.

- **Important symbols/configuration**
  - Defines `struct x11_atom_interner` queue/copy/escaped bookkeeping and `had_error`.
  - Declares atom interner API and `translate_controls_mask(uint32_t wire)`.

- **Dependencies**
  - Includes XCB XKB types (`<xcb/xkb.h>`), internal keymap types (`keymap.h`), and public X11 API header (`xkbcommon-x11.h`).

- **Integration role**
  - Contracts between `keymap.c`, `state.c`, and `util.c`: atom-name resolution and control-mask translation.

- **Risks / sharp edges**
  - API assumes callers will flush via `x11_atom_interner_round_trip`; missing flush would leave unresolved outputs.
  - Fixed queue sizes are part of implicit contract and enforced by runtime behavior/asserts.

- **Study notes**
  - Treat this as the minimal map of X11-private coupling points in this directory.
  - Good starting point before deep-diving implementation files.

