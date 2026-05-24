# Research: sources/virtualization-containers/qemu/migration/yank_functions.c

Source group: `group-036519-f34f5ca4d1e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/migration/trace-events`
- **Purpose:** Central tracepoint manifest for migration subsystem observability (save/load state, precopy/postcopy, RAM dirties, multifd, RDMA, channel setup, TLS, COLO, CPR, block bitmap, dirtyrate, throttling).
- **Important symbols/config:** Event names map to generated `trace_*` helpers; grouped by implementation files (`savevm.c`, `vmstate.c`, `ram.c`, `migration.c`, etc.). Format strings define runtime log payloads.
- **Dependencies:** QEMU tracing infrastructure (`docs/devel/tracing.rst`, generated trace headers/sources, selected trace backend).
- **Integration role:** Provides low-overhead instrumentation hooks used throughout migration code paths for debugging, performance tuning, and failure triage.
- **Risks:** Trace format/argument mismatch can mislead diagnostics (e.g., suspicious `%ud` literals, signed/unsigned format inconsistencies). Wide event surface can add noise if trace filters are not scoped.
- **Study notes:** Read alongside migration state machine and vmstate loader/saver flow; trace names are effectively a map of migration control phases.

## FILE: `sources/virtualization-containers/qemu/migration/trace.h`
- **Purpose:** Thin include wrapper exposing migration trace helpers.
- **Important symbols/config:** `#include "trace/trace-migration.h"` (generated artifact from `trace-events`).
- **Dependencies:** Build-time trace code generation.
- **Integration role:** Single include point used by migration C files to call `trace_*`.
- **Risks:** Build breakage if generated header missing/out-of-sync.
- **Study notes:** No logic here; behavior is entirely defined in `trace-events` and tracing backend config.

## FILE: `sources/virtualization-containers/qemu/migration/vfio-stub.c`
- **Purpose:** Stub implementation when VFIO migration support is unavailable/disabled.
- **Important symbols/config:** `migration_populate_vfio_info()`, `migration_reset_vfio_bytes_transferred()` are no-ops.
- **Dependencies:** `migration.h` and `MigrationInfo` type only.
- **Integration role:** Preserves link-time API compatibility across builds without VFIO migration backend.
- **Risks:** Silent no-op can hide expectations in callers if build config is misunderstood.
- **Study notes:** Compare with real `vfio.c` to see feature-gated behavior delta.

## FILE: `sources/virtualization-containers/qemu/migration/vfio.c`
- **Purpose:** VFIO-specific migration reporting glue.
- **Important symbols/config:** `migration_populate_vfio_info()` allocates `info->vfio` and sets `transferred`; guarded by `vfio_migration_active()`. `migration_reset_vfio_bytes_transferred()` forwards reset call.
- **Dependencies:** `qapi-types-migration.h`, `hw/vfio/vfio-migration.h`, GLib allocation.
- **Integration role:** Feeds VFIO transfer metrics into generic migration info surfaces (QMP/user-visible stats path).
- **Risks:** Heap allocation per info population path must align with ownership/freeing expectations in `MigrationInfo` lifecycle.
- **Study notes:** Track where `MigrationInfo` is serialized/freed to confirm no leaks/double-frees.

## FILE: `sources/virtualization-containers/qemu/migration/vmstate-types.c`
- **Purpose:** Implements `VMStateInfo` serializers/deserializers for primitive and container field types used by migration save/load streams.
- **Important symbols/config:** `vmstate_info_*` for ints/bool/buffer/bitmap/fd/pointer marker/tmp wrappers and container types (`qtailq`, `gtree`, `qlist`). Handles version checks and error propagation.
- **Dependencies:** `QEMUFile` read/write API, VMState core (`vmstate_load_vmsd`/`vmstate_save_vmsd`), migration mode (`MIG_MODE_CPR_EXEC`), GLib containers, trace hooks.
- **Integration role:** Type backend consumed by `VMStateField.info` entries across devices/subsystems; foundational for compatibility of migration wire format.
- **Risks:** Memory ownership on partial load failures (container elements allocated incrementally), portability assumptions (pointer-sized direct keys), and strict version gating can abort migration on schema mismatch.
- **Study notes:** Focus on special cases: FD handling for CPR mode, pointer markers for nullable pointer arrays, and direct-key vs structured-key `GTree` encoding.

## FILE: `sources/virtualization-containers/qemu/migration/vmstate.c`
- **Purpose:** Core VMState interpreter that walks `VMStateDescription` schemas to save/load object state with versioning, optional fields, arrays, pointers, subsections, and hooks.
- **Important symbols/config:** `vmstate_load_vmsd`, `vmstate_save_vmsd_v`, `vmstate_field_exists`, `vmstate_n_elems`, `vmstate_size`, `vmstate_load_next`, subsection load/save helpers, pre/post load/save hook adapters, JSON descriptor emission.
- **Dependencies:** `migration/vmstate.h`, `savevm.h`, `qemu-file`, `json-writer`, trace helpers, error API.
- **Integration role:** Main migration serialization engine used by device/global state definitions throughout QEMU.
- **Risks:** Complex pointer-array auto-allocation/marker protocol is error-prone; malformed subsection handling intentionally stops scanning in some cases (important to reason about boundary between “no subsection” vs “invalid subsection”); GNU C pointer arithmetic assumptions reduce strict portability.
- **Study notes:** Build mental model in this order: field existence/version checks -> element iteration -> field codec -> subsection recursion -> post hooks; then inspect how errors set stream status and propagate.

## FILE: `sources/virtualization-containers/qemu/migration/xbzrle.c`
- **Purpose:** Implements XBZRLE delta encoding/decoding for page migration compression.
- **Important symbols/config:** `xbzrle_encode_buffer`, `xbzrle_decode_buffer`; optional AVX-512BW accelerated encoder (`CONFIG_AVX512BW_OPT`) with runtime dispatch via `cpuinfo_init()`.
- **Dependencies:** `uleb128_*` helpers, host CPU feature detection, optional `<immintrin.h>` intrinsics.
- **Integration role:** Compression primitive used in RAM migration path to reduce transferred bytes for mostly-similar pages.
- **Risks:** Tight bounds/alignment logic; fallback encoder asserts alignment assumptions; AVX path has subtle mask/residual handling where off-by-one bugs would corrupt stream or overrun output.
- **Study notes:** Validate invariant: encoded stream alternates `zrun` and `nzrun`; decode rejects malformed zero-length/non-progressing runs.

## FILE: `sources/virtualization-containers/qemu/migration/xbzrle.h`
- **Purpose:** Public interface for XBZRLE encode/decode routines.
- **Important symbols/config:** Function declarations for `xbzrle_encode_buffer()` and `xbzrle_decode_buffer()`.
- **Dependencies:** Consumed by migration RAM code paths.
- **Integration role:** Boundary between migration logic and compression implementation.
- **Risks:** API uses raw pointers/length ints; callers must enforce alignment/capacity assumptions expected by implementation.
- **Study notes:** Keep header and implementation contracts synchronized when changing buffer semantics.

## FILE: `sources/virtualization-containers/qemu/migration/yank_functions.c`
- **Purpose:** Registers/unregisters migration I/O channels with QEMU “yank” framework for emergency interruption.
- **Important symbols/config:** `migration_yank_iochannel()`, `migration_ioc_register_yank()`, `migration_ioc_unregister_yank()`, `migration_ioc_unregister_yank_from_file()`.
- **Dependencies:** `QIOChannel` shutdown feature detection, `qemu/yank.h`, `qemu_file_get_ioc()`.
- **Integration role:** Operational safety hook allowing admin-triggered teardown of blocking migration channels.
- **Risks:** Correct pairing of register/unregister is required to avoid stale yank handlers; behavior depends on channel supporting shutdown feature.
- **Study notes:** Understand where migration channels are created/destroyed to verify lifecycle correctness around yank registration.

## FILE: `sources/virtualization-containers/qemu/migration/yank_functions.h`
- **Purpose:** Declarations for migration yank helper functions, plus brief API doc for channel yank behavior.
- **Important symbols/config:** Prototypes for channel/file registration management and yank callback.
- **Dependencies:** Types `QIOChannel` and `QEMUFile` via includers.
- **Integration role:** Shared interface for migration transport code to opt into yank.
- **Risks:** Missing required forward includes in consumers can cause type/prototype mismatch if include ordering is wrong.
- **Study notes:** Use with channel lifecycle code; callback semantics are “shutdown both directions.”

