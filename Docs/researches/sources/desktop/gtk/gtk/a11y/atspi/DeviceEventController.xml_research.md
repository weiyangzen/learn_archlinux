# Research: sources/desktop/gtk/gtk/a11y/atspi/DeviceEventController.xml

Source group: `group-010567-6151583e7085`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/a11y/atspi/Accessibility.xml`
- **Purpose:** Aggregator spec that XIncludes core ATSPI interface XMLs into one combined specification.
- **Important symbols/config:** `<xi:include ...>` list defines canonical merge set and order.
- **Dependencies:** XML XInclude support; referenced sibling XML files.
- **Integration role:** Likely used as a “bundle view” of interfaces for tooling/docs.
- **Risks:** `Event.xml` and `Socket.xml` are not included here, while they exist in the directory/build list; potential split-brain between “aggregate spec” and generated artifacts.
- **Study notes:** Confirm whether this file is consumed in build/runtime or only for spec convenience.

## `sources/desktop/gtk/gtk/a11y/atspi/Accessible.xml`
- **Purpose:** Defines base `org.a11y.atspi.Accessible` interface (identity, hierarchy, role/state, attributes, interfaces).
- **Important symbols/config:** Properties `Name`, `Description`, `Parent`, `ChildCount`, `Locale`, `AccessibleId`, `HelpText`; methods like `GetChildren`, `GetRole`, `GetState`, `GetInterfaces`.
- **Dependencies:** D-Bus signature types, ATSPI role/state enums, Qt DBus type annotations (`QSpiObjectReference`, etc.).
- **Integration role:** Foundational interface all assistive-tree objects depend on.
- **Risks:** Extensive tuple/array signatures make marshaling errors easy; version drift in role/state enums can break clients.
- **Study notes:** Track how `AccessibleId`/attributes are populated by GTK widgets and consumed by AT clients.

## `sources/desktop/gtk/gtk/a11y/atspi/Action.xml`
- **Purpose:** Exposes invokable actions on accessible objects.
- **Important symbols/config:** `NActions`; `GetDescription/GetName/GetLocalizedName/GetKeyBinding/GetActions`; `DoAction(index) -> bool`.
- **Dependencies:** Action index semantics shared with toolkit implementation.
- **Integration role:** Enables screen readers/AT automation to trigger UI actions.
- **Risks:** Index-based API is brittle if action ordering changes.
- **Study notes:** Verify stable action ordering guarantees in producer implementation.

## `sources/desktop/gtk/gtk/a11y/atspi/Application.xml`
- **Purpose:** Application-level metadata and event listener registration.
- **Important symbols/config:** `ToolkitName`, `Version`, `AtspiVersion`, readwrite `Id`; `GetLocale(lctype)`; `RegisterEventListener`/`DeregisterEventListener`.
- **Dependencies:** Locale category constants (`lctype`), ATSPI event naming conventions.
- **Integration role:** Entry point for app identity and listener management.
- **Risks:** Listener registration by string event names is typo-prone and weakly typed.
- **Study notes:** Check mapping between event strings here and signal namespaces in `Event.xml`.

## `sources/desktop/gtk/gtk/a11y/atspi/Cache.xml`
- **Purpose:** Bulk cache transport plus add/remove incremental signals.
- **Important symbols/config:** `GetItems` returning complex tuple array `a((so)(so)(so)iiassusau)`; signals `AddAccessible`, `RemoveAccessible`.
- **Dependencies:** Shared struct layout contract (`QSpiAccessibleCacheItem`) across producer/consumer.
- **Integration role:** Performance path to avoid round-tripping each accessible property.
- **Risks:** Opaque tuple schema is fragile; any field-order mismatch causes hard-to-debug decoding failures.
- **Study notes:** Map tuple fields to semantic names in generated headers or docs.

## `sources/desktop/gtk/gtk/a11y/atspi/Collection.xml`
- **Purpose:** Query/search interface over accessibility subtree/object sets.
- **Important symbols/config:** `GetMatches`, `GetMatchesTo`, `GetMatchesFrom`, `GetActiveDescendant`; `QSpiMatchRule` tuple `(auuasuauusub)`.
- **Dependencies:** Match-rule and sort/tree enums, object reference serialization.
- **Integration role:** Enables efficient filtering/navigation for AT clients.
- **Risks:** Several boolean/int flags with similar signatures increase call-site misuse risk.
- **Study notes:** Build a parameter matrix (sort/tree/scope/traverse/count) to avoid semantic confusion.

## `sources/desktop/gtk/gtk/a11y/atspi/Component.xml`
- **Purpose:** Geometry, hit-testing, z-layer, focus, scrolling, and optional reposition/resize.
- **Important symbols/config:** `Contains`, `GetAccessibleAtPoint`, `GetExtents`, `GrabFocus`, `SetExtents/SetPosition/SetSize`, `ScrollTo/ScrollToPoint`.
- **Dependencies:** Coordinate-space enum (`coord_type`), scroll type enum, rectangle type (`QSpiRect`).
- **Integration role:** Spatial operations used by magnifiers and navigation tools.
- **Risks:** Mixed coordinate spaces and mutable geometry operations can produce inconsistent behavior across toolkits/compositors.
- **Study notes:** Verify which mutating methods are actually supported by GTK-backed accessibles.

## `sources/desktop/gtk/gtk/a11y/atspi/DeviceEventController.xml`
- **Purpose:** Global input-event registration, synthesis, and listener notification.
- **Important symbols/config:** Keystroke/device listener register/deregister, `GenerateKeyboardEvent`, `GenerateMouseEvent`, `NotifyListenersSync/Async`.
- **Dependencies:** Event type enums/bitmasks; `QSpiDeviceEvent`, `QSpiKeyTypeArray`, `QSpiEventMode`.
- **Integration role:** Bridges AT tools that intercept/inject device input.
- **Risks:** Signature inconsistency (`RegisterKeystrokeListener` uses `type: au`, deregister uses `type: u`) may be intentional but is easy to misuse.
- **Study notes:** Confirm expected deregistration semantics and whether array-vs-scalar mismatch is spec-accurate.

## `sources/desktop/gtk/gtk/a11y/atspi/DeviceEventListener.xml`
- **Purpose:** Callback interface for consumers receiving device events.
- **Important symbols/config:** `NotifyEvent(event: (uiuuisb)) -> bool`.
- **Dependencies:** Same `QSpiDeviceEvent` tuple contract as controller.
- **Integration role:** Listener side of input event dispatch path.
- **Risks:** Tuple interpretation errors propagate to false accepts/rejects.
- **Study notes:** Validate boolean return meaning (handled vs consumed) in downstream implementations.

## `sources/desktop/gtk/gtk/a11y/atspi/Document.xml`
- **Purpose:** Document-centric metadata and attributes.
- **Important symbols/config:** `CurrentPageNumber`, `PageCount`; `GetLocale`; attribute getters.
- **Dependencies:** Attribute set encoding convention.
- **Integration role:** Used for web/docs/text viewers exposed over ATSPI.
- **Risks:** `GetAttributes` uses type `{ss}` (not `a{ss}`), which appears suspicious for D-Bus and may indicate typo or compatibility quirk.
- **Study notes:** Cross-check generated code/validation outcome for this signature.

## `sources/desktop/gtk/gtk/a11y/atspi/EditableText.xml`
- **Purpose:** Text mutation operations (set/insert/cut/delete/paste/copy).
- **Important symbols/config:** `SetTextContents`, `InsertText(position,text,length)`, `CopyText`, `CutText`, `DeleteText`, `PasteText`.
- **Dependencies:** Text offset/index conventions shared with `Text` interface.
- **Integration role:** Enables AT-driven text editing and clipboard workflows.
- **Risks:** Offset validity and Unicode grapheme/byte-length mismatch can cause truncation or cursor errors.
- **Study notes:** Check whether `length` in `InsertText` is authoritative or advisory vs UTF-8 length.

## `sources/desktop/gtk/gtk/a11y/atspi/Event.xml`
- **Purpose:** Declares ATSPI event signal interfaces across domains (`Object`, `Window`, `Mouse`, `Keyboard`, `Terminal`, `Document`, `Focus`).
- **Important symbols/config:** Many signals share `(<detail-string>, i, i, v, a{sv})` shape; common annotation `QSpiEvent`; comments note deprecations and semantics.
- **Dependencies:** Event-name taxonomy and property payload keys expected by consumers.
- **Integration role:** Primary async notification channel for state/model/UI changes.
- **Risks:** Large surface area increases typo/regression chance (e.g., `uUshade` naming oddity); variant payloads are weakly typed.
- **Study notes:** Build a normalized event catalog with required `detail1/detail2/variant/properties` meaning per signal.

## `sources/desktop/gtk/gtk/a11y/atspi/Hyperlink.xml`
- **Purpose:** Represents hyperlink objects/anchors and URI retrieval.
- **Important symbols/config:** `NAnchors`, `StartIndex`, `EndIndex`; `GetObject(i)`, `GetURI(i)`, `IsValid`.
- **Dependencies:** Object-reference transport, text index coherence with hypertext container.
- **Integration role:** Link traversal for screen readers and document AT.
- **Risks:** `NAnchors` uses `n` (int16), potentially restrictive if interpreted strictly.
- **Study notes:** Confirm type choice compatibility with broader ATSPI spec/clients.

## `sources/desktop/gtk/gtk/a11y/atspi/Hypertext.xml`
- **Purpose:** Link indexing/navigation within text.
- **Important symbols/config:** `GetNLinks`, `GetLink(linkIndex)`, `GetLinkIndex(characterIndex)`.
- **Dependencies:** `Hyperlink` object availability and consistent character indexing.
- **Integration role:** Connects textual positions to hyperlink objects.
- **Risks:** Character offset semantics (codepoint vs grapheme) can desync link lookup.
- **Study notes:** Compare offset behavior with `Text` interface methods.

## `sources/desktop/gtk/gtk/a11y/atspi/Image.xml`
- **Purpose:** Image metadata and geometry queries.
- **Important symbols/config:** `ImageDescription`, `ImageLocale`; `GetImageExtents`, `GetImagePosition`, `GetImageSize`.
- **Dependencies:** Coordinate type enum and rect conventions.
- **Integration role:** Supports non-text content interpretation for AT.
- **Risks:** Locale/description quality depends on producer metadata completeness.
- **Study notes:** Check fallback behavior when description is absent.

## `sources/desktop/gtk/gtk/a11y/atspi/Registry.xml`
- **Purpose:** Registry-level event subscription API and listener lifecycle signals.
- **Important symbols/config:** `RegisterEvent`, `DeregisterEvent`, `GetRegisteredEvents`; signals `EventListenerRegistered/Deregistered`.
- **Dependencies:** Event naming strings, listener tuple type `a(ss)`.
- **Integration role:** Coordination point for who listens to which ATSPI events.
- **Risks:** Stringly-typed event registration and weak validation can create silent misses.
- **Study notes:** Clarify expected `bus/path` semantics in listener signals.

## `sources/desktop/gtk/gtk/a11y/atspi/Selection.xml`
- **Purpose:** Child-selection API for selectable containers.
- **Important symbols/config:** `NSelectedChildren`; child getter, select/deselect operations, `SelectAll`, `ClearSelection`.
- **Dependencies:** Child index stability and container selection policy.
- **Integration role:** Drives list/tree/grid selection interactions for AT tools.
- **Risks:** Index-based calls may race with dynamic child changes.
- **Study notes:** Verify behavior when selection mode is single vs multi-select.

## `sources/desktop/gtk/gtk/a11y/atspi/Socket.xml`
- **Purpose:** Embedding contract for plug/socket accessible integration.
- **Important symbols/config:** `Embed(plug)->socket`, `Unembed(plug)`, `Available` signal.
- **Dependencies:** `QSpiObjectReference` routing between embedded components.
- **Integration role:** Cross-process/component accessibility tree composition.
- **Risks:** Lifecycle synchronization issues (stale embedded references) can break tree integrity.
- **Study notes:** Determine whether modern GTK paths still rely on this interface heavily.

## `sources/desktop/gtk/gtk/a11y/atspi/Table.xml`
- **Purpose:** Rich table semantics: structure, headers, selection, coordinate/index conversion.
- **Important symbols/config:** Row/column counts, caption/summary refs, selected rows/cols, many getters, add/remove selection methods.
- **Dependencies:** `QSpiObjectReference`, `QSpiIntList`, shared row/column index conventions.
- **Integration role:** Essential for spreadsheet/data-grid accessibility.
- **Risks:** Large API surface with overlapping methods can drift in behavior consistency.
- **Study notes:** Verify correspondence between `Table` and `TableCell` row/col span/extents logic.

## `sources/desktop/gtk/gtk/a11y/atspi/TableCell.xml`
- **Purpose:** Cell-level metadata within a table.
- **Important symbols/config:** `ColumnSpan`, `RowSpan`, `Position(ii)`, `Table(so)`; `GetRowColumnSpan`.
- **Dependencies:** `QPoint` annotation and table object reference consistency.
- **Integration role:** Fine-grained table navigation and structural interpretation.
- **Risks:** Duplicated span/position concepts between properties and method can diverge if backend updates only one path.
- **Study notes:** Check whether properties and method are guaranteed equivalent snapshots.

## `sources/desktop/gtk/gtk/a11y/atspi/Text.xml`
- **Purpose:** Core text read/navigation/selection/attributes/geometry API.
- **Important symbols/config:** `CharacterCount`, `CaretOffset`; numerous offset-range methods; attributes APIs; bounded ranges; scrolling substring APIs.
- **Dependencies:** Text boundary/granularity enums, clip enums, `QSpiAttributeSet`, `QSpiRangeList`.
- **Integration role:** Central for screen-reader text reading and cursor routing.
- **Risks:** Extremely high complexity around offsets, ranges, and coordinate mapping; duplicate-like methods (`GetDefaultAttributes` vs `GetDefaultAttributeSet`) can cause client confusion.
- **Study notes:** Create a compatibility table of old/new text methods and preferred usage.

## `sources/desktop/gtk/gtk/a11y/atspi/Value.xml`
- **Purpose:** Numeric value interface for range/slider/spin-like controls.
- **Important symbols/config:** `MinimumValue`, `MaximumValue`, `MinimumIncrement`, readwrite `CurrentValue`, read-only textual `Text`.
- **Dependencies:** Numeric precision/rounding behavior in producer.
- **Integration role:** Allows AT to inspect and set current control value.
- **Risks:** Floating-point representation and increment enforcement may differ across widgets.
- **Study notes:** Validate whether `CurrentValue` setter clamps/rejects out-of-range values consistently.

## `sources/desktop/gtk/gtk/a11y/atspi/meson.build`
- **Purpose:** Build-time code generation of ATSPI interface-info C/H from XML via `gdbus-codegen`.
- **Important symbols/config:** `atspi_xml` source list; per-file `custom_target` generating `atspi-<name>.h/.c` with `--interface-info-header/body`, `--interface-prefix=org.a11y.atspi`, `--c-namespace=Atspi`; appended to `gtk_a11y_src`.
- **Dependencies:** `gdbus-codegen` availability and valid XML introspection signatures.
- **Integration role:** Converts declarative DBus XML into compile-time interface metadata used by GTK a11y stack.
- **Risks:** Build list includes files not in `Accessibility.xml` aggregator (`Event.xml`, `Socket.xml`), so spec aggregation and build generation may diverge; XML signature typos fail generation or cause runtime ABI mismatches.
- **Study notes:** Check generated outputs for `Document.xml`/other suspicious signatures and verify CI catches schema errors.

