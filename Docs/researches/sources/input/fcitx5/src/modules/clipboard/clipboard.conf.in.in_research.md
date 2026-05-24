# Research: sources/input/fcitx5/src/modules/clipboard/clipboard.conf.in.in

Source group: `group-022592-ab17dfa5c269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/modules/clipboard/CMakeLists.txt`
- **Purpose:** Defines the `clipboard` addon build, platform-conditional sources, install rules, and exported module interface.
- **Important symbols/config:** `add_fcitx5_addon(clipboard)`, `ENABLE_X11`, `WAYLAND_FOUND`, `fcitx5_export_module(Clipboard ...)`.
- **Dependencies:** Always links `Fcitx5::Core`; optionally links X11 (`Fcitx5::Module::XCB`, `XCB::XCB`) and Wayland (`Fcitx5::Module::Wayland`, WLR/Ext data-control libs, `Pthread::Pthread`).
- **Integration role:** Generates translated addon config (`clipboard.conf`) and installs both binary addon and config metadata so Fcitx can discover/load the module.
- **Risks:** Feature behavior differs by compile-time flags; missing Wayland/X11 deps silently reduces backend coverage.
- **Study notes:** Good entry point to understand runtime capability matrix and which backend files are active per build.

## FILE: `sources/input/fcitx5/src/modules/clipboard/clipboard.conf.in.in`
- **Purpose:** Addon manifest template consumed at build time.
- **Important symbols/config:** `Name=Clipboard`, `Library=libclipboard`, `OnDemand=False`, `Configurable=True`.
- **Dependencies:** Declares optional runtime deps on `xcb` and `wayland` plus required `core`.
- **Integration role:** Advertises module identity/version/type to Fcitx addon loader.
- **Risks:** Optional dependency declaration may not match actual compiled backend availability in misconfigured builds.
- **Study notes:** Useful for confirming load policy (`OnDemand=False` means eagerly available module).

## FILE: `sources/input/fcitx5/src/modules/clipboard/clipboard.cpp`
- **Purpose:** Main module implementation: history storage, UI candidate list, key handling, config reload, password-expiry logic, and backend connection callbacks.
- **Important symbols/config:** `ClipboardState`, `ClipboardCandidateWord`, `ClipboardSelectionStrip`, `trigger()`, `updateUI()`, `setPrimaryV2()/setClipboardV2()`, `refreshPasswordTimer()`, `shouldClearPassword()`.
- **Dependencies:** Fcitx core event/input APIs, config parser, UI candidate list APIs, `OrderedSet<ClipboardEntry>`, optional XCB/Wayland backend classes.
- **Integration role:** Central aggregator receiving clipboard updates from platform backends and exposing addon functions for other modules.
- **Risks:** Global (not per-input-context) clipboard state (`TODO: per ic`), history dedup is text-based only, active candidate mode filters many key events, password-clearing timing semantics rely on monotonic-time/event-loop behavior.
- **Study notes:** Key flow is `backend update -> set*Entry -> history_/primary_ -> trigger/updateUI -> candidate select commits text`.

## FILE: `sources/input/fcitx5/src/modules/clipboard/clipboard.h`
- **Purpose:** Public/internal class declarations for clipboard addon state, config schema, exported functions, and backend ownership.
- **Important symbols/config:** `ClipboardConfig` options (`TriggerKey`, `PastePrimaryKey`, `Number of entries`, password-related flags), `MAX_CLIPBOARD_SIZE`, `PASSWORD_MIME_TYPE`, exported addon functions/macros.
- **Dependencies:** Fcitx configuration framework, addon APIs, event loop, optional `xcb_public.h`/`wayland_public.h`.
- **Integration role:** Defines module contract used both by implementation and other addons via exported functions.
- **Risks:** `MAX_CLIPBOARD_SIZE` is global cap used by readers; tight bounds may truncate/drop large clipboard payloads; Android-conditional options can diverge behavior across targets.
- **Study notes:** Config schema here is the authoritative source for user-visible knobs and password-handling policy.

## FILE: `sources/input/fcitx5/src/modules/clipboard/clipboard_public.h`
- **Purpose:** Declares cross-addon callable API surface for clipboard module.
- **Important symbols/config:** `FCITX_ADDON_DECLARE_FUNCTION` declarations for `primary`, `clipboard`, `setPrimary`, `setClipboard`, `setPrimaryV2`, `setClipboardV2`.
- **Dependencies:** Fcitx addon ABI macros and `InputContext`.
- **Integration role:** Enables other modules/components to query and inject clipboard/primary data through addon manager dispatch.
- **Risks:** API is string-based and context-light; no explicit size/error channel in signatures.
- **Study notes:** `V2` variants carry password metadata; non-`V2` calls default to non-password entries.

## FILE: `sources/input/fcitx5/src/modules/clipboard/clipboardentry.h`
- **Purpose:** Defines clipboard entry model and hashing/equality semantics.
- **Important symbols/config:** `ClipboardEntry{text, passwordTimestamp}`, equality by `text` only, `clear()`, `std::hash<ClipboardEntry>`.
- **Dependencies:** STL containers/hash and Fcitx logging helper for debug output.
- **Integration role:** Core value object used by history set, password-expiry sweep, and deduplication.
- **Risks:** Equality/hash ignore timestamp, so distinct password metadata for same text collapses to one logical entry.
- **Study notes:** Design intentionally favors content-based dedup over full-struct identity.

## FILE: `sources/input/fcitx5/src/modules/clipboard/waylandclipboard.cpp`
- **Purpose:** Wayland backend implementation handling data-control offers, async FD reads, MIME/password detection, and seat/device lifecycle.
- **Important symbols/config:** `DataReaderThread`, `DataOffer<T>`, `DataDevice<T>`, `WaylandClipboard::refreshSeat()`, `PASSWORD_MIME_TYPE`, max-size enforcement.
- **Dependencies:** Wayland client/data-control wrappers (`ext` + `zwlr`), Fcitx event dispatcher/event loop, Unix FD utilities.
- **Integration role:** Converts Wayland selection/primary events into `Clipboard::set*V2` updates, preferring `ext-data-control` when both backends exist.
- **Risks:** Drops payloads over `MAX_CLIPBOARD_SIZE`, only accepts `text/plain` or UTF-8 MIME, timeout/offer invalidation can silently discard data, threaded IO adds lifecycle complexity.
- **Study notes:** Password detection is two-step: check password MIME hint (`secret`) then read real text payload; optional ignore policy comes from config.

## FILE: `sources/input/fcitx5/src/modules/clipboard/waylandclipboard.h`
- **Purpose:** Declares Wayland backend types for offers/devices/threaded reading and clipboard bridge object.
- **Important symbols/config:** `DataOfferInterface`, `DataOfferTask`, `DataReaderThread`, templated `DataOffer`/`DataDevice`, trait mapping for Ext vs Zwlr devices.
- **Dependencies:** Wayland protocol wrapper classes, Fcitx dispatcher/event abstractions, trackable object utilities.
- **Integration role:** Provides generic backend scaffolding shared across both Wayland data-control protocol families.
- **Risks:** Concurrency boundaries are explicit but delicate (`terminate_`, dispatcher attach/detach, task map ownership).
- **Study notes:** Header comments outline the intended flow clearly; good reference before reading `.cpp`.

## FILE: `sources/input/fcitx5/src/modules/clipboard/xcbclipboard.cpp`
- **Purpose:** X11/XCB backend implementation for PRIMARY/CLIPBOARD monitoring and conversion.
- **Important symbols/config:** `XcbClipboardData::request/checkMime/checkPassword/readData`, X atoms (`PRIMARY`, `CLIPBOARD`, `TARGETS`, `UTF8_STRING`, password MIME atom).
- **Dependencies:** `IXCBModule` addon calls (`atom`, `addSelection`, `convertSelection`), XCB atom types, clipboard core.
- **Integration role:** Listens to selection changes per X connection and forwards normalized text/password events to `Clipboard::set*V2`.
- **Risks:** Non-text targets ignored; password detection depends on atom presence and exact `"secret"` marker; async callback chain resets state aggressively on unexpected types.
- **Study notes:** Constructor proactively interns key atoms to avoid early-start race where atoms may not yet exist.

## FILE: `sources/input/fcitx5/src/modules/clipboard/xcbclipboard.h`
- **Purpose:** Declares XCB backend classes and mode/state management.
- **Important symbols/config:** `XcbClipboardMode`, `XcbClipboardData` async conversion pipeline, `XcbClipboard` connection-scoped owner with atom cache.
- **Dependencies:** XCB atom definitions and Fcitx handler-table callback ownership wrappers.
- **Integration role:** Encapsulates per-display X11 clipboard handling and exposes simple `setClipboard/setPrimary` bridge calls.
- **Risks:** Callback lifetime/order correctness is critical; mode-specific behavior differs for empty data (`PRIMARY` clears, `CLIPBOARD` ignores invalid data).
- **Study notes:** Separation between `XcbClipboard` (owner/integration) and `XcbClipboardData` (state machine) is clean and worth preserving in future changes.

