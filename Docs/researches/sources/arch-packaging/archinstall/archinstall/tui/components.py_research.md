# Research: sources/arch-packaging/archinstall/archinstall/tui/components.py

## Purpose
Implements the Textual-based interactive terminal UI framework used by archinstall flows. It defines reusable screens (single-select, multi-select, confirmation, input, table selection, loading), app lifecycle wiring, key bindings, translation refresh hooks, and async worker integration.

## Important symbols/config
- `_translate_bindings(source, target)`: Rewrites binding descriptions through `tr(...)` to support runtime language changes without double translation.
- `BaseScreen`: Common `escape` (cancel/skip) and `ctrl+c` (reset) behavior via `ResultType`.
- `LoadingScreen`: Shows spinner, optionally runs callback in background thread (`@work(thread=True)`), and dismisses with callback result.
- `OptionListScreen`: Single-selection menu using `_OptionList`; supports search filter, preview panel (`right`/`bottom`), and cursor positioning.
- `SelectListScreen`: Multi-selection menu using `_SelectionList`; supports toggle, confirm on enter, filtering, preview, and persistent selected items.
- `ConfirmationScreen` (marked deprecated): Button-based left/right confirmation UI with optional preview.
- `NotifyScreen`: One-button confirmation specialization.
- `InputInfoType`, `InputInfo`, `InputScreen`: Typed hint messages, validator-aware input submission, optional password mode, dynamic info callback.
- `_DataTable`, `TableSelectionScreen`: Table-backed single/multi selection. Expects each row item value to provide `table_data()` mapping; includes async loading path via `group_callback`.
- `InstanceRunnable` ABC: Contract for objects with async `run()`.
- `_AppInstance`: Global Textual app shell. Key bindings include `f1` help toggle and `ctrl+q` quit; applies/restores translation console font on mount/exit; runs main flow in worker and exits via global `tui` object.
- `TApp` and singleton `tui`: Entry and exit surface used by external code (`run`, `exit`, `translate_bindings`).
- CSS blocks: High-contrast terminal styling, borderless list modes, preview/header/footer visuals, focus and scrollbar behavior.

## Dependencies
- External UI/runtime: `textual` (`App`, `Screen`, widgets, `Binding`, `work`, worker cancellation).
- Internal domain: `archinstall.lib.log.debug`, `archinstall.lib.translationhandler.tr` and `translation_handler`, `MenuItem`/`MenuItemGroup`, `Result`/`ResultType`.
- Typing/data utilities: `dataclasses.replace`, `TypeVar`, `Literal`, `cast`, `override`.

## Integration role
- Core orchestration layer between installer business logic and terminal interaction.
- Consumes `MenuItemGroup` as normalized menu data model and returns typed `Result` objects to callers.
- Encapsulates async boundary: screens are shown through shared singleton app and worker methods.
- Provides localization-aware UX by translating bindings and applying translated console font changes.

## Risks
- Global singleton (`TApp.app`) introduces shared mutable state; concurrent/nested app use could conflict.
- Several methods access private Textual internals (`_bindings`, `_merged_bindings`), creating upgrade fragility.
- `TableSelectionScreen` assumes `item.value.table_data()` exists; missing method or incompatible values can fail at runtime.
- Selection/filter performance and focus synchronization can be sensitive with very large item sets.
- Deprecated `ConfirmationScreen` remains active in code path and may diverge from async-first design.
- Broad exception capture in `_run_worker` exits app with exception object; caller behavior must be consistent.

## Study notes
- Screen classes follow a consistent pattern: `compose` -> `on_mount` -> event callbacks -> `dismiss(Result(...))`.
- Preview rendering always checks optional `preview_action` and falls back to empty label.
- Filterable list screens rebuild options from `MenuItemGroup` rather than mutating source list directly.
- `LoadingScreen` uses `call_from_thread` correctly to bridge thread worker and Textual event loop.
