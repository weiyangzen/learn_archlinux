# Research: sources/graphics/xserver/Xext/xselinux_hooks.c

Source group: `group-022331-e6c50a3a0beb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/Xext/xace.h`
- **Purpose:** Public header for XACE (X Access Control Extension) hook interface in the X server.
- **Important symbols/config:** `XACE_MAJOR_VERSION/MINOR_VERSION`, hook IDs (`XACE_*`), `XaceHooks[]`, `XaceHook(...)`, per-hook helper APIs, `XaceRegisterCallback`/`XaceDeleteCallback`, `XaceBackgroundNoneState`.
- **Dependencies:** Core server types (`ClientPtr`, `WindowPtr`, `Selection`, `PropertyPtr`, `DeviceIntPtr`, `ExtensionEntry`) and callback framework.
- **Integration role:** Central contract that security modules (notably SELinux in this group) use to intercept request dispatch/resource/device/property/event access.
- **Risks:** Behavior changes drastically with `#ifdef XACE`; when disabled, hooks become no-ops returning `Success`, which can hide policy assumptions in modules.
- **Study notes:** Pair with `xacestr.h` and `xselinux_hooks.c` to map hook IDs to concrete callback payloads and enforcement points.

## `sources/graphics/xserver/Xext/xacestr.h`
- **Purpose:** Defines per-hook callback payload structs used by XACE callback subscribers.
- **Important symbols/config:** `Xace*Rec` structs (`XaceResourceAccessRec`, `XacePropertyAccessRec`, `XaceSendAccessRec`, etc.) with mutable `status` field for deny/allow outcome.
- **Dependencies:** Includes `xace.h` and DIX/core server headers for object pointer types.
- **Integration role:** ABI-like internal bridge between core X server hook invocation and security module callbacks.
- **Risks:** Callbacks mutate shared records (`ppProp`, `ppSel`, `status`); incorrect callback ordering/assumptions can alter target object selection unexpectedly.
- **Study notes:** Track where each struct is filled in the core DIX path to understand exact access-mode semantics.

## `sources/graphics/xserver/Xext/xcmisc.c`
- **Purpose:** Implements XC-MISC extension server handlers (version query and XID allocation helpers).
- **Important symbols/config:** `ProcXCMiscGetVersion`, `ProcXCMiscGetXIDRange`, `ProcXCMiscGetXIDList`, swapped variants, `XCMiscExtensionInit`.
- **Dependencies:** XID allocators (`GetXIDRange`, `GetXIDList`), extension registration (`AddExtension`), swap helpers.
- **Integration role:** Lightweight utility extension that lets clients query/consume resource IDs efficiently.
- **Risks:** Relies on count math (`stuff->count`) and reply length accounting; code guards overflow and alloc failure but remains allocation-sensitive.
- **Study notes:** Useful reference for minimal extension pattern with paired `Proc*/SProc*` and strict request-size validation.

## `sources/graphics/xserver/Xext/xf86bigfont.c`
- **Purpose:** Implements XF86BIGFONT extension for efficient font metric delivery (shared memory for local clients, dedup/compressed transfer fallback).
- **Important symbols/config:** `HAS_SHM`, `MUST_CHECK_FOR_SHM_SYSCALL`, `EARLY_REMOVE`, `ShmDescRec`, `ProcXF86BigfontQueryFont`, `XF86BigfontCleanup`, signature-based SHM verification.
- **Dependencies:** SysV SHM (`shmget/shmat/shmctl/shmdt`), font internals (`get_metrics`, `FONTINK*`, `N2dChars`), extension plumbing.
- **Integration role:** Performance/memory optimization layer used by Xlib font queries; hooks into font private storage for SHM descriptor reuse.
- **Risks:** Complex memory lifecycle (server reset/fatal cleanup/font close), SHM kernel capability variance, and sizable code paths for dedup hash-table logic.
- **Study notes:** Verify behavior across local vs remote clients and endian paths; check whether modern font backends still hit these paths frequently.

## `sources/graphics/xserver/Xext/xf86bigfontsrv.h`
- **Purpose:** Small server-internal header exposing BIGFONT cleanup hooks.
- **Important symbols/config:** `XF86BigfontFreeFontShm(FontPtr)`, `XF86BigfontCleanup(void)`.
- **Dependencies:** `X11/fonts/font.h`.
- **Integration role:** Lets other server components trigger SHM cleanup during font/resource teardown.
- **Risks:** None in header itself; correctness depends on callers invoking cleanup in all teardown paths.
- **Study notes:** Follow call sites to ensure no SHM segment leaks across abnormal exits.

## `sources/graphics/xserver/Xext/xres.c`
- **Purpose:** Implements X-Resource extension, including legacy queries and v1.2 client-id/resource-byte introspection.
- **Important symbols/config:** Fragment builder (`FragmentList`, `AddFragment`, `WriteFragmentsToClient`), `ConstructClientIdCtx`, `ConstructResourceBytesCtx`, `ProcXResQueryClientIds`, `ProcXResQueryResourceBytes`.
- **Dependencies:** Resource walker APIs (`FindAllClientResources`, `FindClientResourcesByType`, `FindSubResources`), hashtable utilities, atom registry.
- **Integration role:** Introspection/reporting endpoint for per-client resources, pixmap bytes, PID mapping, and cross-referenced resource size graphs.
- **Risks:** High complexity in response construction, dedup/visited tracking, and byte-swapping of linked fragment payloads; prone to subtle accounting bugs.
- **Study notes:** Good target for fuzzing request-size/spec-count edge cases and swapped-client coverage.

## `sources/graphics/xserver/Xext/xselinux.h`
- **Purpose:** Protocol/header definitions for SELinux X extension requests/replies and mode constants.
- **Important symbols/config:** Request opcodes `X_SELinux*`, wire structs (`SELinuxSetContextReq`, `SELinuxGetContextReply`, etc.), enforcement mode values.
- **Dependencies:** X wire types (`CARD*`) and `#ifdef XSELINUX` runtime state export (`selinuxEnforcingState`).
- **Integration role:** Public protocol contract used by `xselinux_ext.c` dispatcher.
- **Risks:** Wire-layout mismatch would break clients; version is fixed at 1.1 here.
- **Study notes:** Cross-check opcode ordering against client-side protocol headers.

## `sources/graphics/xserver/Xext/xselinux_ext.c`
- **Purpose:** Implements SELinux extension request handlers (query/set/get context for devices/drawables/properties/selections/clients; list operations).
- **Important symbols/config:** Offset macros (`CTX_DEV`, `CTX_WIN`, etc.), `SELinuxSendContextReply`, `ProcSELinuxSetCreateContext`, `ProcSELinuxListProperties`, `SELinuxExtensionInit`.
- **Dependencies:** SELinux APIs (`avc_*`, `security_check_context_raw`, `freecon`), DIX lookup/privates, selection/property/window subsystems.
- **Integration role:** User-facing control plane for SELinux labels/contexts; coordinates with Flask hook layer via shared privates.
- **Risks:** Context string handling and privilege-sensitive setters; extension startup is gated by system SELinux state and boolean `xserver_object_manager`.
- **Study notes:** Validate which requests require manage/write-style access via `dixLookup*` modes and how failures map to `BadValue/BadAccess`.

## `sources/graphics/xserver/Xext/xselinux_hooks.c`
- **Purpose:** SELinux Flask integration via XACE callbacks plus auditing/policy-load handling.
- **Important symbols/config:** Private keys (`subjectKeyRec/objectKeyRec/dataKeyRec`), `SELinuxDoCheck`, callback handlers (`SELinuxResource`, `SELinuxProperty`, `SELinuxSend`, etc.), `SELinuxFlaskInit/Reset`.
- **Dependencies:** `xace.h/xacestr.h`, libselinux AVC/netlink callbacks, libaudit, DIX callback framework, window/property/selection internals.
- **Integration role:** Enforcement engine for runtime access decisions across resources, events, clients, screens, extensions.
- **Risks:** High-impact security path; policy mapping or callback registration failures can disable/abort server; polyinstantiation logic for property/selection is subtle.
- **Study notes:** Map each `XACE_*` hook to its security class and permission bits; inspect audit message completeness for incident triage quality.

## `sources/graphics/xserver/Xext/xselinux_label.c`
- **Purpose:** Label resolution/cache layer: atom/event/extension/resource-type to SELinux SID/security-class mapping.
- **Important symbols/config:** Dynamic arrays (`SELinuxArrayRec`), caches `arr_types/arr_events/arr_atoms`, `SELinuxSelectionToSID`, `SELinuxPropertyToSID`, `SELinuxEventToSID`.
- **Dependencies:** `selabel` API (`selabel_lookup_raw`, `selabel_open/close`), AVC SID conversion/compute functions, registry lookups.
- **Integration role:** Supplies fast, reusable SID/class mapping used by hook callbacks and extension operations.
- **Risks:** Cache lifetime/reset correctness is critical across server generations; allocation failures propagate as `BadAlloc`/`BadValue`.
- **Study notes:** Understand polyinstantiation flow (`obj->poly`, `avc_compute_member`) for properties/selections and its effect on lookup of concrete instances.

## `sources/graphics/xserver/Xext/xselinuxint.h`
- **Purpose:** Internal SELinux module header: shared structs, externs, prototypes, and Flask permission mapping table.
- **Important symbols/config:** `SELinuxSubjectRec`, `SELinuxObjectRec`, class constants (`SECCLASS_X_*`), `map[]` (DixAccess→policy permission names), `SELinuxReadMask`.
- **Dependencies:** libselinux headers, DIX access/resource internals, `xselinux.h`.
- **Integration role:** Common internal contract tying together extension handlers, label logic, and hook-based enforcement.
- **Risks:** Static permission map must stay aligned with DIX access bit definitions; mismatch can silently skew enforcement semantics.
- **Study notes:** Critical file for policy semantics review; treat changes here as security-sensitive and regression-prone.

## `sources/graphics/xserver/Xext/xtest.c`
- **Purpose:** Implements XTEST extension (version, cursor compare, synthetic input injection, grab impervious mode) and virtual XTEST devices.
- **Important symbols/config:** `ProcXTestFakeInput`, `XTestDeviceSendEvents`, `InitXTestDevices`, `AllocXTestDevice`, `IsXTestDevice`, swapped event handling `XTestSwapFakeInput`.
- **Dependencies:** DIX input/event stack, XI properties, keyboard/pointer device APIs, request sleep/timing (`ClientSleepUntil`).
- **Integration role:** Testing/automation pathway to inject core/XI events through virtual slave devices tied to masters.
- **Risks:** Input injection is security-sensitive; relies on access checks and device capability validation. Complex event parsing/swapping is error-prone.
- **Study notes:** Track interaction with XACE/SELinux event send/receive hooks for policy enforcement on synthetic events.

## `sources/graphics/xserver/Xext/xvdisp.c`
- **Purpose:** Core dispatch and reply marshalling for XVideo (Xv) extension requests, including swapped handlers and optional MIT-SHM/Xinerama paths.
- **Important symbols/config:** `XvProcVector`/`SXvProcVector`, `ProcXv*` request handlers, reply writer helpers (`SWrite*`), `XineramifyXv` vector patching.
- **Dependencies:** Xv DIX layer (`xvdix.h`/`Xvdi*`), drawable/gc/resource lookups, MIT-SHM (`shmproto/shmint`) and PanoramiX APIs.
- **Integration role:** Protocol-facing front-end that validates requests and delegates actual video operations to adaptor driver callbacks.
- **Risks:** Large surface area with many geometry/size/path checks; conditional compilation (`MITSHM`, `PANORAMIX`) creates configuration-dependent behavior.
- **Study notes:** Focus on `PutImage/ShmPutImage` size checks and Xinerama coordinate remapping correctness.

## `sources/graphics/xserver/Xext/xvdisp.h`
- **Purpose:** Small header exposing Xv dispatch vector mutation helpers.
- **Important symbols/config:** `XineramifyXv`, `XvResetProcVector`.
- **Dependencies:** None beyond corresponding implementation.
- **Integration role:** Allows Xinerama init/teardown code to install/remove wrapped Xv request handlers.
- **Risks:** Minimal; correctness depends on call ordering with extension init/reset.
- **Study notes:** Verify where these are called in Xinerama lifecycle.

## `sources/graphics/xserver/Xext/xvdix.h`
- **Purpose:** Device-independent Xv core header defining resources, data structures, and server-side API contracts.
- **Important symbols/config:** Global IDs (`XvReqCode`, `XvRTPort`, etc.), core structs (`XvAdaptorRec`, `XvPortRec`, `XvImageRec`), `VALIDATE_XV_PORT`, `Xvdi*` API prototypes.
- **Dependencies:** Screen/resource/client/types from DIX and Xv protocol headers.
- **Integration role:** Shared contract between Xv protocol dispatch (`xvdisp.c`) and adaptor/backend implementation.
- **Risks:** Struct/function-pointer ABI is central; mismatches across modules can cause hard failures.
- **Study notes:** Key entry point for understanding how driver callbacks (`ddPutVideo`, `ddPutImage`, etc.) are wired into protocol requests.

