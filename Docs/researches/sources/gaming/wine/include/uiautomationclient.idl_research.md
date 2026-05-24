# Research: sources/gaming/wine/include/uiautomationclient.idl

Source group: `group-019954-afaa4c19f483`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/twain.h`

- **Purpose**: Canonical TWAIN ABI header used by apps/data-sources for scanner/camera acquisition (mostly TWAIN 1.8, with some 2.x entrypoint additions).
- **Important symbols/config**
  - ABI/packing: `#pragma pack(push,2)` is critical.
  - Core call surface: `DSM_Entry`, `DS_Entry`, `DSMENTRYPROC`, `DSENTRYPROC`.
  - Identity/version/protocol: `TW_IDENTITY`, `TW_VERSION`, `TWON_PROTOCOLMAJOR/MINOR`.
  - Container model: `TW_ONEVALUE`, `TW_RANGE`, `TW_ENUMERATION`, `TW_ARRAY`, `TW_CAPABILITY`.
  - Transfer/data structs: `TW_IMAGEINFO`, `TW_IMAGEMEMXFER`, `TW_SETUPMEMXFER`, `TW_SETUPFILEXFER`, `TW_PENDINGXFERS`, `TW_STATUS`.
  - Constants ecosystem: `DG_*`, `DAT_*`, `MSG_*`, `CAP_*`/`ICAP_*`, `TWRC_*`, `TWCC_*`.
  - Compatibility extras: thunk structs (`TW_TWUNK*`), 2.x-related `TW_ENTRYPOINT`, `DF_DSM2/DF_APP2/DF_DS2`.
- **Dependencies**: `stdarg.h`, Wine Win32 base types from `windef.h`/`winbase.h`; platform conditionals (`_MSWIN_` enabled here).
- **Integration role**: Defines binary contract between Wine TWAIN DSM, built-in sources, and TWAIN-aware apps.
- **Risks**
  - Packing/alignment mismatches break wire ABI.
  - Variable-length trailing arrays (`[1]`) require careful allocation math.
  - Legacy platform typedef assumptions (`FAR`, handles) can cause portability bugs.
  - Many numeric enums/flags are protocol-sensitive; wrong constants cause opaque runtime failures.
- **Study notes**
  - Trace a full acquire flow using `DG_CONTROL` + `DG_IMAGE` message sequence.
  - Map which `DAT_*` structs correspond to each `MSG_*` in real Wine code paths.

---

## `sources/gaming/wine/include/txcoord.idl`

- **Purpose**: COM IDL for transaction coordinator-facing interfaces (enlistment callbacks, export/import cookies, TIP, DTC network config).
- **Important symbols/config**
  - Enlistment/resource interfaces: `ITransactionResource(Async)`, `ITransactionEnlistmentAsync`, last-resource variants.
  - Interop/export: `ITransactionExportFactory`, `ITransactionExport`, `ITransactionImport`, `ITransactionImportWhereabouts`.
  - TIP transport: `ITipTransaction`, `ITipHelper`, `ITipPullSink`.
  - Admin/config: `IDtcNetworkAccessConfig`, `IDtcNetworkAccessConfig2`, `AUTHENTICATION_LEVEL`.
- **Dependencies**: imports `transact.idl`, `objidl.idl`; uses `ITransaction`, `IMoniker`, `XACTUOW`, `BOID`, `XACTSTAT`.
- **Integration role**: Supplies RPC/COM contract used by DTC participants and clients for distributed transaction coordination.
- **Risks**
  - Sync/async callback ordering errors can deadlock transaction flow.
  - `char *` URL/string methods in TIP interfaces need strict ownership/encoding handling.
- **Study notes**
  - Compare method signatures with `txdtc.idl` resource-manager side to understand full 2PC lifecycle.

---

## `sources/gaming/wine/include/txdtc.idl`

- **Purpose**: COM IDL for DTC resource manager, XA interop, propagation token transmit/receive, voter, phase-0, and LU recovery APIs.
- **Important symbols/config**
  - Error/status constants: `XACT_DTC_CONSTANTS`.
  - XA identity struct: `XID` (`xid_t`).
  - RM lifecycle: `IResourceManager`, `IResourceManager2`, `IResourceManagerFactory(2)`, sinks.
  - Recovery and prep info: `IPrepareInfo(2)`, reenlist APIs.
  - Propagation: `ITransactionTransmitter(Factory)`, `ITransactionReceiver(Factory)`.
  - Advanced flows: phase0/voter interfaces, LU recovery/enlistment/subordinate DTC interfaces.
- **Dependencies**: imports `txcoord.idl`; transitively depends on `transact.idl` types.
- **Integration role**: Defines DTC-side COM contracts for RM enlistment/recovery and cross-process/machine transaction propagation.
- **Risks**
  - Very large interface surface; partial implementation can compile but fail at runtime feature negotiation.
  - Commented-out XA helper interfaces indicate type-system/widl limitations (potential compatibility gaps).
- **Study notes**
  - Build a call graph for `Enlist`/`Prepare`/`Commit`/`Reenlist`/`ReenlistmentComplete`.
  - Track which interfaces are actually instantiated in Wine vs declaration-only.

---

## `sources/gaming/wine/include/udpmib.h`

- **Purpose**: Defines UDP MIB table/statistics structs matching Windows IP Helper API expectations.
- **Important symbols/config**
  - Base and owner-extended rows/tables: `MIB_UDPROW`, `MIB_UDPROW_OWNER_PID`, `MIB_UDPROW_OWNER_MODULE` and table counterparts.
  - IPv6 forms: `MIB_UDP6ROW*` variants.
  - Stats: `MIB_UDPSTATS`.
  - Module metadata size constant: `TCPIP_OWNING_MODULE_SIZE`.
- **Dependencies**: Windows scalar/network types (`DWORD`, `IN6_ADDR`, `LARGE_INTEGER`, `ULONGLONG`, anonymous union macros).
- **Integration role**: Shared ABI header for functions returning UDP endpoint tables/stats (`GetExtendedUdpTable`-style consumers).
- **Risks**
  - Flexible-array-style `table[1]` requires careful buffer sizing/casting.
  - Bitfield/anonymous union layout portability concerns across compilers.
- **Study notes**
  - Verify struct packing and field order against native Windows for 32/64-bit.

---

## `sources/gaming/wine/include/uianimation.idl`

- **Purpose**: COM IDL for Windows UI Animation manager/timer/storyboard/transition stack.
- **Important symbols/config**
  - Core object model: `IUIAnimationManager`, `IUIAnimationStoryboard`, `IUIAnimationVariable`, `IUIAnimationTransition`.
  - Timing infra: `IUIAnimationTimer`, update/event handler interfaces.
  - Transition creation: `IUIAnimationTransitionFactory`, `IUIAnimationTransitionLibrary`, `IUIAnimationInterpolator`.
  - Status/result enums: manager/storyboard/update/scheduling/priority/dependency sets.
  - Coclasses: `UIAnimationTimer`, `UIAnimationManager`, `UIAnimationTransitionFactory`, `UIAnimationTransitionLibrary`.
- **Dependencies**: imports `wtypes.idl`, `unknwn.idl`; COM base types (`DOUBLE`, `INT32`, `IUnknown`).
- **Integration role**: Defines animation COM contracts used by clients and Wine implementations/stubs.
- **Risks**
  - Most interfaces marked `local`; marshaling/remoting expectations differ from regular automation interfaces.
  - Keyframe sentinel (`UI_ANIMATION_KEYFRAME_STORYBOARD_START = -1`) is easy to misuse.
- **Study notes**
  - Separate “manager update loop” responsibilities from “storyboard authoring” responsibilities when tracing runtime behavior.

---

## `sources/gaming/wine/include/uiautomation.h`

- **Purpose**: Thin aggregation header for UI Automation API surfaces.
- **Important symbols/config**: includes only `uiautomationcore.h`, `uiautomationclient.h`, `uiautomationcoreapi.h`.
- **Dependencies**: entirely delegated to included headers.
- **Integration role**: Convenience include for client/provider code needing full UIA definitions.
- **Risks**: Include-order and macro interactions depend on downstream headers; no local guards/logic beyond transitive includes.
- **Study notes**: Treat as umbrella entrypoint, not source of behavior.

---

## `sources/gaming/wine/include/uiautomationclient.idl`

- **Purpose**: Client-side UI Automation COM API definitions (consumer-facing discovery, tree navigation, patterns, events, proxy factory mapping).
- **Important symbols/config**
  - Constants modules: `UIA_PatternIds`, `UIA_EventIds`, `UIA_PropertyIds`, text/control/style/landmark IDs.
  - Query/navigation model: `IUIAutomation`, `IUIAutomationElement` (+ `Element2..9` evolution), conditions, cache request, tree walker.
  - Pattern interfaces: invoke/scroll/value/text/table/window/drag/drop/etc.
  - Event handlers: automation/property/structure/focus/text-edit/changes/notification/active-text.
  - Versioned automation roots: `IUIAutomation` through `IUIAutomation6`.
  - Coclasses: `CUIAutomation`, `CUIAutomation8`.
- **Dependencies**: imports `uiautomationcore.idl` (`DO_NO_IMPORTS` gate), COM/OLE types, SAFEARRAY, VARIANT, BSTR.
- **Integration role**: Primary client API contract that maps to providers defined in core IDL.
- **Risks**
  - Massive API breadth; partial implementation can silently degrade feature detection.
  - Frequent SAFEARRAY/native-array dual signatures require strict memory ownership conventions.
  - Interface versioning (`Element2..9`, `Automation2..6`) needs robust `QueryInterface` fallback behavior.
- **Study notes**
  - Map each client pattern interface to corresponding provider interface in `uiautomationcore.idl`.
  - Validate ID constant continuity; many apps hardcode these numeric IDs.

---

## `sources/gaming/wine/include/uiautomationcore.idl`

- **Purpose**: Provider-side UI Automation core COM contracts and extensibility registration APIs.
- **Important symbols/config**
  - Fundamental enums/types: navigation, provider options, pattern/event/property IDs, UIA type system.
  - Provider interfaces: `IRawElementProviderSimple(2/3)`, fragment/root, event advising, hosting/accessibility bridges.
  - Pattern provider interfaces: `IInvokeProvider`, `IValueProvider`, `ITextProvider(2)`, `ISelectionProvider(2)`, etc.
  - Extensibility: `IUIAutomationPatternInstance`, `IUIAutomationPatternHandler`, `IUIAutomationRegistrar`, pattern/property/event metadata structs.
  - Registrar coclass: `CUIAutomationRegistrar`.
- **Dependencies**: imports `oaidl.idl`, `oleacc.idl`; heavy COM/OLE automation use.
- **Integration role**: Defines the provider contract and runtime registration mechanism that client APIs consume.
- **Risks**
  - WIDL limitations noted in comments (SAFEARRAY of interface pointers substituted with `SAFEARRAY(VARIANT)`), creating potential interop edge cases.
  - Custom pattern registration metadata must stay internally consistent (type signatures, parameter counts) or dispatch breaks.
- **Study notes**
  - Build a mapping table: provider interface method -> client wrapper method in `uiautomationclient.idl`.
  - Pay attention to `[local]` methods in extensibility interfaces (non-proxyable call paths).

