# Research: sources/input/fcitx5/src/lib/fcitx/userinterfacemanager.cpp

Source group: `group-022568-448bc595a0c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/lib/fcitx/inputmethodentry.h`
- **Purpose:** Public model for one input method’s metadata (names, language, icon, label, addon owner, configurability, optional userdata).
- **Important symbols/config:** `InputMethodEntry`, `InputMethodEntryUserData`, fluent setters (`setNativeName`, `setIcon`, `setLabel`, `setConfigurable`), `isKeyboard()`.
- **Dependencies:** STL (`string`, `unique_ptr`), fcitx export/macros, PIMPL (`InputMethodEntryPrivate`).
- **Integration role:** Core descriptor used by `InputMethodManager` and `Instance` to select engines and UI presentation.
- **Risks/study notes:** Interface-level validation is minimal; inspect `.cpp` for `isKeyboard()` and field invariants.

## `sources/input/fcitx5/src/lib/fcitx/inputmethodgroup.cpp`
- **Purpose:** Implements group/item containers for ordered IM lists plus per-item layout and group default selection.
- **Important symbols/config:** `InputMethodGroupItem::setLayout`, `InputMethodGroup::setDefaultInputMethod`, `layoutFor`, static `emptyString`.
- **Dependencies:** `<algorithm>`, PIMPL helpers/macros, logging stream operator for `InputMethodGroupItem`.
- **Integration role:** Backing logic for profile load/save and runtime group switching.
- **Risks/study notes:** `setDefaultInputMethod` silently falls back (often to first/second item) when target invalid; verify behavior expectations in callers.

## `sources/input/fcitx5/src/lib/fcitx/inputmethodgroup.h`
- **Purpose:** Public API for input method groups and group items.
- **Important symbols/config:** `InputMethodGroupItem` (`name`, `layout`, `isKeyboard`), `InputMethodGroup` (`inputMethodList`, `defaultLayout`, `defaultInputMethod`).
- **Dependencies:** vector/string/log/macros/export headers.
- **Integration role:** Passed across `InputMethodManager`, config serialization, and UI/state logic.
- **Risks/study notes:** `isKeyboard()` declared but not implemented here; confirm implementation location and semantics.

## `sources/input/fcitx5/src/lib/fcitx/inputmethodmanager.cpp`
- **Purpose:** Central manager for IM entries and groups: load static/dynamic IMs, load profile, maintain group order/current group, save profile, emit group-change signals.
- **Important symbols/config:** `InputMethodManagerPrivate` (`groups_`, `entries_`, `groupOrder_`, `buildingGroup_`, `timestamp_`), `loadStaticEntries`, `loadDynamicEntries`, `loadConfig`, `buildDefaultGroup`, `setGroup`.
- **Dependencies:** Addon subsystem, config parser (`RawConfig`, `InputMethodConfig`), `StandardPaths`, `InputMethodEngine`.
- **Integration role:** Source of truth for `Instance` IM selection and group transitions.
- **Risks/study notes:**  
  - `refresh()` only adds new entries; removed/changed entries are not reconciled.  
  - `save()` iterates `groups_` (unordered map), so serialized group section order may vary (logical order preserved separately by `groupOrder`).  
  - `setGroupOrder`/assertions assume non-empty groups after build path.

## `sources/input/fcitx5/src/lib/fcitx/inputmethodmanager.h`
- **Purpose:** Public manager API/docs for IM/group lifecycle and signals.
- **Important symbols/config:** `load/reset/refresh/save`, group mutation APIs, `entry`, `foreachEntries`, signals (`CurrentGroup...`, `GroupAdded/Removed`).
- **Dependencies:** `ConnectableObject`, `InputMethodGroup`.
- **Integration role:** Primary control surface used by `Instance` and addons.
- **Risks/study notes:** `setGroupOrder` is intentionally restricted to default-group build callback and throws otherwise.

## `sources/input/fcitx5/src/lib/fcitx/inputpanel.cpp`
- **Purpose:** Runtime state container for per-input-context panel content (preedit, aux texts, candidate list, custom callbacks).
- **Important symbols/config:** `setClientPreedit` normalizes and forces cursor `0` on empty text; `reset`; `empty`; custom callbacks.
- **Dependencies:** `Text`, `CandidateList`, `InputContext`.
- **Integration role:** UI-facing buffer consumed through `UserInterfaceManager`.
- **Risks/study notes:** `reset()` clears callbacks too; callers must re-register custom panel behavior after resets if needed.

## `sources/input/fcitx5/src/lib/fcitx/inputpanel.h`
- **Purpose:** Public `InputPanel` API and callback contract.
- **Important symbols/config:** `CustomInputPanelCallback`, `setCustomInputPanelCallback`, `setCustomVirtualKeyboardCallback`.
- **Dependencies:** `candidatelist.h`, export headers.
- **Integration role:** Contract between IM/core and UI/client-side rendering paths.
- **Risks/study notes:** Callback path bypasses normal client-side-panel capability checks for main custom callback (per docs).

## `sources/input/fcitx5/src/lib/fcitx/instance.cpp`
- **Purpose:** Core runtime orchestrator: process lifecycle, event pipeline, key handling, IM activation/deactivation, group navigation, compose handling, autosave, UI update flow.
- **Important symbols/config:** `InstancePrivate`, `InputState`, `CheckInputMethodChanged`, large watcher registration in constructor, `inputMethod()` selection policy, `buildDefaultGroup()`, `reloadConfig()`.
- **Dependencies:** Nearly all core subsystems (`AddonManager`, `InputMethodManager`, `InputContextManager`, `UserInterfaceManager`, config/event utils), optional X11/XKB.
- **Integration role:** Glue layer coordinating addons, input contexts, IM engines, and frontend updates.
- **Risks/study notes:**  
  - High event-order complexity; reason tracking relies on RAII (`CheckInputMethodChanged`).  
  - `addonForInputMethod()` returns `entry->uniqueName()` (name suggests addon, implementation suggests possible mismatch).  
  - `AutoSaveMinInUsecs` numeric value is 60s while comment says 30 minutes (comment/code inconsistency).  
  - Strong use of assertions for state consistency in activation/deactivation paths.

## `sources/input/fcitx5/src/lib/fcitx/instance.h`
- **Purpose:** Public API surface for fcitx instance lifecycle, event posting/watching, IM operations, UI/compose/state controls.
- **Important symbols/config:** `EventWatcherPhase`, controller methods (`activate/deactivate/toggle/enumerate`), IM setters/getters, config/restart/update APIs.
- **Dependencies:** connectable/event/global config/text/input-event headers.
- **Integration role:** Main external interface for frontends/addons/embedding scenarios.
- **Risks/study notes:** Reserved event phases are internal; misuse prevented by runtime exception in `watchEvent`.

## `sources/input/fcitx5/src/lib/fcitx/instance_p.h`
- **Purpose:** Internal state declarations for `Instance`, per-IC `InputState`, argument parsing container, private caches/timers.
- **Important symbols/config:** `InputState` flags (`active_`, `localIM_`, group pending index, key-release tracking), xkb caches/state masks, periodic timers, signal members.
- **Dependencies:** event loop/dispatcher, handler tables, input method/user interface managers.
- **Integration role:** Shared internal contract for `instance.cpp`.
- **Risks/study notes:** Many mutable cross-callback fields assume single-threaded event-loop discipline.

## `sources/input/fcitx5/src/lib/fcitx/menu.cpp`
- **Purpose:** Simple `Menu` container managing `Action` children with update signal emission.
- **Important symbols/config:** `addAction`, `insertAction`, `removeAction`, auto-removal on `ObjectDestroyed`.
- **Dependencies:** `Element` tree behavior from base classes, `ScopedConnection`.
- **Integration role:** UI model component used by status/actions.
- **Risks/study notes:** No explicit duplicate-action guard; behavior depends on `Element` child handling.

## `sources/input/fcitx5/src/lib/fcitx/menu.h`
- **Purpose:** Public menu abstraction API.
- **Important symbols/config:** `Menu : Element`, `Update` signal.
- **Dependencies:** `action.h`, `element.h`.
- **Integration role:** Generic action list for frontend rendering.
- **Risks/study notes:** Multi-level menu support is discouraged by docs due to frontend limitations.

## `sources/input/fcitx5/src/lib/fcitx/misc_p.h`
- **Purpose:** Internal utility collection shared across modules (layout parsing, desktop detection, env/locale helpers, candidate helpers, hashing, etc.).
- **Important symbols/config:** `parseLayout`, `nthCandidateIgnorePlaceholder`, `getDesktopType`, `stripLanguage`, `isSingleModifier/isSingleKey`, `hasTwoKeyboardInCurrentGroup`.
- **Dependencies:** fcitx utils, candidate/inputmethod/instance headers.
- **Integration role:** Convenience helpers heavily used by `Instance` and related logic.
- **Risks/study notes:** `readFileContent` loop structure (`do { ... } while (0)`) reads only one chunk; looks like likely truncation bug for files >4096 bytes.

## `sources/input/fcitx5/src/lib/fcitx/statusarea.cpp`
- **Purpose:** Manages grouped status actions per input context (`Before/InputMethod/After`) and triggers UI updates.
- **Important symbols/config:** separator sentinel actions, `addAction`, `removeAction`, `clearGroup`, `actions(group)`.
- **Dependencies:** `Action`, `InputContext`, element child list.
- **Integration role:** Status strip model updated by IM activation and addons.
- **Risks/study notes:** `clear()` uses `removeAllChild()` then re-adds separators; review whether `actions_` bookkeeping/connections remain consistent for previously tracked actions.

## `sources/input/fcitx5/src/lib/fcitx/statusarea.h`
- **Purpose:** Public status-area API and group enum.
- **Important symbols/config:** `StatusGroup` and group-specific semantics (IM group auto-cleared before IM activate).
- **Dependencies:** `element.h`, export headers.
- **Integration role:** Frontends query grouped/all actions for rendering.
- **Risks/study notes:** Group semantics are contract-sensitive; IM engines should only use `InputMethod` group.

## `sources/input/fcitx5/src/lib/fcitx/surroundingtext.cpp`
- **Purpose:** Local cache for surrounding text with UTF-8-aware cursor/anchor and deletion helpers.
- **Important symbols/config:** validity flag, `setText` validation with `utf8::lengthValidated`, `selectedText`, `deleteText`.
- **Dependencies:** utf8 utility functions.
- **Integration role:** Supports IM operations that need context text edits around cursor.
- **Risks/study notes:** `deleteText` out-of-range path clears local text/cursor without explicitly invalidating state; verify intended semantics with protocol/client update flow.

## `sources/input/fcitx5/src/lib/fcitx/surroundingtext.h`
- **Purpose:** Public API for surrounding-text cache operations.
- **Important symbols/config:** `invalidate`, `setText`, `setCursor`, `deleteText`, logging operator.
- **Dependencies:** log/macros/export headers.
- **Integration role:** Exposed utility for IM/client integration points needing surrounding text.
- **Risks/study notes:** Cursor/anchor units are character offsets, not bytes; call sites must convert correctly.

## `sources/input/fcitx5/src/lib/fcitx/text.cpp`
- **Purpose:** Formatted text container as segments `(string, TextFormatFlags)` plus cursor byte offset.
- **Important symbols/config:** `append`, `toStringForCommit` (skips `DontCommit`), `normalize`, `splitByLine`.
- **Dependencies:** string utils and UTF-8 sanitization (`replaceInvalidInplace`).
- **Integration role:** Core representation used by input panel/preedit/aux display and commit filtering.
- **Risks/study notes:** Cursor is raw byte offset; operations that merge/drop segments preserve cursor numerically, so callers must ensure cursor remains meaningful.

## `sources/input/fcitx5/src/lib/fcitx/text.h`
- **Purpose:** Public `Text` API declaration.
- **Important symbols/config:** formatting-aware operations, `normalize`, `splitByLine`, cursor accessors.
- **Dependencies:** text-format flags/macros.
- **Integration role:** Shared UI text abstraction across core and addons/frontends.
- **Risks/study notes:** Distinguish `textLength()` (bytes across segments) vs user-perceived characters.

## `sources/input/fcitx5/src/lib/fcitx/userinterface.cpp`
- **Purpose:** Out-of-line virtual destructors for UI interface classes.
- **Important symbols/config:** `~UserInterface`, `~VirtualKeyboardUserInterface`.
- **Dependencies:** header only.
- **Integration role:** Ensures proper polymorphic destruction across addon boundaries.
- **Risks/study notes:** No behavioral logic here.

## `sources/input/fcitx5/src/lib/fcitx/userinterface.h`
- **Purpose:** Base addon interfaces for UI backends and virtual keyboard UI.
- **Important symbols/config:** `UserInterfaceComponent` enum, abstract methods `update/available/suspend/resume`, virtual keyboard visibility/show/hide.
- **Dependencies:** `AddonInstance`.
- **Integration role:** Contract implemented by UI addons selected by `UserInterfaceManager`.
- **Risks/study notes:** UI implementations must correctly advertise `uiType` and availability for manager selection.

## `sources/input/fcitx5/src/lib/fcitx/userinterfacemanager.cpp`
- **Purpose:** Selects active UI addon, batches component updates per input context, manages action registry (name/id), and virtual keyboard visibility state.
- **Important symbols/config:** `IdAllocator`, `updateList_/updateIndex_`, `updateDispatch`, `updateSingleComponent` specialization logic for InputPanel path selection.
- **Dependencies:** addon manager, instance events, input context/action/userinterface classes.
- **Integration role:** Main bridge between core state changes and concrete UI addon rendering.
- **Risks/study notes:**  
  - Component flush order per IC depends on unordered set iteration (non-deterministic order if multiple components pending).  
  - UI choice depends on priority sort and `isUserInterfaceValid` mode/type checks; tie-break is lexical descending (`lhs > rhs`).

## `sources/input/fcitx5/src/lib/fcitx/userinterfacemanager.h`
- **Purpose:** Public manager API for UI loading, action registration/lookup, deferred update/flush, and virtual keyboard controls.
- **Important symbols/config:** `load`, `update`, `flush`, `updateAvailability`, visibility APIs.
- **Dependencies:** addon manager, input panel/status area/userinterface headers.
- **Integration role:** Exposed control point used by `Instance` and potentially addons.
- **Risks/study notes:** Deferred `update()` requires explicit `flush()` path (usually driven by instance event loop).

