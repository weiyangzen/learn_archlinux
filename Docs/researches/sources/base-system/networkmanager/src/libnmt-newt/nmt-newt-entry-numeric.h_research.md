# Research: sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-entry-numeric.h

Source group: `group-004076-e450258a0c45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnmt-newt/README.md`
- **Purpose:** Defines `libnmt-newt` as a helper UI library built on top of `libnewt` + `libnm` for `nmtui`.
- **Important symbols/config:** None; high-level module statement only.
- **Dependencies/integration:** Frames this directory as a reusable UI layer consumed by `nmtui`.
- **Risks/study notes:** Minimal docs; implementation details must be learned from source files.

### `sources/base-system/networkmanager/src/libnmt-newt/meson.build`
- **Purpose:** Builds `libnmt_newt` as a static library.
- **Important symbols/config:** `static_library('nmt-newt', sources: ...)` with full widget/container source list.
- **Dependencies:** `libnm_dep`, `newt_dep`, `glib_dep`.
- **Integration role/risk:** Central build manifest; missing source/dependency entry here breaks compilation/linking.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-button-box.c`
- **Purpose:** Implements `NmtNewtButtonBox`, a container splitting children into `start` and `end` groups with horizontal/vertical layout.
- **Important symbols/config:** `NmtNewtButtonBoxPrivate` (`orientation`, `start_buttons`, `end_buttons`), property `orientation`, add/remove APIs, `size_request/size_allocate/get_components`.
- **Dependencies:** `NmtNewtContainer` base, `NmtNewtButton`, newt component arrays.
- **Integration/risk/study notes:** Used for dialog action rows; layout adds fixed inter-button spacing and a divider gap. Watch edge cases with invisible children and reverse iteration of end-group placement.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-button-box.h`
- **Purpose:** Public type/API for button box.
- **Important symbols/config:** `NmtNewtButtonBoxOrientation`, constructors, start/end add APIs.
- **Dependencies:** Includes `nmt-newt-grid.h` (inherits container chain).
- **Integration/risk:** Header defines external contract for button grouping/orientation semantics.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-button.c`
- **Purpose:** Implements clickable push button widget.
- **Important symbols/config:** `label` property, `clicked` signal, `build_component`, `activated`, size adjustment hacks for newt padding.
- **Dependencies:** `NmtNewtComponent`, newt button/label APIs, locale conversion utilities.
- **Integration/risk/study notes:** Core action widget; insensitive mode renders as label with disabled colors. Padding compensation is fragile if libnewt behavior changes.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-button.h`
- **Purpose:** Public API for button creation and label accessors.
- **Important symbols/config:** `nmt_newt_button_new`, `set/get_label`.
- **Dependencies:** `nmt-newt-component.h`.
- **Integration/risk:** Entry point for button usage across forms/popups/toggle subclasses.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-checkbox.c`
- **Purpose:** Implements checkbox widget with boolean active state.
- **Important symbols/config:** `label` + `active` properties, `CHECKBOX_ACTIVE`/`INACTIVE`, newt callback syncing UI->property.
- **Dependencies:** `NmtNewtComponent`, newt checkbox APIs, locale conversion.
- **Integration/risk/study notes:** Supports live updates both directions (property change and user toggle). Label stored locale-encoded internally; conversion correctness matters.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-checkbox.h`
- **Purpose:** Public API for checkbox widget.
- **Important symbols/config:** constructor and `set/get_active`.
- **Dependencies:** `nmt-newt-component.h`.
- **Integration/risk:** Used for boolean options in nmtui forms.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-component.c`
- **Purpose:** Abstract base for widgets wrapping a single `newtComponent`.
- **Important symbols/config:** private `co`, `own_component`, `sensitive`; properties `component` (read-only pointer), `sensitive`; vfunc `build_component`.
- **Dependencies:** `NmtNewtWidget`, `nmt-newt-hacks`, newt lifecycle APIs.
- **Integration/risk/study notes:** Fundamental realization/unrealization and focus behavior; ownership transfer via `get_components()` is subtle and critical to avoid double-destroy/leaks.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-component.h`
- **Purpose:** Declares abstract component class contract.
- **Important symbols/config:** `build_component` vfunc, `get_component`, `set/get_sensitive`.
- **Dependencies:** `nmt-newt-widget.h`, newt type.
- **Integration/risk:** Base interface all single-component widgets implement.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-container.c`
- **Purpose:** Abstract base for composite widgets managing child widgets.
- **Important symbols/config:** child array, `add/remove` virtual methods, child validity propagation, `get_children`.
- **Dependencies:** `NmtNewtWidget`, child signals (`needs-rebuild`, `notify::valid`).
- **Integration/risk/study notes:** Backbone for grid/form/stack/section/button-box. Correct signal hookup/unhook and ref management are key to stability.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-container.h`
- **Purpose:** Public abstract container interface.
- **Important symbols/config:** virtual `add/remove/child_validity_changed`, `nmt_newt_container_remove`, `get_children`.
- **Dependencies:** `nmt-newt-widget.h`.
- **Integration/risk:** Defines extension points container subclasses override.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-entry-numeric.c`
- **Purpose:** Numeric-only entry specialization of `NmtNewtEntry`.
- **Important symbols/config:** construct-only `minimum`, `maximum`, `optional`; internal filter/validator functions.
- **Dependencies:** `NmtNewtEntry`, `_nm_utils_ascii_str_to_int64`.
- **Integration/risk/study notes:** Enforces numeric ranges and optional emptiness; constructed default text set to `min` when empty unless optional semantics desired.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-entry-numeric.h`
- **Purpose:** Public API for numeric entry creation.
- **Important symbols/config:** `new` and `new_full` constructors.
- **Dependencies:** `nmt-newt-entry.h`.
- **Integration/risk:** Convenient strict input control for numeric fields.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-entry.c`
- **Purpose:** General text entry widget with optional filter and validator hooks.
- **Important symbols/config:** properties `text`, `width`, `flags`, `password`; flags `NOSCROLL/PASSWORD/NONEMPTY`; async text sync via `idle_update`.
- **Dependencies:** `NmtNewtComponent`, newt entry/filter APIs, locale conversion, cursor-position hacks.
- **Integration/risk/study notes:** Central input widget; delayed idle synchronization and cursor restore are nuanced. Validation drives container/form validity state.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-entry.h`
- **Purpose:** Entry public API/types.
- **Important symbols/config:** `NmtNewtEntryFilter`, `NmtNewtEntryValidator`, `NmtNewtEntryFlags`, text/width/filter/validator APIs.
- **Dependencies:** `nmt-newt-component.h`.
- **Integration/risk:** Defines extension points reused by numeric entry and callers.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-form.c`
- **Purpose:** Top-level dialog/form manager integrating newt event loop with GLib main loop.
- **Important symbols/config:** properties for title/fullscreen/geometry/padding; signal `quit`; content widget; global `form_stack` and stdin `keypress_source`.
- **Dependencies:** `NmtNewtContainer`, newt forms/windows, GLib `GSource`/main context, `nm_g_unix_fd_source_new`.
- **Integration/risk/study notes:** Core runtime orchestrator for nmtui dialogs, redraw/rebuild, focus, ESC quit. Complex lifecycle/refcount handling and stacked modal behavior are primary risk areas.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-form.h`
- **Purpose:** Public form API.
- **Important symbols/config:** constructors, `set_content`, `show`, `run_sync`, `quit`, `set_focus`, `quit` signal hook in class.
- **Dependencies:** `nmt-newt-container.h`.
- **Integration/risk:** Entry point for presenting any nmt-newt UI tree.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-grid.c`
- **Purpose:** General-purpose row/column container with sizing, anchoring, fill, and expand behavior.
- **Important symbols/config:** `NmtNewtGridChild`, per-row/col metrics arrays, `NmtNewtGridFlags`, add/move/set_flags.
- **Dependencies:** `NmtNewtContainer`, GArray/GPtrArray.
- **Integration/risk/study notes:** Main layout primitive for most composite widgets. Size allocation math and expand distribution directly affect UI geometry consistency.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-grid.h`
- **Purpose:** Grid public API and placement flags.
- **Important symbols/config:** `NmtNewtGridFlags` (`EXPAND`, `ANCHOR`, `FILL`), add/move/set_flags.
- **Dependencies:** `nmt-newt-container.h`.
- **Integration/risk:** Defines layout policy vocabulary reused across library.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-hacks.c`
- **Purpose:** Compatibility shims for older `newt` versions missing APIs.
- **Important symbols/config:** fallback implementations for `newtComponentGetSize/GetPosition` and `newtEntryGet/SetCursorPosition` by struct layout access.
- **Dependencies:** compile-time feature macros (`HAVE_*`), newt internal struct assumptions.
- **Integration/risk/study notes:** High fragility by design; relies on private ABI layout of old newt.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-hacks.h`
- **Purpose:** Declares conditional compatibility functions.
- **Important symbols/config:** prototypes behind `#ifndef HAVE_*`.
- **Dependencies:** `<newt.h>`.
- **Integration/risk:** Included by components/entries needing uniform API surface.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-label.c`
- **Purpose:** Single-line text label widget with style/highlight options.
- **Important symbols/config:** properties `text`, `style`, `highlight`; styles `NORMAL/PLAIN`; color set usage.
- **Dependencies:** `NmtNewtComponent`, locale utils, custom colorsets.
- **Integration/risk/study notes:** Used both for descriptive text and status/error highlighting. Rebuild on style changes; locale conversion on build.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-label.h`
- **Purpose:** Public label API and style enum.
- **Important symbols/config:** text/style/highlight accessors.
- **Dependencies:** `nmt-newt-component.h`.
- **Integration/risk:** Common lightweight display widget.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-listbox.c`
- **Purpose:** Single-selection list widget with optional scroll/border and key-backed entries.
- **Important symbols/config:** properties `height`, `flags`, `active`, `active-key`, `skip-null-keys`; entry/key arrays; selection callback.
- **Dependencies:** `NmtNewtComponent`, newt listbox APIs, locale utils.
- **Integration/risk/study notes:** Used for menus/popups/choice screens. Null-key skipping logic and active-index synchronization are subtle correctness points.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-listbox.h`
- **Purpose:** Public listbox API.
- **Important symbols/config:** `NmtNewtListboxFlags`, append/clear/select/get methods.
- **Dependencies:** `nmt-newt-component.h`.
- **Integration/risk:** Supports dynamic lists and keyed selection in higher widgets.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-popup.c`
- **Purpose:** Popup menu widget implemented as a button that launches a temporary form+listbox.
- **Important symbols/config:** `NmtNewtPopupEntry {label,id}`, properties `active` and `active-id`, overridden `activated`.
- **Dependencies:** inherits `NmtNewtButton`; uses `NmtNewtForm`, `NmtNewtListbox`, `nmt-newt-hacks` for positioning.
- **Integration/risk/study notes:** Bridges compact selector UX with modal chooser. Position math depends on newt rendering offsets; sensitive to terminal/UI geometry behavior.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-popup.h`
- **Purpose:** Public popup API and entry descriptor type.
- **Important symbols/config:** constructor from entry array, active index/id getters/setters.
- **Dependencies:** `nmt-newt-button.h`.
- **Integration/risk:** Used for enum-like selection controls.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-section.c`
- **Purpose:** Collapsible section container with header/body and optional left border glyph.
- **Important symbols/config:** properties `show-border`, `open`; internal border grid/labels; header/body setters.
- **Dependencies:** `NmtNewtContainer`, `NmtNewtGrid`, `NmtNewtLabel`, locale glyph conversion.
- **Integration/risk/study notes:** Useful for progressive disclosure UIs. Requires both header and body set before render; border rendering uses per-line labels to handle offscreen behavior.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-section.h`
- **Purpose:** Public API for collapsible sections.
- **Important symbols/config:** constructor plus header/body set/get.
- **Dependencies:** `nmt-newt-container.h`.
- **Integration/risk:** Caller must control `open` property (often via toggle binding).

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-separator.c`
- **Purpose:** Minimal spacer/placeholder widget implemented as a blank label.
- **Important symbols/config:** single constructor and `build_component` returning `" "`.
- **Dependencies:** `NmtNewtComponent`.
- **Integration/risk/study notes:** Layout utility in places where container spacing is absent.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-separator.h`
- **Purpose:** Public separator type/API.
- **Important symbols/config:** `nmt_newt_separator_new`.
- **Dependencies:** `nmt-newt-component.h`.
- **Integration/risk:** Low-risk helper widget.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-stack.c`
- **Purpose:** Container showing one active child page at a time.
- **Important symbols/config:** arrays of `children` + string `ids`; properties `active`, `active-id`; custom child validity behavior for active page only.
- **Dependencies:** `NmtNewtContainer`, child widgets.
- **Integration/risk/study notes:** Enables page switching/tab-like behavior; important that only active child drives size/valid state, except size-request pass touches all children for shared sizing effects.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-stack.h`
- **Purpose:** Public stack API.
- **Important symbols/config:** `add`, set/get active by index or ID.
- **Dependencies:** `nmt-newt-container.h`.
- **Integration/risk:** Higher-level flows can switch dynamic UI panes by stable IDs.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-textbox.c`
- **Purpose:** Multi-line text display widget with optional wrapping/scroll/background style.
- **Important symbols/config:** properties `text`, `flags`, `wrap-width`; flags `SCROLLABLE`, `SET_BACKGROUND`.
- **Dependencies:** `NmtNewtComponent`, newt textbox APIs, text width utility, locale conversion.
- **Integration/risk/study notes:** Used for explanatory or long text blocks. Height calculation appears simplified; verify behavior for multi-line non-wrapped content.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-textbox.h`
- **Purpose:** Public textbox API and flags.
- **Important symbols/config:** constructor + `set/get_text`.
- **Dependencies:** `nmt-newt-component.h`.
- **Integration/risk:** Display-only multiline component.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-toggle-button.c`
- **Purpose:** Two-state toggle widget implemented as button subclass with alternate labels.
- **Important symbols/config:** properties `on-label`, `off-label`, `active`; `activated` flips state.
- **Dependencies:** `NmtNewtButton`.
- **Integration/risk/study notes:** Useful for in-place expand/collapse or yes/no toggles; label property updates are side effects of active state transitions.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-toggle-button.h`
- **Purpose:** Public toggle button API.
- **Important symbols/config:** constructor plus active get/set.
- **Dependencies:** `nmt-newt-button.h`.
- **Integration/risk:** Common control for binding to boolean properties (e.g., section open/closed).

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-types.h`
- **Purpose:** Forward declarations of all core libnmt-newt types.
- **Important symbols/config:** typedef list for widget classes/components.
- **Dependencies:** `<newt.h>`.
- **Integration/risk/study notes:** Reduces include coupling; note trailing comment says `NMT_NEWT_COMPONENT_H` while file is `types.h` (minor doc inconsistency).

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-utils.c`
- **Purpose:** Library utility layer: init/teardown, logging integration, colors, locale conversion, dialogs, text-width, external editor helper.
- **Important symbols/config:** `nmt_newt_init/finished`, custom colorsets/env parsing (`NEWT_COLORS*`, `NMT_NEWT_COLORS*`), message/choice dialogs, `nmt_newt_edit_string`.
- **Dependencies:** newt runtime, GLib logging/spawn/UTF conversion, NM file/io helpers.
- **Integration/risk/study notes:** Critical runtime glue for nmtui startup and UX polish. External editor flow, env-driven color parsing, and log handler overrides are key operational points.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-utils.h`
- **Purpose:** Utility function declarations and custom colorset enum.
- **Important symbols/config:** init/finish, locale conversion, text width, dialogs, `edit_string`, `NmtNewtColorsets`.
- **Dependencies:** `<newt.h>`.
- **Integration/risk:** Shared support header used by many widget implementations.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-widget.c`
- **Purpose:** Abstract root widget class handling visibility, validity, parent chain, padding, realization lifecycle, activation, rebuild signaling.
- **Important symbols/config:** properties `parent`, `visible`, `valid`, `exit-on-activate`; signals `needs-rebuild`, `activated`; sizing APIs and form lookup.
- **Dependencies:** `GInitiallyUnowned`, `NmtNewtForm`, subclass vfuncs.
- **Integration/risk/study notes:** Architectural core of entire library. Signal propagation, realization ownership, and `exit-on-activate` behavior drive top-level form control flow.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt-widget.h`
- **Purpose:** Root widget class declaration and public/protected API.
- **Important symbols/config:** vfunc table, lifecycle/sizing/parent/visibility/activation/validity functions.
- **Dependencies:** `nmt-newt-types.h`.
- **Integration/risk:** Defines contract every widget/container/component relies on.

### `sources/base-system/networkmanager/src/libnmt-newt/nmt-newt.h`
- **Purpose:** Umbrella include for all public libnmt-newt widget and utility headers.
- **Important symbols/config:** aggregates button/entry/form/layout/utility headers.
- **Dependencies:** all module headers.
- **Integration/risk/study notes:** Main consumer-facing header for embedding libnmt-newt in `nmtui`-style code.

