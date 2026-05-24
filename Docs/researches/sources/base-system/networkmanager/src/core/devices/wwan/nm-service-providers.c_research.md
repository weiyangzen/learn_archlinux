# Research: sources/base-system/networkmanager/src/core/devices/wwan/nm-service-providers.c

Source group: `group-003961-450037a1c55c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/devices/wwan/nm-modem.c`

- **Purpose**: Core WWAN modem base implementation (`NMModem` GObject) for activation/deactivation flow, modem state transitions, IP config staging, PPP orchestration, secrets handling, and signal/property plumbing used by modem subclasses.
- **Important symbols/configuration**:
  - `NMModemPrivate`: runtime state (ports, methods, IDs, current device/request, PPP managers, stage3 flags, supported IP types).
  - State APIs: `nm_modem_set_state()`, `nm_modem_set_prev_state()`, `nm_modem_set_mm_enabled()`, `nm_modem_state_to_string()`.
  - IP selection: `nm_modem_get_connection_ip_type()`, `nm_modem_get_initial_eps_bearer_ip_type()`.
  - Activation stages: `nm_modem_act_stage1_prepare()`, `nm_modem_act_stage2_config()`, `nm_modem_stage3_ip_config_start()`.
  - Port/IP binding: `nm_modem_set_data_port()` validates PPP vs non-PPP method combinations and resolves ifindex for non-PPP links.
  - Signals (`PPP_FAILED`, `NEW_CONFIG`, `AUTH_REQUESTED`, etc.) and properties (`uid`, `path`, `ip-ifindex`, SIM/operator/APN fields) defined in class init.
- **Dependencies**:
  - Heavy GLib/GObject signal/property lifecycle.
  - Device and activation internals: `NMDevice`, `NMActRequest`, `NML3ConfigData`, `NMPlatform`.
  - PPP stack: `NMPppMgr`/`NMPPPManager`.
  - Linux APIs for tty speed check (`termios`, `open`, `tcgetattr`) to avoid PPP startup failure on B0 speed ports.
- **Integration role**:
  - Acts as common contract for modem backends via `NMModemClass` virtual methods (`disconnect`, `stage3_ip_config_start`, `check_connection_compatible_with_modem`, etc.).
  - Bridges ModemManager-facing modem state/data into NM device activation and L3 configuration pipeline.
  - Emits normalized async events that higher WWAN device logic consumes.
- **Risks / edge cases**:
  - Async complexity: stage3 idle scheduling + PPP callbacks can race if subclass behavior is unusual.
  - `claimed` is one-way (never reset), so object reuse assumptions are strict.
  - `nm_modem_set_data_port()` asserts against activated-state misuse; wrong call ordering can hard-fail.
  - `nm_modem_owns_port()` has an explicit FIXME about mixed namespace semantics (iface names vs devlinks/ifindex).
  - Secret-request retry behavior depends on `secrets_tries`; agent/no-secret errors are silently treated as non-fatal callback exits.
- **Study notes**:
  - Read with `nm-device-modem` and specific modem subclasses to map who calls each stage.
  - Trace `NEW_CONFIG` signal consumers to understand DHCP/SLAAC handoff.
  - Compare `ppp_mgr` vs `ppp_manager` usage; they serve different layers/lifecycles.

---

## `sources/base-system/networkmanager/src/core/devices/wwan/nm-modem.h`

- **Purpose**: Public/internal interface for `NMModem` base class: enums, properties/signals names, vfunc contract, and lifecycle/activation APIs used by WWAN components.
- **Important symbols/configuration**:
  - Enums: `NMModemIPMethod`, `NMModemIPType` (bitflags), `NMModemState`.
  - Class vfuncs in `NMModemClass`: capability query, credentials, compatibility checks, connection completion, stage3 IP start, MM enable/disable, disconnect/deactivate hooks, port ownership.
  - Signal/property name constants must match `.c` registration.
- **Dependencies**:
  - Depends on NM core types (`NMDevice`, `NMConnection`, `NMPlatform`, PPP manager types, activation return/reason enums).
- **Integration role**:
  - Defines subclassing boundary for modem-specific implementations while preserving common behavior in `nm-modem.c`.
- **Risks / edge cases**:
  - Contract is broad; missing vfuncs in subclass can break runtime paths (`complete_connection`, `disconnect`, etc.).
  - IP type semantics are subtle: `IPV4|IPV6` is not equivalent to `IPV4V6`.
- **Study notes**:
  - Use this header as the checklist when auditing subclass correctness and signal handling.

---

## `sources/base-system/networkmanager/src/core/devices/wwan/nm-service-providers.c`

- **Purpose**: Async parser for service-provider XML database (mobile-broadband-provider-info style) to find GSM APN settings by `mccmnc`.
- **Important symbols/configuration**:
  - `ParseContextState` state machine: top-level → country → provider → gsm/apn/cdma, with `PARSER_DONE`/`PARSER_ERROR`.
  - `ParseContext`: search key, parser state, extracted fields (`apn`, `username`, `password`, `gateway`, `auth_method`, `dns`), async IO context.
  - Entry point: `nm_service_providers_find_gsm_apn()` opens file async, streams chunks (`4096` bytes), incrementally parses via `GMarkupParseContext`.
  - Match rule: requires matching `network-id` (`mcc+mnc`) and APN usage type `internet`.
- **Dependencies**:
  - GLib async I/O (`GFile`, `GInputStream`, `g_file_read_async`, `g_input_stream_read_async`) and GMarkup XML parser.
  - NM utility error domain constants.
- **Integration role**:
  - Supplies auto-APN discovery data to WWAN connection setup without blocking main loop.
- **Risks / edge cases**:
  - `parser_text()` overwrites text buffer per text event; fragmented text nodes could lose content in unusual XML formatting.
  - No explicit cancellation-special handling; cancellation will surface through async read/open errors.
  - Stops at first qualifying APN; no ranking among multiple internet APNs.
  - If EOF before match, returns “Operator ID not found” even if file is valid but lacks internet APN for that MCCMNC.
- **Study notes**:
  - Verify expected XML schema version (`format="2.0"` hard requirement).
  - Cross-check call sites for assumptions about DNS list order (`g_slist_prepend` reverses parse order).

---

## `sources/base-system/networkmanager/src/core/devices/wwan/nm-service-providers.h`

- **Purpose**: Minimal API surface for async APN lookup.
- **Important symbols/configuration**:
  - `NMServiceProvidersGsmApnCallback`: returns APN credentials/gateway/auth method/DNS or error.
  - `nm_service_providers_find_gsm_apn(...)`: async lookup by file path + `mccmnc`.
- **Dependencies**:
  - GLib pointer/list/error/cancellable types.
- **Integration role**:
  - Stable boundary for WWAN modules needing service-provider DB lookup.
- **Risks / edge cases**:
  - Callback ownership/lifetime expectations are implicit (strings are owned by parser context during callback only unless copied by caller).
- **Study notes**:
  - Confirm consumer copies returned strings/list if needed beyond callback scope.

---

## `sources/base-system/networkmanager/src/core/devices/wwan/nm-wwan-factory.c`

- **Purpose**: `NMDeviceFactory` plugin for WWAN net devices; listens to modem manager events and instantiates `NMDeviceModem`.
- **Important symbols/configuration**:
  - Factory type `NMWwanFactory` with private `NMModemManager *mm`.
  - Declares supported link/settings types via `NM_DEVICE_FACTORY_DECLARE_TYPES(...)`:
    - Link: `NM_LINK_TYPE_WWAN_NET`
    - Settings: `gsm`, `cdma`
  - `modem_added_cb()`: ignores already-claimed modems and bluetooth-driven modems; otherwise creates modem device and emits `DEVICE_ADDED`.
  - `start()`: acquires modem manager singleton and connects signal.
  - `dispose()`: disconnects handler and unrefs manager.
- **Dependencies**:
  - NM factory framework, modem manager abstraction, modem device constructor, platform link typing.
- **Integration role**:
  - Entry point binding modem discovery to NetworkManager device object creation in WWAN plugin lifecycle.
- **Risks / edge cases**:
  - Bluetooth exclusion relies on `driver` substring `"bluetooth"`; fragile if naming conventions change.
  - `create_device()` for direct link discovery intentionally returns ignore; discovery is event-driven via modem manager only.
- **Study notes**:
  - Follow `nm_modem_claim()` ownership path to see which plugin wins modem handling.
  - Check plugin/module load order if debugging missing WWAN device creation.

