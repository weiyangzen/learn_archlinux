# Research: sources/virtualization-containers/libvirt/src/access/viraccessdriverpolkit.h

Source group: `group-029581-8ce2d20d5634`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/access/meson.build`
- **Purpose:** Builds the `src/access` static library, wires ACL-related code generation, and conditionally enables polkit integration/policy installation.
- **Important symbols/config:**
  - `access_sources` baseline drivers: `viraccessperm.c`, manager, `nop`, `stack`.
  - `foreach name : [ 'remote', 'qemu', 'lxc' ]` generates ACL headers/sources/symbol maps via `gendispatch_prog` from `src/remote/*_protocol.x`.
  - `polgen` always generates `org.libvirt.api.policy.in` (even without polkit/libvirtd) for syntax/po tooling.
  - `WITH_POLKIT` adds `viraccessdriverpolkit.c`; `WITH_LIBVIRTD` installs merged `org.libvirt.api.policy`.
- **Dependencies:** `gendispatch_prog`, `genpolkit_prog`, Python, i18n/po infrastructure, `src_dep`, `conf_inc_dir`.
- **Integration role:** Produces `virt_access` static lib, exports generated ACL headers through `access_dep`, contributes symbol files to global `generated_sym_files`.
- **Risks:** Enum/protocol changes can desync generated ACL code or symbol exports if regeneration paths break; conditional build flags can hide polkit behavior differences.
- **Study notes:** This is the build-time “hub” for ACL metadata flow: `viraccessperm.h` + RPC protocol specs drive generated checks and policy artifacts.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessdriver.h`
- **Purpose:** Defines the access-driver interface contract (`virAccessDriver`) and per-resource check callback signatures.
- **Important symbols/config:**
  - Callback typedefs for all resource types (`Connect`, `Domain`, `Network`, `Secret`, `Storage*`, etc.).
  - Driver lifecycle hooks: `setup`, `cleanup`.
  - `privateDataLen` enables per-driver private manager storage allocation.
- **Dependencies:** `access/viraccessmanager.h` plus many object defs transitively from manager header.
- **Integration role:** Common ABI used by concrete drivers (`nop`, `polkit`, `stack`) and invoked by `viraccessmanager.c`.
- **Risks:** Adding new permission/resource categories requires synchronized interface expansion across all drivers.
- **Study notes:** Return convention is implicit here, explicit in manager API: `-1 error`, `0 deny`, `1 allow`.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessdrivernop.c`
- **Purpose:** Implements a no-op access driver that always authorizes.
- **Important symbols/config:**
  - `accessDriverNop` with `.name = "none"`.
  - All `check*` functions return `1`.
- **Dependencies:** `viraccessdrivernop.h` (and thus driver interface).
- **Integration role:** Fallback/default permissive backend selectable by manager.
- **Risks:** Security fail-open if used unintentionally in production; no auditing/decision detail.
- **Study notes:** Useful for testing/minimal deployments; it fully satisfies driver interface without setup/cleanup.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessdrivernop.h`
- **Purpose:** Declares external symbol `accessDriverNop`.
- **Important symbols/config:** `extern virAccessDriver accessDriverNop;`
- **Dependencies:** `access/viraccessdriver.h`.
- **Integration role:** Allows manager driver registry to reference the no-op implementation.
- **Risks:** None beyond linking/registration correctness.
- **Study notes:** Thin declaration-only header.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessdriverpolkit.c`
- **Purpose:** Implements polkit-backed authorization checks for all libvirt resource permission classes.
- **Important symbols/config:**
  - `VIR_ACCESS_DRIVER_POLKIT_ACTION_PREFIX = "org.libvirt.api"`.
  - `virAccessDriverPolkitFormatAction()` builds action IDs and converts `_` to `-`.
  - `virAccessDriverPolkitGetCaller()` extracts PID/start-time/UID from `virIdentity`.
  - `virAccessDriverPolkitCheck()` calls `virPolkitCheckAuth(..., attrs, false)` and maps result: `0->allow`, `-2->deny`, else error.
  - `accessDriverPolkit` driver object with full `check*` coverage.
- **Dependencies:** `virpolkit`, `viridentity`, `virerror`, `virlog`, UUID formatting helpers, permission enum-to-string converters.
- **Integration role:** Primary policy-enforced backend when `WITH_POLKIT` is enabled; consumes attribute key/value context per object type for fine-grained rules.
- **Risks:** Caller identity resolution failures become access errors; attribute key naming must match policy expectations; action name normalization (`_`→`-`) can cause mismatch if not mirrored in policy generation.
- **Study notes:** Secret checks branch on `usage_type` to expose different context attrs; `VIR_SECRET_USAGE_TYPE_LAST` handled as enum-range error.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessdriverpolkit.h`
- **Purpose:** Declares external symbol `accessDriverPolkit`.
- **Important symbols/config:** `extern virAccessDriver accessDriverPolkit;`
- **Dependencies:** `viraccessdriver.h`.
- **Integration role:** Included by manager when `WITH_POLKIT` is set.
- **Risks:** Build-time gating only; runtime availability depends on compiled registry.
- **Study notes:** Header typo in comment (“polkited”) is cosmetic.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessdriverstack.c`
- **Purpose:** Implements a composite/stacked access driver that evaluates multiple child managers.
- **Important symbols/config:**
  - Private state: dynamic `virAccessManager **managers` + length.
  - `virAccessDriverStackAppend()` appends child manager pointers.
  - Each `check*` loops all children and **does not short-circuit**.
  - Aggregation rule: start `ret=1`; any deny sets `0` unless error already seen; any error sets `-1` (dominant).
- **Dependencies:** `viraccessdriverstack.h`, `viralloc.h`, manager check APIs, object unref.
- **Integration role:** Enables policy composition (e.g., multiple drivers) through one manager instance.
- **Risks:** Full fan-out on every check adds latency; “error dominates deny” may mask denials during fault conditions; ownership/ref expectations must match caller lifecycle.
- **Study notes:** Cleanup unreferences all child managers and frees vector; append does not visibly ref child in this file, so creation path behavior matters.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessdriverstack.h`
- **Purpose:** Declares stack driver and append API.
- **Important symbols/config:**
  - `void virAccessDriverStackAppend(virAccessManager *manager, virAccessManager *child);`
  - `extern virAccessDriver accessDriverStack;`
- **Dependencies:** `access/viraccessdriver.h`.
- **Integration role:** Used by manager stack constructor.
- **Risks:** API assumes caller passes valid stack manager instance.
- **Study notes:** Minimal interface; behavior defined in `.c`.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessmanager.c`
- **Purpose:** Core orchestration layer for access control driver lifecycle, selection, default manager, and check dispatch.
- **Important symbols/config:**
  - `struct _virAccessManager` holds lockable object base, `drv`, and `privateData`.
  - Driver registry: `accessDriverNop` and conditional `accessDriverPolkit`.
  - Constructors: `virAccessManagerNew(name)`, `virAccessManagerNewStack(names)`, internal `virAccessManagerNewDriver`.
  - Global default manager: `virAccessManagerDefault` with get/set APIs.
  - `virAccessManagerSanitizeError()` converts backend internal errors into generic `ACCESS_DENIED` message.
- **Dependencies:** object system (`virobject`), alloc/error/log/thread infra, concrete drivers, compile flag `WITH_POLKIT`.
- **Integration role:** Single entrypoint used by higher libvirt layers to perform permission checks independent of backend implementation.
- **Risks:** Global default manager is process-global mutable state; sanitizing errors improves security but reduces caller diagnosability; stack constructor error path depends on child manager ownership semantics.
- **Study notes:** Each `Check*` method is a thin logged dispatcher plus sanitization wrapper.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessmanager.h`
- **Purpose:** Public-ish manager API declaration for creating/selecting access managers and running checks.
- **Important symbols/config:**
  - Factory APIs for named and stacked managers.
  - `virAccessManagerGetPrivateData()` exposes driver-private block.
  - Explicit return contract for all `Check*`: `-1/0/1`.
- **Dependencies:** identity and all relevant `conf/*` resource definition headers, plus permission enums.
- **Integration role:** Type/ABI boundary between drivers and resource-handling subsystems.
- **Risks:** Broad header dependencies increase compile coupling; private-data accessor can weaken encapsulation if misused.
- **Study notes:** Header centralizes all resource-specific check function signatures.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessperm.c`
- **Purpose:** Implements enum-to-string mappings for all ACL permission enums.
- **Important symbols/config:**
  - `VIR_ENUM_IMPL(...)` for Connect/Domain/Interface/Network/NetworkPort/NodeDevice/NWFilter/NWFilterBinding/Secret/StoragePool/StorageVol.
  - String tokens (e.g., `"search_domains"`, `"open_graphics"`, `"data_write"`) feed policy/action naming and logging.
- **Dependencies:** `viraccessperm.h` and `VIR_ENUM_IMPL` machinery.
- **Integration role:** Provides `*TypeToString()` converters consumed by polkit driver and likely ACL generation paths.
- **Risks:** Any mismatch between enum ordering and string lists breaks semantic mapping; policy/action generation depends on these exact names.
- **Study notes:** Keep in sync with `viraccessperm.h` and generated policy/check artifacts.

### FILE: `sources/virtualization-containers/libvirt/src/access/viraccessperm.h`
- **Purpose:** Canonical ACL permission taxonomy with rich per-permission metadata comments.
- **Important symbols/config:**
  - Defines all permission enums per resource type.
  - Embedded doc annotations (`@desc`, `@message`, `@anonymous`) appear designed for policy/document generation tooling.
  - Declares enum conversion APIs via `VIR_ENUM_DECL(...)`.
- **Dependencies:** `internal.h`, `virenum.h`.
- **Integration role:** Source-of-truth for access semantics across runtime checks, generated policy templates, and string conversion.
- **Risks:** Changes ripple across generated polkit policy, check scripts (`check-aclperms`), and driver logic; anonymous-access markers are security-sensitive metadata.
- **Study notes:** This file plus `viraccessperm.c` forms the stable ACL vocabulary; update both together and re-run generation/tests.

