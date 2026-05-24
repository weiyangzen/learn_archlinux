## `sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c` (CHUNK `00001/00004`)

- **Purpose**
  - Builds a large in-process test harness for Wine’s `uiautomationcore` compatibility layer.
  - Emulates MSAA (`IAccessible`/`IAccessible2`) and UIA provider interfaces, then validates API behavior, call order, marshaling, navigation, property mapping, and WinEvent translation against Windows behavior.
  - Encodes Windows-version differences via `broken(...)`, `todo_wine`, optional method-sequence flags, and conditional skips.

- **Important symbols / configuration**
  - ID-to-string tables: `uia_prop_id_strs`, `uia_pattern_id_strs`, `uia_nav_dir_strs`, `uia_event_id_strs` (+ `get_str_from_id_pair`) for readable traces.
  - Expectation framework macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT*`, `CHECK_CALLED*`; parallel per-accessible method expectation fields via `DEFINE_ACC_METHOD_EXPECTS`.
  - Core mock types:
    - `struct Accessible`: implements `IAccessible`, `IAccessible2`, `IOleWindow`, `IServiceProvider`.
    - `struct Provider`: implements `IRawElementProviderSimple`, Fragment/Root, HwndOverride, AdviseEvents, WinEventHandler, `IValueProvider`, `ILegacyIAccessibleProvider`.
    - `struct ProxyEventSink`: captures translated automation/property/structure events.
  - Method-sequence validator:
    - enums like `PROV_GET_PROPERTY_VALUE`, `FRAG_NAVIGATE`.
    - `NODE_CREATE_SEQ*` macros and `ok_method_sequence_()` for strict/optional/todo call-order checks.
  - Constants and special behavior:
    - `NAVDIR_INTERNAL_HWND` undocumented path for HWND extraction from `accNavigate`.
    - `UIA_RUNTIME_ID_PREFIX`.
    - property test constants (`uia_bstr_prop_str`, `uia_i4_prop_val`, array helpers).
  - Global singleton test objects: `Accessible`, `Accessible_child*`, `Provider*`, many `DEFINE_PROVIDER(...)` instances.

- **Dependencies**
  - COM + Win32: `windows.h`, `ocidl.h`, message loop, window classes, `WM_GETOBJECT`.
  - UIA APIs/interfaces: `uiautomation.h`, `UiaHostProviderFromHwnd`, `UiaProviderFromIAccessible`, `UiaReturnRawElementProvider`, reserved-value APIs.
  - MSAA/IA2: `IAccessible`, `wine/iaccessible2.h`.
  - Wine test framework: `wine/test.h` (`ok`, `todo_wine`, `broken`, context stack).

- **Integration role in test suite**
  - Provides shared fake providers/accessibles and validation utilities used by many tests in this file.
  - Exercises cross-boundary translation paths:
    - MSAA -> UIA provider wrapping.
    - Host provider resolution (`get_HostRawElementProvider`).
    - Fragment navigation/focus/root derivation.
    - Role/state/name/property mapping and caching behavior.
    - WinEvent -> UIA event forwarding via `IProxyProviderWinEventHandler`.
  - Verifies COM identity/refcount and inter-thread marshal semantics of reserved UIA singleton values.

- **Risks / fragility**
  - Heavy global mutable state (`acc_client`, provider/accessibility singletons, expectation counters) can leak between tests if cleanup is missed.
  - Version-dependent behavior is extensive; assertions may be brittle as upstream Windows behavior evolves.
  - Manual COM refcount handling and SAFEARRAY/VARIANT ownership are error-prone (many paths rely on exact addref/release discipline).
  - Sequencing checks depend on optional/todo flags; incorrect expected lists can cause noisy false failures.

- **Study notes**
  - This chunk includes foundational mocks plus major tests:
    - `test_UiaHostProviderFromHwnd`
    - `test_uia_reserved_value_ifaces`
    - `test_uia_prov_from_acc_*` (properties/navigation/IA2/fragment root/winevent handler)
    - `test_UiaProviderFromIAccessible`
  - The file is mid-stream at chunk end (cuts during `uia_event_lookup_ids` table), so remaining lookup tests/utilities are in later chunks.
  - Forward-declared helpers not yet seen here (`initialize_provider*`, override setters) likely define provider-tree setup used by later tests.
