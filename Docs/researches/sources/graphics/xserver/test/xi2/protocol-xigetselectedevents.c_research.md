# Research: sources/graphics/xserver/test/xi2/protocol-xigetselectedevents.c

Source group: `group-022530-5b0e65cdfb84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/test/xi2/protocol-common.c`
- **Purpose:** Shared XI2 test harness setup: fake screen/windows/clients/devices plus link-time wrappers for server functions used across protocol tests.
- **Important symbols/config:** `init_simple()`, `init_devices()`, `init_client()`, `init_window()`, global `devices/screen/root/window`, wrapper hooks (`WriteToClient`, `XISetEventMask`, `AddResource`, `GrabButton`, `dixLookupWindow`, `dixLookupClient`).
- **Dependencies:** Deeply tied to Xorg DIX internals (`inputInfo`, `screenInfo`, `XInputExtensionInit`, `SyncExtensionInit`, private keys, sprite internals).
- **Integration role:** Establishes deterministic minimal server state so request/reply tests can call `Proc*`/`SProc*` handlers without full server bootstrap.
- **Risks:** Heavy global mutable state; leak-prone test allocations (`spriteTrace`, `WindowOptRec`) by design; assumes device IDs/classes/order; `TestPointerProc` appears to overwrite `axes_labels[0/1]` (likely typo replacing REL_X/Y with scroll labels).
- **Study notes:** Read this first; most other test files assume `init_simple()` semantics and wrapper behavior.

## `sources/graphics/xserver/test/xi2/protocol-common.h`
- **Purpose:** Shared constants/macros/types for XI2 protocol tests.
- **Important symbols/config:** `reply_check_defaults`, `request_init`, IDs (`CLIENT_WINDOW_ID`, `ROOT_WINDOW_ID`, etc.), sprite defaults, `struct devices`, exported globals/function declarations.
- **Dependencies:** Xorg structs from `scrnintstr.h`, `windowstr.h`, `exevents.h`; `tests.h` wrapping infra.
- **Integration role:** Normalizes request/reply boilerplate and common fixture identity across tests.
- **Risks:** Macro-heavy assertions can hide subtle per-test deviations; fixed IDs/counters may conflict if harness changes.
- **Study notes:** Keep macro expansion in mind when tracing failures (`sequenceNumber`, `length` expectations come from here).

## `sources/graphics/xserver/test/xi2/protocol-eventconvert.c`
- **Purpose:** Validates internal-event to XI2 wire-event conversion and byte-swapping for multiple event families.
- **Important symbols/config:** `EventToXI2`, `XI2EventSwap`; validators for `xXIRawEvent`, `xXIDeviceEvent`, `xXIDeviceChangedEvent`, `xXITouchOwnershipEvent`, `xXIBarrierEvent`; uses fixed-point conversion checks (`double_to_fp1616/fp3232`).
- **Dependencies:** Event internals (`eventstr.h`, `eventconvert.h`, `inpututils.h`, XI2 protocol structs).
- **Integration role:** Guards protocol ABI correctness (field mapping, lengths, masks, class payload layout, endian path).
- **Risks:** Very assert-driven and broad fuzz-style loops; potential logic bug in `XIDeviceChanged` validator default branch (`assert(1)` won’t fail on invalid class type); relies on exact struct packing/limits.
- **Study notes:** If conversion regressions appear, isolate by event type helper first, then swapped-path assertions.

## `sources/graphics/xserver/test/xi2/protocol-xigetclientpointer.c`
- **Purpose:** Tests `XIGetClientPointer` request/reply behavior for valid/invalid windows and client-pointer resolution rules.
- **Important symbols/config:** `reply_XIGetClientPointer`, `request_XIGetClientPointer`, `test_data.cp_is_set/dev`, explicit `Proc*` and `SProc*` calls.
- **Dependencies:** `xigetclientpointer.h`, common harness globals (`client_window`, `devices`).
- **Integration role:** Verifies server reports pointer assignment from either target window client or requesting client (`None` window case).
- **Risks:** Depends on mocked `dixLookupClient`; swapped-path mutates request in place; assumes stable semantics of `clientPtr`.
- **Study notes:** Good reference for dual-path (normal/swapped) request scaffolding and errorValue assertions.

## `sources/graphics/xserver/test/xi2/protocol-xigetselectedevents.c`
- **Purpose:** Tests `XIGetSelectedEvents` reply structure and mask filtering behavior.
- **Important symbols/config:** Two-stage reply intercept (`reply_*` then `reply_*_data`), `test_data.mask[][]`, override of `AddResource` to bypass resource side-effects.
- **Dependencies:** `xiselectev.h`, event mask APIs (`XISetEventMask`), shared fake windows/devices.
- **Integration role:** Confirms stored per-device masks are returned correctly and non-existent device masks are omitted.
- **Risks:** Assumes small known device-id range (`assert(mask->deviceid < 6)`); in-place byte swapping can make repeated calls fragile without reset.
- **Study notes:** Comments explain an important historical rule: do not swap `req->length` in these tests because `SProc` no longer restores it.

## `sources/graphics/xserver/test/xi2/protocol-xipassivegrabdevice.c`
- **Purpose:** Exercises `XIPassiveGrabDevice` validation and partial-grab status reporting.
- **Important symbols/config:** `override_GrabButton` fails odd modifiers to force per-modifier status payload checks; tests invalid device/type/detail/mask and valid modifier arrays.
- **Dependencies:** `xipassivegrab.h`, `GrabButton` wrapper, XI2 grab enums.
- **Integration role:** Validates both request parsing and multi-part reply correctness (`num_modifiers` + `xXIGrabModifierInfo[]`).
- **Risks:** Mutable request buffer reused across swap paths; careful re-init needed after length tests (already done once); assumptions about status semantics of odd/even modifiers are test-local.
- **Study notes:** Useful pattern for validating split replies and synthetic backend failure injection.

## `sources/graphics/xserver/test/xi2/protocol-xiquerydevice.c`
- **Purpose:** Verifies `XIQueryDevice` reply content for all-devices, all-master-devices, specific IDs, and bad IDs.
- **Important symbols/config:** Reply/data split handlers; strict per-device assertions for use/attachment/class counts; scroll class increment checks tied to `protocol-common.c`.
- **Dependencies:** `xiquerydevice.h`, XKB internals for keycode ranges, shared device fixture construction.
- **Integration role:** End-to-end check that server exports expected device topology and class metadata.
- **Risks:** Hard-codes IDs 2..5 and class counts; brittle if fixture or XI class generation changes; swapped path swaps request `length` (unlike some newer tests).
- **Study notes:** Cross-file coupling is intentional: this test depends on `SetScrollValuator(...2.4, 3.5...)` from common setup.

## `sources/graphics/xserver/test/xi2/protocol-xiquerypointer.c`
- **Purpose:** Tests `XIQueryPointer` validity rules and coordinate/window fields in reply.
- **Important symbols/config:** Reply/data hooks, `test_data.dev/win`, sprite-based coordinate assertions, device acceptance matrix (master pointer or floating slave pointer).
- **Dependencies:** `xiquerypointer.h`, sprite setup from common harness.
- **Integration role:** Ensures pointer queries map to fake root/client windows and proper fixed-point coordinates.
- **Risks:** Relies on fixture sprite/window geometry constants; large loop over invalid device IDs increases runtime.
- **Study notes:** Demonstrates expected behavior difference between querying root vs child window (`child`/`win_x`/`win_y`).

## `sources/graphics/xserver/test/xi2/protocol-xiqueryversion.c`
- **Purpose:** Tests XI2 version negotiation semantics and repeated-query behavior for one client.
- **Important symbols/config:** `request_XIQueryVersion`, `reply_XIQueryVersion`, `reply_XIQueryVersion_multiple`, global `XIVersion`, private `XIClientPrivateKey` checks.
- **Dependencies:** `xiqueryversion.h`, extension globals/private storage.
- **Integration role:** Confirms minimum version gate (`<2.0 => BadValue`), min(client,server) negotiation, and monotonic/per-client version behavior.
- **Risks:** Integer encoding uses `major*1000+minor` heuristic for comparisons (fine for test ranges, not general semantic versioning).
- **Study notes:** The “multiple” test captures a subtle contract: wire reply may downgrade per call, but internal stored client version must not be lowered once raised.

## `sources/graphics/xserver/test/xi2/protocol-xiselectevents.c`
- **Purpose:** Stress-tests `XISelectEvents` validation over mask counts, lengths, bits, and device/window constraints.
- **Important symbols/config:** `request_XISelectEvent`, helper `_set_bit/_clear_bit` for touch/gesture triplets, `request_XISelectEvents_masks` wide parameter sweep.
- **Dependencies:** `xiselectev.h`, event bit macros/constants, common fixtures.
- **Integration role:** Front-line parser/validator coverage for complex variable-length request payloads.
- **Risks:** Very broad loops (`num_masks` up to 1000 and many bit iterations) can be slow; comments indicate legacy swap-length behavior pitfalls; huge static request buffer.
- **Study notes:** `_set_bit/_clear_bit` encode protocol coupling where selecting one touch/gesture endpoint implies group bits.

## `sources/graphics/xserver/test/xi2/protocol-xisetclientpointer.c`
- **Purpose:** Validates `XISetClientPointer` device/window acceptance rules.
- **Important symbols/config:** `request_XISetClientPointer`, checks for `BadDevice` on non-master-pointer choices, `None` window handling, errorValue checks.
- **Dependencies:** `xisetclientpointer.h`, shared `client_window` and fake device topology.
- **Integration role:** Confirms only master pointer assignment is effective and keyboard IDs do not set client pointer.
- **Risks:** Reuses mutable request across swapped calls; semantics depend on lookup wrapper behavior for window IDs.
- **Study notes:** Includes explicit check that selecting VCK still leaves client pointer on VCP (important XI2 rule).

## `sources/graphics/xserver/test/xi2/protocol-xiwarppointer.c`
- **Purpose:** Tests `XIWarpPointer` validation and resulting cursor-position calls.
- **Important symbols/config:** Overrides `screen.SetCursorPosition` with assertion stub; tests device constraints, bad windows, and signed fixed-point deltas.
- **Dependencies:** `xiwarppointer.h`, shared sprite/screen setup.
- **Integration role:** Ensures request parsing and coordinate transform path reaches cursor movement hook correctly.
- **Risks:** Source-region (`src_x/y`) behavior not fully covered (`FIXME` present); mutates request in place for swapped path.
- **Study notes:** Good targeted test for verifying 16.16 interpretation of `dst_x/dst_y` positive/negative offsets.

## `sources/graphics/xserver/test/xi2/xi2.c`
- **Purpose:** Unit test for `XI2Mask` utility container behavior (allocate/set/get/zero/merge/free).
- **Important symbols/config:** `xi2mask_new_with_size`, `xi2mask_set`, `xi2mask_get_one_mask`, `xi2mask_zero`, `xi2mask_merge`; sets fake `inputInfo.all_devices` and `all_master_devices`.
- **Dependencies:** `inpututils.h` mask API, `inputstr.h` global input state.
- **Integration role:** Validates core mask bookkeeping used by higher-level XI2 event-selection logic.
- **Risks:** Assumes mask size supports test bit positions (`i`, `i*2`); global `inputInfo` mutation may affect adjacent tests if not isolated by framework.
- **Study notes:** Small but foundational; failures here can cascade into `XISelectEvents`/`XIGetSelectedEvents` behavior.

