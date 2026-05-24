# Research: sources/graphics/xserver/Xi/xigetclientpointer.c

Source group: `group-022334-2e6da6ff3ae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/Xi/getmmap.c`
- **Purpose:** Implements XI1 `GetDeviceModifierMapping` request and swapped-reply handler.
- **Key symbols/config:** `ProcXGetDeviceModifierMapping`, `SRepXGetDeviceModifierMapping`, `generate_modkeymap()`, `xGetDeviceModifierMappingReply`.
- **Dependencies:** `dixLookupDevice(..., DixGetAttrAccess)`, XI proto structs/macros, `WriteReplyToClient`, `WriteToClient`.
- **Integration role:** Read-only query path for per-device modifier map; reply length uses XI1 “8 modifiers” layout.
- **Risks/study notes:** Relies on `generate_modkeymap` correctness/ownership; response length computed via shift (`max_keys_per_mod << 1`) so validate bounds in upstream map generator.

## `sources/graphics/xserver/Xi/getmmap.h`
- **Purpose:** Declarations for get-modifier-map request/reply handlers.
- **Key symbols:** `ProcXGetDeviceModifierMapping`, `SRepXGetDeviceModifierMapping`.
- **Integration role:** Public interface used by XI request dispatcher.

## `sources/graphics/xserver/Xi/getprop.c`
- **Purpose:** Implements XI1 `GetDeviceDontPropagateList` and helper to convert event masks to `XEventClass`.
- **Key symbols/config:** `ProcXGetDeviceDontPropagateList`, `SProc...`, `SRep...`, `ClassFromMask`, globals `EventInfo[]`, `ExtEventIndex`, `EMASKSIZE`.
- **Dependencies:** `dixLookupWindow`, `wOtherInputMasks`, `WriteSwappedDataToClient`, `Swap32Write`.
- **Integration role:** Exposes window-level “do not propagate” extension event classes.
- **Risks/study notes:** Heavy dependence on global event tables; class encoding `(mask-index << 8) | type`; count/create dual-pass is correct but should be kept in sync with event registration logic.

## `sources/graphics/xserver/Xi/getprop.h`
- **Purpose:** Prototypes for dont-propagate list handlers and `ClassFromMask`.
- **Integration role:** Shared by `getprop.c` and `getselev.c` (class conversion reuse).

## `sources/graphics/xserver/Xi/getselev.c`
- **Purpose:** Implements XI1 `GetSelectedExtensionEvents` for a window.
- **Key symbols/config:** `ProcXGetSelectedExtensionEvents`, counts for `this_client_count` and `all_clients_count`, `ClassFromMask`.
- **Dependencies:** `dixLookupWindow`, `wOtherInputMasks`, client matching via `SameClient`.
- **Integration role:** Introspection endpoint for selected XI1 event classes.
- **Risks/study notes:** Builds one contiguous buffer (`this client` first, then `all clients`); size math depends on accurate class counts from `ClassFromMask`.

## `sources/graphics/xserver/Xi/getselev.h`
- **Purpose:** Declarations for selected-extension-events request/reply handlers.
- **Integration role:** XI dispatcher interface for this request.

## `sources/graphics/xserver/Xi/getvers.c`
- **Purpose:** Implements XI1 `GetExtensionVersion`.
- **Key symbols/config:** Global `XIVersion`, `ProcXGetExtensionVersion`, strict request-length check using `stuff->nbytes`.
- **Dependencies:** XI proto request/reply structures and swap helpers.
- **Integration role:** Capability/version handshake for XI1 clients.
- **Risks/study notes:** Length validation is strict and security-relevant; `present=TRUE` always set here.

## `sources/graphics/xserver/Xi/getvers.h`
- **Purpose:** Prototypes for XI extension-version handlers.
- **Integration role:** Dispatcher-visible API.

## `sources/graphics/xserver/Xi/grabdev.c`
- **Purpose:** Implements XI1 active device grab and shared class-list→mask conversion.
- **Key symbols/config:** `ProcXGrabDevice`, `SProcXGrabDevice`, `CreateMaskFromList`, `GrabDevice(...)`.
- **Dependencies:** `dixLookupDevice`, `EventInfo[]/ExtEventIndex`, `GrabMask`.
- **Integration role:** Core grab path reused conceptually by XI1 grab button/key and send/select logic via `CreateMaskFromList`.
- **Risks/study notes:** `CreateMaskFromList` silently ignores unknown event types (no explicit error); validates class device id and optional exact-device match.

## `sources/graphics/xserver/Xi/grabdev.h`
- **Purpose:** Declarations for XI1 active-grab and `CreateMaskFromList`.
- **Integration role:** Shared helper header across multiple XI files.

## `sources/graphics/xserver/Xi/grabdevb.c`
- **Purpose:** Implements XI1 passive button grab on extension devices.
- **Key symbols/config:** `ProcXGrabDeviceButton`, `GrabButton`, `GrabParameters`, `UseXKeyboard` handling.
- **Dependencies:** `CreateMaskFromList`, `dixLookupDevice`, `PickKeyboard`, `XaceHookDeviceAccess`.
- **Integration role:** Legacy XI1 passive grab API for button-triggered grabs.
- **Risks/study notes:** Requires modifier device to be keyboard-capable; request-size checks protect variable class list parsing.

## `sources/graphics/xserver/Xi/grabdevb.h`
- **Purpose:** Prototypes for XI1 grab-device-button request handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/grabdevk.c`
- **Purpose:** Implements XI1 passive key grab on extension devices.
- **Key symbols/config:** `ProcXGrabDeviceKey`, `GrabKey`, `GrabParameters`.
- **Dependencies:** Same pattern as `grabdevb.c` (`CreateMaskFromList`, modifier-device resolution).
- **Integration role:** Legacy XI1 key-triggered passive grabbing.
- **Risks/study notes:** Keyboard modifier device validation is critical (`mdev->key != NULL`).

## `sources/graphics/xserver/Xi/grabdevk.h`
- **Purpose:** Prototypes for XI1 grab-device-key handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/gtmotion.c`
- **Purpose:** Implements XI1 `GetDeviceMotionEvents` (motion history query).
- **Key symbols/config:** `ProcXGetDeviceMotionEvents`, `GetMotionHistory`, timestamp conversion/comparison, reply `mode=Absolute`.
- **Dependencies:** `dixLookupDevice`, `ClientTimeToServerTime`, `MaybeStopDeviceHint`, valuator class.
- **Integration role:** Historical motion retrieval for valuator devices.
- **Risks/study notes:** Only valuator devices supported (`BadMatch` otherwise); swapped clients trigger per-INT32 swap of returned coords/times.

## `sources/graphics/xserver/Xi/gtmotion.h`
- **Purpose:** Prototypes for motion-history request/reply handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/listdev.c`
- **Purpose:** Implements XI1 `ListInputDevices` serialization.
- **Key symbols/config:** `ProcXListInputDevices`, `SizeDeviceInfo`, `CopySwap*Class`, `VPC` chunking for valuators, `ShouldSkipDevice`.
- **Dependencies:** `inputInfo.devices/off_devices`, XKB key ranges, XACE access checks.
- **Integration role:** Main legacy discovery endpoint for XI1 device/class metadata.
- **Risks/study notes:** Complex manual buffer packing; correctness depends on synchronized size computation and write order. Name length is encoded in one byte in protocol format, so very long device names merit edge-case review.

## `sources/graphics/xserver/Xi/listdev.h`
- **Purpose:** Declarations for list-devices handler and swap reply.
- **Key symbols/config:** `VPC` (`20`) maximum valuators per serialized class chunk.

## `sources/graphics/xserver/Xi/meson.build`
- **Purpose:** Build manifest for XI sources.
- **Key symbols/config:** `srcs_xi`, static libs `libxserver_xi` and `libxserver_xi_stubs`.
- **Dependencies:** `inc` include dirs and `common_dep`.
- **Integration role:** Controls compilation/link inclusion of XI1/XI2 handlers and stub backend.

## `sources/graphics/xserver/Xi/opendev.c`
- **Purpose:** Implements XI1 `OpenDevice`.
- **Key symbols/config:** `ProcXOpenDevice`, response `xInputClassInfo[]`, `event_base[]`.
- **Dependencies:** Device lookup (including `off_devices` fallback), class presence checks on device structs.
- **Integration role:** Returns class/event-base map clients use to interpret extension events.
- **Risks/study notes:** Explicitly rejects master devices (`BadDevice`), consistent with XI1 extension-device model.

## `sources/graphics/xserver/Xi/opendev.h`
- **Purpose:** Declarations for XI1 open-device handler and swapped reply.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/queryst.c`
- **Purpose:** Implements XI1 `QueryDeviceState`.
- **Key symbols/config:** `ProcXQueryDeviceState`, class-state blocks (`xKeyState`, `xButtonState`, `xValuatorState`).
- **Dependencies:** `dixLookupDevice(..., DixReadAccess)`, valuator/key/button internals, XKB key ranges.
- **Integration role:** Snapshot endpoint for current logical state of a device.
- **Risks/study notes:** Special behavior on `BadAccess`: request may still succeed but state fields are zeroed/omitted data to avoid disclosure.

## `sources/graphics/xserver/Xi/queryst.h`
- **Purpose:** Prototypes for query-device-state handler/reply swap.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/selectev.c`
- **Purpose:** Implements XI1 `SelectExtensionEvent`.
- **Key symbols/config:** `HandleDevicePresenceMask`, `ProcXSelectExtensionEvent`, special pseudo-device id `256`.
- **Dependencies:** `CreateMaskFromList`, `AddExtensionClient`, `SelectForWindow`, `RecalculateDeviceDeliverableEvents`.
- **Integration role:** Registers per-window XI1 event selection and device-presence interest.
- **Risks/study notes:** In-place compaction of class list removes pseudo-device entries; mask validation against `XIAllMasks` prevents unknown bits.

## `sources/graphics/xserver/Xi/selectev.h`
- **Purpose:** Prototypes for select-extension-event handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/sendexev.c`
- **Purpose:** Implements XI1 `SendExtensionEvent`.
- **Key symbols/config:** `ProcXSendExtensionEvent`, swapped request path runs event-specific swap via `EventSwapVector`.
- **Dependencies:** `dixLookupDevice(..., DixWriteAccess)`, `CreateMaskFromList`, core `SendEvent`.
- **Integration role:** Synthetic XI event injection path from client requests.
- **Risks/study notes:** Rejects `GenericEvent` and non-extension event types; strict total-length check combines event array + class list.

## `sources/graphics/xserver/Xi/sendexev.h`
- **Purpose:** Prototypes for send-extension-event handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/setbmap.c`
- **Purpose:** Implements XI1 `SetDeviceButtonMapping`.
- **Key symbols/config:** `ProcXSetDeviceButtonMapping`, `ApplyPointerMapping`, reply `status` (`MappingSuccess/Busy`).
- **Dependencies:** `dixLookupDevice(..., DixManageAccess)`.
- **Integration role:** Runtime remapping of button indices for extension devices.
- **Risks/study notes:** `ApplyPointerMapping` return `-1` converted to `BadValue`; non-busy non-success codes propagate as errors.

## `sources/graphics/xserver/Xi/setbmap.h`
- **Purpose:** Prototypes for set-button-mapping handler/reply swap.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/setdval.c`
- **Purpose:** Implements XI1 `SetDeviceValuators`.
- **Key symbols/config:** `ProcXSetDeviceValuators`, `SetDeviceValuators(...)`, grab conflict yields `AlreadyGrabbed`.
- **Dependencies:** `dixLookupDevice(..., DixSetAttrAccess)`, `IsXTestDevice`, valuator class.
- **Integration role:** Allows setting valuator values for capable devices.
- **Risks/study notes:** Tight bounds check on `first_valuator + num_valuators`; reply status encoded as success/AlreadyGrabbed, other statuses become protocol errors.

## `sources/graphics/xserver/Xi/setdval.h`
- **Purpose:** Prototypes for set-valuators request/reply handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/setfocus.c`
- **Purpose:** Implements XI1 `SetDeviceFocus`.
- **Key symbols/config:** `ProcXSetDeviceFocus`, `SetInputFocus(...)`.
- **Dependencies:** `dixLookupDevice(..., DixSetFocusAccess)`, device `focus` class.
- **Integration role:** Device-specific focus control for extension devices.
- **Risks/study notes:** Fails with `BadDevice` if device lacks focus class.

## `sources/graphics/xserver/Xi/setfocus.h`
- **Purpose:** Prototypes for set-device-focus handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/setmmap.c`
- **Purpose:** Implements XI1 `SetDeviceModifierMapping`.
- **Key symbols/config:** `ProcXSetDeviceModifierMapping`, `change_modmap`, mapping result codes (`MappingSuccess/Busy/Failed`).
- **Dependencies:** `dixLookupDevice(..., DixManageAccess)`.
- **Integration role:** Runtime update of per-device modifier map.
- **Risks/study notes:** Distinguishes protocol-level errors from mapping-status replies; `-1` mapped to `BadValue`.

## `sources/graphics/xserver/Xi/setmmap.h`
- **Purpose:** Prototypes for set-modifier-mapping handler/reply swap.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/setmode.c`
- **Purpose:** Implements XI1 `SetDeviceMode` (relative/absolute style mode changes).
- **Key symbols/config:** `ProcXSetDeviceMode`, `SetDeviceMode(...)`, `valuator_set_mode(...)`.
- **Dependencies:** `dixLookupDevice(..., DixSetAttrAccess)`, valuator class, XTest guard.
- **Integration role:** Device mode control endpoint.
- **Risks/study notes:** Non-standard statuses normalized (`BadMode` fallback) except explicit pass-through for selected error codes.

## `sources/graphics/xserver/Xi/setmode.h`
- **Purpose:** Prototypes for set-device-mode handler/reply swap.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/stubs.c`
- **Purpose:** Stub XI backend implementations (not full functionality), mainly for builds like Xvfb/Xnest.
- **Key symbols/config:** `SetDeviceMode`, `SetDeviceValuators`, `ChangeDeviceControl`, `NewInputDeviceRequest`, `DeleteInputDeviceRequest`.
- **Dependencies:** XI stubs API, core device removal path.
- **Integration role:** Provides link-time defaults when DDX does not implement full XI device operations.
- **Risks/study notes:** Returns mostly `BadMatch/BadValue`; behavior is intentionally minimal and can surprise feature tests if used unintentionally.

## `sources/graphics/xserver/Xi/ungrdev.c`
- **Purpose:** Implements XI1 active `UngrabDevice`.
- **Key symbols/config:** `ProcXUngrabDevice`, timestamp checks against `currentTime` and `grabTime`, `grabtype == XI`.
- **Dependencies:** `dixLookupDevice`, device grab state.
- **Integration role:** Releases active XI1 grabs owned by requesting client.
- **Risks/study notes:** Silent no-op when conditions fail (time/owner/type mismatch), which is protocol-expected.

## `sources/graphics/xserver/Xi/ungrdev.h`
- **Purpose:** Prototypes for XI1 ungrab-device handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/ungrdevb.c`
- **Purpose:** Implements XI1 passive `UngrabDeviceButton`.
- **Key symbols/config:** temporary `Grab` via `AllocGrab`, `DeletePassiveGrabFromList`, `AllModifiersMask`.
- **Dependencies:** device/window lookup, modifier keyboard resolution.
- **Integration role:** Removes matching passive button grabs for client/window/device tuple.
- **Risks/study notes:** Modifier validation rejects unsupported bits unless `AnyModifier`; correct temporary grab fields are critical for matching deletion semantics.

## `sources/graphics/xserver/Xi/ungrdevb.h`
- **Purpose:** Prototypes for ungrab-device-button handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/ungrdevk.c`
- **Purpose:** Implements XI1 passive `UngrabDeviceKey`.
- **Key symbols/config:** Similar pattern to button variant; key-range validation against device XKB min/max.
- **Dependencies:** keyboard metadata, temporary `Grab` delete path.
- **Integration role:** Removes passive key grabs.
- **Risks/study notes:** Rejects invalid keycodes unless `AnyKey`; modifier mask validation same as button variant.

## `sources/graphics/xserver/Xi/ungrdevk.h`
- **Purpose:** Prototypes for ungrab-device-key handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/xiallowev.c`
- **Purpose:** Implements XI2 `XIAllowEvents` (thaw/replay/sync and touch accept/reject).
- **Key symbols/config:** `ProcXIAllowEvents`, mode switch (`XIReplayDevice`, `XISyncDevice`, `XIAcceptTouch`, etc.), XI2.2 request variant handling.
- **Dependencies:** client XI version private (`XIClientPrivateKey`), `AllowSome`, `TouchAcceptReject`, window lookup for touch modes.
- **Integration role:** Central control point for releasing queued/grabbed input and touch ownership decisions.
- **Risks/study notes:** Behavior depends on negotiated XI version; touch modes rejected for pre-2.2 clients.

## `sources/graphics/xserver/Xi/xiallowev.h`
- **Purpose:** Prototypes for XIAllowEvents request handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/xibarriers.c`
- **Purpose:** Implements XI pointer barriers: creation/destruction, motion constraint, release API, and master-device lifecycle hooks.
- **Key symbols/config:** `PointerBarrierType`, `PointerBarrierClient/Device`, `input_constrain_cursor`, `XICreatePointerBarrier`, `ProcXIBarrierReleasePointer`, `XIBarrierInit/Reset`.
- **Dependencies:** resource system, screen privates, `mieqEnqueue`, master/slave mapping (`GetMaster`), XFixes request structs.
- **Integration role:** Enforces directional screen-space barriers and emits internal barrier hit/leave events consumed by XI2 event flow.
- **Risks/study notes:** Algorithm is geometry-heavy and stateful (`hit/seen/event_id/release_event_id`), so regressions often appear as stuck-pointer or missing leave events; ownership checks on barrier IDs are security-critical.

## `sources/graphics/xserver/Xi/xibarriers.h`
- **Purpose:** Public barrier API/types/prototypes for XI subsystem.
- **Key symbols/config:** `struct PointerBarrier`, direction/blocking helpers, create/destroy/release/init hooks.
- **Integration role:** Shared contract between XI core and callers handling barrier requests.

## `sources/graphics/xserver/Xi/xichangecursor.c`
- **Purpose:** Implements XI2 `XIChangeCursor` (per-master-pointer cursor override).
- **Key symbols/config:** `ProcXIChangeCursor`, `ChangeWindowDeviceCursor`.
- **Dependencies:** device/window/resource lookup; requires master pointer device.
- **Integration role:** Lets clients set or clear cursor for a specific master pointer on a window.
- **Risks/study notes:** `None` cursor has root-window special case (`rootCursor`) vs non-root reset behavior.

## `sources/graphics/xserver/Xi/xichangecursor.h`
- **Purpose:** Prototypes for XI change-cursor handlers.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/xichangehierarchy.c`
- **Purpose:** Implements XI2 hierarchy mutation (`XIChangeHierarchy`) and hierarchy-changed event emission.
- **Key symbols/config:** `ProcXIChangeHierarchy`, helpers `add_master/remove_master/detach_slave/attach_slave`, `XISendDeviceHierarchyEvent`.
- **Dependencies:** device allocation/activation APIs, XTest virtual device helpers, barriers hooks (`XIBarrierNewMasterDevice`/`RemoveMasterDevice`), XACE access modes.
- **Integration role:** Core runtime reconfiguration path for master/slave topology.
- **Risks/study notes:** Operations are applied incrementally (not transactional), so partial changes can persist if later change entries fail; event flush strategy (`FLUSH/CHANGED`) is important for client consistency.

## `sources/graphics/xserver/Xi/xichangehierarchy.h`
- **Purpose:** Prototypes for hierarchy-change handler and event sender.
- **Integration role:** Interface between request dispatch and hierarchy/event subsystems.

## `sources/graphics/xserver/Xi/xigetclientpointer.c`
- **Purpose:** Implements XI2 `XIGetClientPointer`.
- **Key symbols/config:** `ProcXIGetClientPointer`, swapped reply `SRepXIGetClientPointer`.
- **Dependencies:** `dixLookupClient`, per-client `clientPtr` state.
- **Integration role:** Introspection endpoint for which master pointer a client uses.
- **Risks/study notes:** Returns `set` flag + `deviceid`; request field is interpreted as target client selector (`None` => self).

## `sources/graphics/xserver/Xi/xigetclientpointer.h`
- **Purpose:** Prototypes for get-client-pointer handlers/reply swap.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/xigrabdev.c`
- **Purpose:** Implements XI2 active `XIGrabDevice` and `XIUngrabDevice`.
- **Key symbols/config:** `ProcXIGrabDevice`, `ProcXIUngrabDevice`, mask parsing via `xi2mask_*`, grabtype `XI2`.
- **Dependencies:** `dixLookupDevice`, `GrabDevice`, `XICheckInvalidMaskBits`.
- **Integration role:** Modern active-grab mechanism with XI2 event masks and cursor support.
- **Risks/study notes:** For non-master devices, paired-device mode is forced async; size/mask validation is critical because mask is variable-length request payload.

## `sources/graphics/xserver/Xi/xigrabdev.h`
- **Purpose:** Prototypes for XI2 grab/ungrab handlers and swapped reply.
- **Integration role:** Dispatcher interface.

## `sources/graphics/xserver/Xi/xipassivegrab.c`
- **Purpose:** Implements XI2 passive grab/ungrab (`XIPassiveGrabDevice`, `XIPassiveUngrabDevice`) for button/key/enter/focus/touch/gesture begin.
- **Key symbols/config:** `ProcXIPassiveGrabDevice`, `ProcXIPassiveUngrabDevice`, `GrabParameters`, per-modifier result array `xXIGrabModifierInfo`.
- **Dependencies:** `xi2mask`, grab helpers (`GrabButton/GrabKey/GrabWindow/GrabTouchOrGesture`), `DeletePassiveGrabFromList`.
- **Integration role:** Main XI2 passive-grab API with per-modifier partial-failure reporting.
- **Risks/study notes:** Many protocol invariants (valid grab type, detail constraints, touch mode requirements) are enforced here; subtle unit consistency in mask length handling warrants careful review during changes.

## `sources/graphics/xserver/Xi/xipassivegrab.h`
- **Purpose:** Prototypes for XI2 passive grab/ungrab handlers and swap-reply function.
- **Integration role:** Dispatcher interface for passive-grab request family.

