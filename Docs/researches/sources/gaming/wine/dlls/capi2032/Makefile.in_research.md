# Research: sources/gaming/wine/dlls/capi2032/Makefile.in

Source group: `group-018507-2ee7ce5fa1aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/capi2032/Makefile.in`
- **Purpose:** Build definition for Wine’s `capi2032` module split across PE-side DLL (`capi2032.dll`) and Unix-side helper (`capi2032.so`).
- **Important symbols/configuration:**
  - `MODULE = capi2032.dll`
  - `UNIXLIB = capi2032.so`
  - `IMPORTLIB = capi2032`
  - `UNIX_LIBS = $(CAPI20_LIBS)`, `UNIX_CFLAGS = $(CAPI20_CFLAGS)` tie build to external CAPI20 headers/libs.
  - `SOURCES = cap20wxx.c unixlib.c`
- **Dependencies:** Build-time CAPI20 toolchain variables (`CAPI20_LIBS/CFLAGS`) and Wine’s dual PE/Unix build system.
- **Integration role:** Declares the two-part thunk architecture: Win32 exports in `cap20wxx.c`, Unix implementation in `unixlib.c`.
- **Risks:** Misconfigured `CAPI20_*` flags will compile-link fail or silently disable functionality depending on configure-time behavior.
- **Study notes:** This file is the top-level map of the module’s boundary to native CAPI20.

### `sources/gaming/wine/dlls/capi2032/cap20wxx.c`
- **Purpose:** Win32-facing implementation of `capi2032.dll` exported APIs; mostly thin wrappers forwarding to Unix calls.
- **Important symbols/configuration:**
  - `CAPI_CALL(func, params)` -> `WINE_UNIX_CALL(unix_##func, params)`
  - `DllMain` initializes Unix-call bridge via `__wine_init_unix_call()`.
  - Exported functions: `CAPI_REGISTER`, `CAPI_RELEASE`, `CAPI_PUT_MESSAGE`, `CAPI_GET_MESSAGE`, `CAPI_WAIT_FOR_SIGNAL`, `CAPI_GET_*`, `CAPI_INSTALLED`, `CAPI_MANUFACTURER`.
  - `CAPI_MANUFACTURER` is stubbed (`FIXME`, returns `0x1109`).
  - `CAPI_GET_MANUFACTURER` rewrites `"AVM"` prefix to `"AVM-GmbH"`.
- **Dependencies:** `unixlib.h` param structs/enums, Wine debug macros, Wine Unix call runtime.
- **Integration role:** PE ABI adapter layer; keeps Windows calling conventions and marshals arguments for Unix-side execution.
- **Risks:**
  - No local pointer validation before dereference in trace paths (e.g., output pointers used after call).
  - Manufacturer string rewrite uses `strcpy` on caller buffer; assumes sufficient size.
  - Behavior relies on Unix side for error semantics.
- **Study notes:** This file is mostly policy-free forwarding, except legacy compatibility tweak (`AVM` -> `AVM-GmbH`) and unimplemented manufacturer command.

### `sources/gaming/wine/dlls/capi2032/capi2032.spec`
- **Purpose:** Defines exported ordinal/name/stdcall ABI for `capi2032.dll`.
- **Important symbols/configuration:**
  - Ordinals `1..10` map primary CAPI APIs.
  - Ordinal `99` reserved for `CAPI_MANUFACTURER`.
  - Signatures mirror wrapper prototypes (`long`, `ptr` arguments).
- **Dependencies:** Must stay consistent with `cap20wxx.c` function names/signatures.
- **Integration role:** Contract layer for Windows binaries expecting CAPI 2.0 DLL exports by ordinal/name.
- **Risks:** Any mismatch between `.spec` and C implementations can cause runtime stack/call corruption or missing-entry failures.
- **Study notes:** Ordinal stability is likely compatibility-critical for legacy telecom/ISDN applications.

### `sources/gaming/wine/dlls/capi2032/unixlib.c`
- **Purpose:** Unix-side implementation table for Wine Unix calls, bridging to native `capi20_*` library APIs.
- **Important symbols/configuration:**
  - Includes optional native headers: `<linux/capi.h>`, `<capi20.h>`.
  - Static handlers: `capi_register`, `capi_release`, `capi_put_message`, `capi_get_message`, etc.
  - `__wine_unix_call_funcs[]` dispatch table order must match `enum capi20_funcs`.
  - `C_ASSERT(ARRAYSIZE(...) == unix_funcs_count)` enforces dispatch completeness.
  - Error mapping examples: manufacturer/version/serial convert boolean failure to `0x1108`.
  - `capi_get_message` has explicit `FIXME` about buffer allocation/copying strategy.
- **Dependencies:** Native CAPI20 runtime (`capi20_register`, `capi20_get_version`, etc.), Wine unixlib ABI, shared param structs from `unixlib.h`.
- **Integration role:** Core functional bridge to host telephony stack; this is where actual operations happen.
- **Risks:**
  - `MessageBufferSize` from register params is ignored on Unix side.
  - `capi_get_message` TODO suggests potential lifetime/ownership/memory-safety ambiguity.
  - Return-code normalization is partial; mixed raw passthrough vs translated errors.
- **Study notes:** Most correctness risk is here, especially buffer ownership and exact CAPI error-code compatibility.

### `sources/gaming/wine/dlls/capi2032/unixlib.h`
- **Purpose:** Shared ABI contract between PE-side wrappers and Unix-side handlers.
- **Important symbols/configuration:**
  - Parameter structs for each Unix call (`register_params`, `get_version_params`, etc.).
  - `enum capi20_funcs` defines call IDs (`unix_register` ... `unix_isinstalled`, `unix_funcs_count`).
  - Includes Wine base types (`windef.h`, `winternl.h`) and unixlib interface (`wine/unixlib.h`).
- **Dependencies:** Consumed by both `cap20wxx.c` and `unixlib.c`; tightly coupled to dispatch table order.
- **Integration role:** Prevents ad-hoc marshaling; provides stable shared layout across Wine’s PE/Unix boundary.
- **Risks:**
  - Enum order is positional protocol; reordering without synchronized table updates breaks calls.
  - Raw pointers in structs (`PVOID*`, `char*`) depend on correct boundary handling and object lifetime.
- **Study notes:** Treat this as the canonical marshaling schema; changes require careful dual-side review plus dispatch index audit.

