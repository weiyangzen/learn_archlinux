# Research: sources/gaming/wine/dlls/hidparse.sys/hidparse.sys.spec

Source group: `group-018876-1d6e9db05e0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/hidparse.sys/Makefile.in`

- **Purpose**: Build definition for Wine’s `hidparse.sys` native-style module (HID parser driver shim).
- **Important symbols/configuration**:
  - `MODULE = hidparse.sys`, `IMPORTLIB = hidparse`
  - `IMPORTS = ntoskrnl` (kernel-style APIs expected)
  - `PARENTSRC = ../hid` (shares source context with HID subsystem)
  - `EXTRADLLFLAGS = -Wl,--subsystem,native` (built as native subsystem binary, not normal user DLL)
  - `SOURCES`: `hidp.c`, `hidparse.sys.spec`, `main.c`
- **Dependencies**: Wine build system + `ntoskrnl` import set; source-level coupling to parent HID code.
- **Integration role**: Declares the module boundary and links parser entrypoints into Wine’s HID stack.
- **Risks**:
  - Native subsystem flag and kernel import expectations can diverge from user-mode assumptions.
  - `hidp.c` is required for full behavior but not visible in this work item, so API completeness cannot be judged here.
- **Study notes**:
  - Next check should inspect `hidp.c` for actual implementations of non-parser `HidP_*` APIs declared in `.spec`.

---

### `sources/gaming/wine/dlls/hidparse.sys/hidparse.sys.spec`

- **Purpose**: Export map defining callable `HidP_*` and loader entrypoints for `hidparse.sys`.
- **Important symbols/configuration**:
  - Loader exports: `DllInitialize`, `DllUnload` (both `stub`).
  - Implemented/exported stdcall parser APIs include:
    - `HidP_GetCollectionDescription`, `HidP_FreeCollectionDescription`
    - `HidP_GetCaps`, `HidP_GetButtonCaps`, `HidP_GetValueCaps`, usage/value getters/setters, report init, etc.
  - Several APIs are explicitly `stub` (e.g., `HidP_GetExtendedAttributes`, `HidP_SetScaledUsageValue`, multiple usage-diff/power/i8042 helpers).
- **Dependencies**: ABI contract against Windows HID parser API surface.
- **Integration role**: Controls what external callers can bind to and which functions are currently placeholders.
- **Risks**:
  - Stubbed exports may satisfy load-time linking but fail functional expectations at runtime.
  - Behavior parity depends on whether callers hit implemented vs stubbed paths.
- **Study notes**:
  - Map each non-stub symbol to code locations (`main.c`/`hidp.c`) to build an implementation coverage matrix.

---

### `sources/gaming/wine/dlls/hidparse.sys/main.c`

- **Purpose**: Core HID report-descriptor parser and collection-description builder; constructs preparsed HID metadata structures used by higher-level `HidP_*` queries.
- **Important symbols/configuration**:
  - **Tag/bitfield enums** mirror HID spec item types/tags (`TAG_MAIN_*`, `TAG_GLOBAL_*`, `TAG_LOCAL_*`, `INPUT_*` flags).
  - **State model**: `struct hid_parser_state` tracks global/local parse state, collection stack, caps arrays, per-report bit lengths.
  - **Key parser helpers**:
    - `parse_global_push/pop`, `parse_local_usage*`, `parse_new_collection`, `parse_end_collection`, `parse_new_value_caps`.
    - `reset_local_items()` preserves global/collection context while clearing local items.
  - **Allocation/build pipeline**:
    - `parse_descriptor()` parses raw descriptor bytes into intermediate state.
    - `build_preparsed_data()` allocates `hid_preparsed_data` via `ExAllocatePool`, populates caps and collection-node graph.
    - `parse_top_level_collections()` splits descriptor by TLC boundaries.
  - **Exported entrypoints implemented here**:
    - `HidP_GetCollectionDescription()`
    - `HidP_FreeCollectionDescription()`
    - `DriverEntry()` (returns `STATUS_SUCCESS`)
- **Dependencies**:
  - Kernel/DDK headers: `wdm.h`, `hidpddi.h`
  - Wine internals: `wine/hid.h`, debug/list helpers
  - Kernel-style allocators: `ExAllocatePool`, `ExFreePool`
- **Integration role**:
  - Produces canonical preparsed data and report-ID tables consumed by other HID parsing/query APIs in this module.
  - Bridges raw report descriptors to structured caps/collection metadata expected by HID class consumers.
- **Risks**:
  - Hard limits (`256` report IDs/usages arrays) are fixed-size; malformed/extreme descriptors risk overflow paths and early failure.
  - Many parse failures return generic `HIDP_STATUS_INTERNAL_ERROR`, reducing diagnosability.
  - Some HID features are explicitly unimplemented (`delimiter`, unknown item types logged as `FIXME`), so compatibility gaps remain.
  - Parser correctness depends on subtle bit/usage bookkeeping (`start_bit`, array vs variable semantics), making regression risk high.
- **Study notes**:
  - Validate edge cases: nested collections, push/pop underflow, zero `report_count`, large usage ranges, mixed report IDs.
  - Compare generated `hid_preparsed_data` layout/semantics against Windows behavior for game controllers and composite HID devices.
  - Trace-level debug helpers (`debug_print_preparsed`) are useful for descriptor-by-descriptor differential testing.

