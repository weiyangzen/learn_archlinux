# Research: sources/base-system/networkmanager/src/nmtui/nmt-connect-connection-list.h

Source group: `group-004151-7d6f9e17a4fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Research Notes — group-004151-7d6f9e17a4fb

## FILE: `sources/base-system/networkmanager/src/nmtui/README.md`
- Purpose: High-level description of `nmtui` as the curses TUI client for NetworkManager.
- Important symbols/configuration: States it uses NetworkManager D-Bus via `libnm`, and uses `libnewt` for UI.
- Dependencies: `libnm`, `libnewt`, NetworkManager daemon API compatibility.
- Integration role: Entry documentation for this submodule; points readers to `man 1 nmtui`.
- Risks: Minimal; documentation drift if behavior/features change.
- Study notes: Use as orientation before reading implementation files.

## FILE: `sources/base-system/networkmanager/src/nmtui/meson.build`
- Purpose: Build definition for the `nmtui` executable.
- Important symbols/configuration: `executable('nmtui', files(...), dependencies: [...], link_with: [...], install: true)`.
- Dependencies: Core libs `libnm_dep`, `newt_dep`, `glib_dep`; internal helper libs (`libnmt_newt`, `libnmc_*`, `libnm_*`, `libc_siphash`).
- Integration role: Aggregates all nmtui editor/connect/page widgets into one binary and wires linker script args.
- Risks: Large explicit source list can drift; link order/internal lib coupling may break with refactors.
- Study notes: Good map of module surface and compile units.

## FILE: `sources/base-system/networkmanager/src/nmtui/nm-editor-bindings.c`
- Purpose: Central GBinding transform helpers between libnm settings objects and nmtui widget properties.
- Important symbols/configuration: `nm_editor_bindings_init`, IP binders (`nm_editor_bind_ip_*`), route binders, wireless security binders, WEP key binder, VLAN name binder, WireGuard peer transforms.
- Dependencies: GLib object/binding system, libnm types (`NMSetting*`, `NMIPRoute`, `NMWireGuardPeer`), inet parsing helpers.
- Integration role: Core translation/validation layer used by pages/widgets; keeps editor UI and connection model synchronized.
- Risks: Complex bidirectional bindings can loop or desync if `updating` guards fail; many transforms silently return `FALSE` on parse/validation failure; manual default-prefix behavior may surprise users.
- Study notes: This is a high-value file for understanding data flow; trace each binder to page usage.

## FILE: `sources/base-system/networkmanager/src/nmtui/nm-editor-bindings.h`
- Purpose: Public API for binding/transform helpers consumed across nmtui editor components.
- Important symbols/configuration: Prototypes for certificate, IP, gateway, route, wireless method/WEP key, VLAN, WireGuard peer transformations.
- Dependencies: libnm/GLib types exposed through signatures.
- Integration role: Contract boundary for binding helpers; keeps UI files decoupled from implementation details.
- Risks: API breadth is large; signature stability matters for many callsites.
- Study notes: Read alongside `.c` to map which helpers are reusable vs page-specific.

## FILE: `sources/base-system/networkmanager/src/nmtui/nm-editor-utils.c`
- Purpose: Connection-type metadata and connection creation utilities for editors.
- Important symbols/configuration: `nm_editor_utils_get_connection_type_list`, `nm_editor_utils_create_connection`, `nm_editor_utils_get_connection_type_data`; setup hooks for Wi-Fi, bond, WireGuard.
- Dependencies: libnm client/model APIs, translation macros, type lookup (`nm_setting_lookup_type`).
- Integration role: Supplies canonical type list ordering/grouping and default initialization for new profiles.
- Risks: Static cached type list can become stale if runtime capabilities change; disabled `#if 0` VPN path means no dynamic VPN type discovery here.
- Study notes: Key source for “Add connection” behavior and defaults (autoconnect, interface names, IP disabled for WireGuard).

## FILE: `sources/base-system/networkmanager/src/nmtui/nm-editor-utils.h`
- Purpose: Exposes connection type metadata struct and utility API.
- Important symbols/configuration: `NMEditorConnectionTypeData` fields (`name`, `setting_type`, `port_setting_type`, `device_type`, `virtual`).
- Dependencies: libnm types in function signatures.
- Integration role: Shared interface used by editor/list UIs for type-aware rendering and creation.
- Risks: Struct is minimal; callers may assume more semantics than guaranteed.
- Study notes: Use as reference for cross-file type mapping.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-8021x-fields.c`
- Purpose: UI widget implementation for configuring `NMSetting8021x` (EAP methods and TLS/auth options).
- Important symbols/configuration: `Nmt8021xFields` GObject, `EapMethodDesc`, method populators (`tls`, `ttls`, `peap`, `md5`, `pwd`), phase2 sync handlers, advanced TLS auth-flag bit transforms.
- Dependencies: `libnmt-newt` widgets, `nm-editor-bindings` cert transforms, libnm 802.1X setting properties.
- Integration role: Embedded by Wi-Fi/wired pages needing 802.1X editing; binds widgets directly to setting state.
- Risks: UI supports only one EAP method despite API allowing multiple; many bidirectional signals increase state-sync complexity.
- Study notes: Focus on `constructed` path to understand dynamic stack composition and active method binding.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-8021x-fields.h`
- Purpose: Type and constructor declaration for 802.1X fields widget.
- Important symbols/configuration: `nmt_8021x_fields_new(setting, is_wired)`.
- Dependencies: `libnmt-newt`, libnm `NMSetting8021x`.
- Integration role: API entry for page code to instantiate the 802.1X editor block.
- Risks: None major; simple type wrapper.
- Study notes: Minimal header; behavior is entirely in `.c`.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-connect-connection-list.c`
- Purpose: Builds the connection/device/AP list shown by `nmtui connect`.
- Important symbols/configuration: `NmtConnectDevice`, `NmtConnectConnection`, rebuild pipeline (`append_*`, sorting, rendering rows), lookup APIs (`get_connection`, `get_selection`).
- Dependencies: Global `nm_client`, libnm device/AP/connection APIs, `nmc_wifi_strength_bars`.
- Integration role: Live view layer reacting to client property notifications for devices/connections/active connections.
- Risks: Timestamp sorting casts `guint64` delta to `int`; AP de-dup via custom hash could merge distinct APs with same signature fields.
- Study notes: Good file for activation target resolution logic (ID/UUID/SSID/device name).

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-connect-connection-list.h`
- Purpose: Public type and query API for connect list widget.
- Important symbols/configuration: constructors and selection lookup methods.
- Dependencies: `libnmt-newt`, libnm object types in out-params.
- Integration role: Used by connect workflow to map user selection to `(connection, device, specific object, active)`.
- Risks: API returns borrowed pointers; caller lifetime assumptions must match list lifetime.
- Study notes: Pair with `.c` for identifier matching precedence.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-device-entry.c`
- Purpose: Composite entry widget for device identification by interface name and/or MAC address, with optional picker dialog.
- Important symbols/configuration: parse/validate flow (`device_entry_parse`), sync properties (`interface-name`, `mac-address`), `show-select-button`, filter callback support.
- Dependencies: libnm device enumeration, hwaddr/ifname validation helpers, `libnmt-newt` dialog/listbox APIs.
- Integration role: Reused in multiple editor pages to bind `NMSettingConnection:interface-name` and guide device selection.
- Risks: Ambiguous mixed input parsing; mismatch presentation (`ifname != mac`) is informative but may confuse save validation expectations.
- Study notes: Important for UX behavior around physical device pinning and hardware-type filtering.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-device-entry.h`
- Purpose: API and filter callback type for `NmtDeviceEntry`.
- Important symbols/configuration: constructor args include `hardware_type` and `show_select_button`; `NmtDeviceEntryDeviceFilter`.
- Dependencies: `nmt-editor-grid` and libnm `NMDevice`.
- Integration role: Enables page-specific device filtering policies.
- Risks: Filter callback semantics rely on caller discipline; no ownership complexity in API itself.
- Study notes: Simple header; most behavior in implementation.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-edit-connection-list.c`
- Purpose: Connection list widget for `nmtui edit` with add/edit/delete actions and optional grouping.
- Important symbols/configuration: signals (`add-connection`, `edit-connection`, `remove-connection`), properties (`grouped`, filter props, `connections`, `num-connections`), `recommit` logic.
- Dependencies: libnm remote connection APIs, `nm_editor_utils_get_connection_type_list` for grouped headers.
- Integration role: Main index UI for editing profiles; keeps list synced with NM client updates and per-connection changed signals.
- Risks: Timestamp sort uses `int` cast from `guint64` delta; frequent full rebuilds may be costly on many connections.
- Study notes: `recommit` behavior is subtle and worth verifying against intended unsaved-state semantics.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-edit-connection-list.h`
- Purpose: Public class/signal contract and filter typedef for edit list.
- Important symbols/configuration: class virtuals for add/edit/remove callbacks; `nmt_edit_connection_list_recommit`.
- Dependencies: `libnmt-newt`, libnm connection types.
- Integration role: Used by higher-level edit controller UI.
- Risks: Signal payload types must stay aligned with `.c` emissions.
- Study notes: Lightweight API surface.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor-grid.c`
- Purpose: Custom layout container for editor rows (label + widget + extra), including cross-grid column width harmonization per form.
- Important symbols/configuration: row model (`NmtEditorGridRow`), form shared state (`NmtEditorGridFormState`), `append`, `set_row_flags`, custom size request/allocation.
- Dependencies: `libnmt-newt` container/widget APIs.
- Integration role: Fundamental layout primitive used by pages/sections/forms across nmtui editor UI.
- Risks: Shared form-state width cache reset in unrealize may have ordering sensitivity; row removal behavior removes whole row by child reference.
- Study notes: Essential for understanding consistent alignment across sections.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor-grid.h`
- Purpose: Declarations for grid widget and row layout flags.
- Important symbols/configuration: `NmtEditorGridRowFlags` (`LABEL_ALIGN_LEFT`, `EXTRA_ALIGN_RIGHT`), append/set APIs.
- Dependencies: `libnmt-newt`.
- Integration role: Public layout API consumed by section/page builders.
- Risks: None significant; behavior details are implementation-specific.
- Study notes: Read with `.c` to use flags correctly.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor-page-device.c`
- Purpose: Abstract editor-page subclass for device-oriented pages, storing optional shared `NmtDeviceEntry`.
- Important symbols/configuration: `device-entry` construct-only property; getter.
- Dependencies: base `NmtEditorPage`, `NmtDeviceEntry`.
- Integration role: Common superclass for pages like Ethernet/VLAN/Wi-Fi where device binding is relevant.
- Risks: Minimal; mostly object plumbing.
- Study notes: Indicates intended inheritance organization in page layer.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor-page-device.h`
- Purpose: Type declarations for `NmtEditorPageDevice`.
- Important symbols/configuration: getter for associated `NmtDeviceEntry`.
- Dependencies: page and device-entry headers.
- Integration role: Shared interface for page subclasses.
- Risks: None major.
- Study notes: Thin wrapper header.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor-page.c`
- Purpose: Abstract base class representing one logical editor page with sections and a connection reference.
- Important symbols/configuration: connection property, sections list management (`nmt_editor_page_add_section`), save hook dispatch (`nmt_editor_page_saved`).
- Dependencies: GObject, `NmtEditorSection`, libnm `NMConnection`.
- Integration role: Core extensibility point for per-connection-type UI pages.
- Risks: Section list is internal GSList; misuse could leak if subclasses bypass helper patterns.
- Study notes: Save hook is key for page-specific post-commit behavior.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor-page.h`
- Purpose: Public abstract-page contract.
- Important symbols/configuration: virtual `saved` method in class vtable; APIs for connection/sections.
- Dependencies: editor grid/section headers.
- Integration role: Interface consumed by editor orchestrator and page implementations.
- Risks: None significant.
- Study notes: Keep in sync with lifecycle expectations in `nmt-editor.c`.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor-section.c`
- Purpose: Section widget with title, optional header widget, expandable body, and show/hide toggle.
- Important symbols/configuration: `nmt_editor_section_new`, `rebuild_header`, `show-by-default`, `header-widget`, `title`, body grid getter.
- Dependencies: `NmtNewtSection`, `NmtEditorGrid`, toggle button widget.
- Integration role: Building block for each logical subsection inside pages.
- Risks: Header rebuild removes row via toggle; assumes grid row semantics remain stable.
- Study notes: Helpful for understanding collapsible section UX and header layout flags.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor-section.h`
- Purpose: Public API for section creation and accessors.
- Important symbols/configuration: getters for title/header/body.
- Dependencies: `libnmt-newt` section and editor grid.
- Integration role: Used widely by page constructors.
- Risks: None major.
- Study notes: Simple interface.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor.c`
- Purpose: Top-level connection editing form orchestration: clone/load data, build UI, route save/cancel actions.
- Important symbols/configuration: `nmt_editor_new`, `build_edit_connection`, dynamic page dispatch by connection type, save handlers (`commit_changes_async`/`add_connection_async`), permissions checkbox transforms.
- Dependencies: libnm client/remote connection APIs, many `nmt-page-*` modules, `nm-editor-utils`, `nmt-sync-op` style helper utilities.
- Integration role: Central composition root for all editor widgets/pages and persistence behavior.
- Risks: Large type-switch can drift when new setting types are added; secret-fetch/update path has minimal error handling comments; reliance on global `nm_client`.
- Study notes: Primary file to trace end-to-end edit lifecycle and persistence semantics.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-editor.h`
- Purpose: Public type and constructor declaration for top-level editor form.
- Important symbols/configuration: `nmt_editor_new(NMConnection*)`.
- Dependencies: `libnmt-newt`.
- Integration role: Entry point for launching edit dialog from other nmtui flows.
- Risks: None significant in header.
- Study notes: Minimal API; behavior concentrated in `.c`.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-ip-entry.c`
- Purpose: Specialized text entry for IPv4/IPv6 addresses with optional prefix and optional-empty mode.
- Important symbols/configuration: properties `family`, `prefix`, `optional`; input filter and validator callbacks.
- Dependencies: `libnmt-newt` entry API, libnm inet parse helpers, socket address family constants.
- Integration role: Reusable primitive in IP-related lists/forms to enforce valid typed input.
- Risks: Input filtering is character-level and does not prevent all malformed intermediate states; final validation handles correctness.
- Study notes: Good example of UI-level prevalidation + model-level validation layering.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-ip-entry.h`
- Purpose: Type declaration and constructor for `NmtIPEntry`.
- Important symbols/configuration: `nmt_ip_entry_new(width, family, prefix, optional)`.
- Dependencies: `libnmt-newt`.
- Integration role: Shared header for pages and list widgets that need constrained IP entry.
- Risks: None major.
- Study notes: Straightforward wrapper API.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-list.c`
- Purpose: Editable list widget for strings representing IPs, hostnames, or key/value pairs.
- Important symbols/configuration: `NmtListType`, `strings` property, per-row binding transforms, add/remove handlers, row widget factory by type.
- Dependencies: `NmtWidgetList`, `NmtIPEntry`, GLib string vector utilities.
- Integration role: Common list editor used with `nm-editor-bindings` for DNS, addresses, routes adjunct data, etc.
- Risks: In-place `strings` mutation during bidirectional binding may be fragile if external code assumes immutable snapshots.
- Study notes: Important to understand how list length and per-entry bindings are synchronized.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-list.h`
- Purpose: Public API and enum for `NmtList`.
- Important symbols/configuration: `NmtListType` values include IP4/IP6 (with/without prefix), hostname, key-value.
- Dependencies: `nmt-widget-list.h`.
- Integration role: Defines generic list behavior expected by page code and binders.
- Risks: Enum growth requires corresponding creation logic updates in `.c`.
- Study notes: Use as concise map of supported list content modes.

