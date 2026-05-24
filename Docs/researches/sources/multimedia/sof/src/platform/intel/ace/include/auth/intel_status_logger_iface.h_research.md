# Research: sources/multimedia/sof/src/platform/intel/ace/include/auth/intel_status_logger_iface.h

Source group: `group-026007-b79a5be521eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/intel/ace/include/auth/intel_auth_api.h`

**Purpose**
- Thin inline wrapper layer over an Auth API callback table for Intel ACE platform code.
- Hides direct vtable/callback usage behind convenience functions (`auth_api_init`, `auth_api_busy`, etc.).

**Important symbols / configuration**
- `AUTH_API_CALLBACKS_ADDR (0x162000 + 0x140)`: fixed memory address used to locate a `struct auth_api_ctx *` callback provider.
- Wrapper entry points map 1:1 to function pointers in `ctx->auth_api` and `ctx->version_api`.
- `auth_api_init()` additionally copies `version_api` and `auth_api` from the callback source into caller `ctx` before invoking `init`.

**Dependencies**
- `#include <sof/auth_api_iface.h>` for `auth_api_ctx`, API sub-interfaces, enums (`auth_image_type`, `auth_phase`, `auth_result`), and version struct.
- Implicit dependency on platform memory layout correctness at `AUTH_API_CALLBACKS_ADDR`.

**Integration role**
- Bridge between platform boot/authentication flow and dynamically provided Auth implementation.
- Supplies common call surface used by callers without exposing raw callback-table lookup each time.
- Supports status logging integration through `auth_api_register_status_logger` / `unregister`.

**Risks / sharp edges**
- Hard-coded address is fragile: wrong mapping or stale firmware layout can cause invalid pointer dereference early in boot.
- No null checks on callback pointers (`auth_api_callbacks`, `ctx->auth_api`, methods); failures become crashes.
- Inline-only header means behavior is replicated at each include site; ABI/layout mismatches in included interfaces are high impact.
- Comment typo/inconsistency (`AuthApi::UnregisterStatusLogger`) hints mixed C/C++ provenance; worth verifying generated binaries across toolchains.

**Study notes**
- Track where `AUTH_API_CALLBACKS_ADDR` is populated and by whom (ROM, bootloader, previous stage).
- Verify `auth_api_ctx` ownership/lifetime contract across stages.
- Compare this wrapper against `sof/auth_api_iface.h` to confirm required init order and threading/polling expectations (`busy`/`result` semantics).

---

### `sources/multimedia/sof/src/platform/intel/ace/include/auth/intel_status_logger_api.h`

**Purpose**
- Minimal inline adapter for Status Logger operations, forwarding to callbacks in `status_logger_ctx.cb`.

**Important symbols / configuration**
- Wrapper functions: `sts_log_init`, `sts_log_cleanup`, `sts_log_report_error`, `sts_log_set_boot_state`, `sts_log_set_wait_state`, `sts_log_set_module`.
- Header guard uses `INTEL_STATUS_LOGGER_API` (without `_H`), consistent internally but atypical naming.

**Dependencies**
- `stdint.h` for `uint32_t`.
- `intel_status_logger_iface.h` for `status_logger_ctx` and callback signatures.

**Integration role**
- Offers stable call points for code that emits boot/wait/module/error status, decoupled from concrete logger backend.
- Likely used by auth/boot components to report progress and fatal conditions through a pluggable sink.

**Risks / sharp edges**
- No defensive checks before callback invocation; uninitialized `ctx` or missing callback methods will crash.
- `sts_log_init` ignores returned status code from callback (wrapper return type is `void`), potentially dropping initialization errors.

**Study notes**
- Confirm whether callers are expected to validate logger readiness elsewhere.
- Check whether any implementation relies on `init` error handling that this wrapper currently hides.

---

### `sources/multimedia/sof/src/platform/intel/ace/include/auth/intel_status_logger_iface.h`

**Purpose**
- Defines the Status Logger callback interface and context object used as C-style polymorphism.

**Important symbols / configuration**
- `struct status_logger_iface` callback set:
  - `init`, `cleanup`
  - `report_error`
  - `set_boot_state`
  - `set_wait_state`
  - `set_module`
- `struct status_logger_ctx { struct status_logger_iface cb; };`
- Struct attributes: `__packed __aligned(4)` on `status_logger_iface`, enforcing layout constraints.

**Dependencies**
- `stdint.h` for fixed-width integer types.
- Compiler support/macros for `__packed` and `__aligned(4)` (likely from broader build environment headers).

**Integration role**
- Contract between generic status-reporting callers and platform-specific logger implementation.
- Enables explicit function pointer assignment instead of C++ inheritance (design note explains toolchain/codegen issue).

**Risks / sharp edges**
- Packed/aligned ABI is sensitive; mismatch across compilation units or toolchains can corrupt callback layout.
- Function-pointer interface provides no versioning field here; compatibility must be enforced externally.
- `report_error` comment says “Halts execution,” but interface cannot enforce this behavior—implementation-dependent.

**Study notes**
- Locate concrete implementations populating `status_logger_ctx.cb` to verify all callbacks are assigned.
- Validate that packing/alignment attributes are consistently defined across the full firmware build.
- Check whether there is an out-of-band version/feature negotiation for logger interface evolution.

