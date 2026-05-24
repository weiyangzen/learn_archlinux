# Research: sources/virtualization-containers/qemu/migration/socket.c

Source group: `group-036518-e8d92b2c29c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/migration/rdma.c`
- **Purpose**: Implements RDMA transport for live migration, including connection setup, RAM block/chunk registration, control-message protocol, RDMA writes, and `QIOChannel` glue.
- **Important symbols/config**:
  - Protocol/version/caps: `RDMA_CONTROL_VERSION_CURRENT`, `RDMA_CAPABILITY_PIN_ALL`, `known_capabilities`.
  - Message/control types: `RDMAControlHeader`, `RDMARegister`, `RDMACompress`, `RDMARegisterResult`, `RDMA_CONTROL_*`.
  - Work request IDs/bit layout: `RDMA_WRID_*`, `qemu_rdma_make_wrid()`, bit masks/shifts.
  - Core state: `RDMAContext`, `RDMALocalBlock(s)`, `RDMADestBlock`, `QIOChannelRDMA`.
  - Tuning: `migrate_rdma_chunk_size()`, `RDMA_SIGNALED_SEND_MAX`, `RDMA_SEND_INCREMENT`, merge threshold via `rdma_merge_max()`.
- **Dependencies**: Deeply tied to QEMU migration core (`migration.h`, `ram.h`, `qemu-file.h`, stats, coroutine/main-loop) and rdma-core (`rdma_cma`, `ibverbs`); uses glib containers/bitmaps and QOM/QIO interfaces.
- **Integration role**:
  - Source path: `rdma_connect_outgoing()` → init/resolve/connect → `rdma_control_save_page()` for RAM path + QIO read/write for control/QEMUFile bytes.
  - Destination path: `rdma_connect_incoming()` + accept loop → `rdma_registration_handle()` for register/compress/unregister control operations.
  - Supports postcopy/return-path via paired `RDMAContext` and extra connection setup.
- **Risks / notable edge cases**:
  - Complex async ordering between SEND/RECV readiness and CQ polling; error propagation relies on `rdma->errored/received_error`.
  - Dynamic registration/unregistration races are mitigated with bitmaps but still intricate.
  - Endianness/packed-struct handling is manual and easy to regress.
  - Likely bug to verify: `qio_channel_rdma_shutdown()` reads `rdmaout = qatomic_rcu_read(&rioc->rdmain)` (appears should read `rdmaout`).
  - Memory registration error handling comments note ambiguity around `ibv_reg_mr()` and `errno`.
- **Study notes**:
  - Tracepoints are extensive; useful to reconstruct protocol sequencing.
  - Read alongside migration RAM iteration flow (`savevm`/`ram` modules) to understand when `REGISTER_*`/`RAM_BLOCKS_*` messages fire.

## `sources/virtualization-containers/qemu/migration/rdma.h`
- **Purpose**: Public RDMA migration interface and feature-gated stubs.
- **Important symbols/config**:
  - Entry points: `rdma_connect_outgoing()`, `rdma_connect_incoming()`.
  - Control phase constants: `RAM_CONTROL_SETUP`, `RAM_CONTROL_ROUND`, `RAM_CONTROL_FINISH`.
  - RDMA RAM-save return code: `RAM_SAVE_CONTROL_DELAYED`.
  - `CONFIG_RDMA` conditional exports real functions vs inline stubs.
- **Dependencies**: `qemu/sockets.h`, `system/memory.h`, `QEMUFile`/migration types.
- **Integration role**: Used by migration core to invoke RDMA-specific setup and RAM registration/save hooks while preserving non-RDMA builds.
- **Risks**: Stub behavior differs (`rdma_control_save_page()` asserts unreachable when RDMA disabled), so callers must gate correctly.
- **Study notes**: Good map of callable RDMA hooks from generic migration code.

## `sources/virtualization-containers/qemu/migration/savevm.c`
- **Purpose**: Main save/load VM state engine for migration and snapshots, including section framing, command channel handling, device iteration, and postcopy control flow.
- **Important symbols/config**:
  - Command protocol: `enum qemu_vm_cmd` (`MIG_CMD_*`) + `mig_cmd_args` length validation.
  - Registry/state structures: `SaveState`, `SaveStateEntry`, handler queue and priority insertion/removal.
  - Configuration VMState sections: machine name, `target_page_bits`, selected capabilities, UUID.
  - Core flows: `qemu_savevm_state_*`, `qemu_loadvm_state_*`, command handlers (`loadvm_process_command`).
  - Snapshot/QMP paths: `save_snapshot()`, `load_snapshot()`, snapshot job drivers.
- **Dependencies**: Broad dependency hub across migration, RAM/postcopy, VMState, block layer, job framework, replay/runstate, QAPI.
- **Integration role**:
  - Outgoing migration: emits stream header/config/sections/commands; coordinates iterative vs non-iterative device save.
  - Incoming migration: parses section stream, dispatches command handlers, validates compatibility, coordinates postcopy transitions/recovery.
  - Snapshot subsystem reuses the same serialization/deserialization machinery.
- **Risks / notable edge cases**:
  - Strict stream framing/length checks; malformed commands/sections abort load.
  - Compatibility hazards around device IDs/instance IDs/versioning and capability mismatch.
  - Postcopy recovery path is complex (pause/reconnect/resume/request replay), high concurrency sensitivity.
  - Uses both error returns and global migration error propagation; callers must preserve both.
- **Study notes**:
  - Start with `qemu_savevm_state()` and `qemu_loadvm_state()` top-level flows.
  - Then follow command handlers (`POSTCOPY_*`, `PACKAGED`, return-path commands) for runtime behavior.

## `sources/virtualization-containers/qemu/migration/savevm.h`
- **Purpose**: Public API/constants for savevm stream format and migration save/load orchestration.
- **Important symbols/config**:
  - Stream magic/version and section markers: `QEMU_VM_FILE_MAGIC`, `QEMU_VM_SECTION_*`, `QEMU_VM_COMMAND`, footer marker.
  - Exported control functions for setup/iterate/complete/cleanup, postcopy commands, and load entry points.
- **Dependencies**: `migration/register.h` and migration core types.
- **Integration role**: Contract layer between migration core/device code and savevm implementation.
- **Risks**: ABI-like sensitivity; marker/command constants must stay stable for compatibility.
- **Study notes**: Use as the index before diving into `savevm.c`.

## `sources/virtualization-containers/qemu/migration/socket.c`
- **Purpose**: Plain socket transport backend for migration channels (outgoing connect, incoming listener/accept, cleanup).
- **Important symbols/config**:
  - Async connect callbacks: `socket_outgoing_migration()`, `socket_send_channel_create()`.
  - Incoming listener flow: `socket_connect_incoming()`, `socket_accept_incoming_migration()`.
  - Shared outgoing address cache: `outgoing_args.saddr`.
  - Channel count selection based on `migrate_multifd()` / `migrate_postcopy_preempt()`.
- **Dependencies**: QIO socket/listener, migration channel APIs, socket QAPI types.
- **Integration role**: Supplies connected `QIOChannelSocket` objects into generic migration channel machinery (`migration_channel_connect_outgoing/process_incoming`).
- **Risks**:
  - Global `outgoing_args` state could be fragile across repeated attempts if lifecycle changes.
  - Extra incoming connections are dropped once all channels are present.
  - Zero-copy send capability is validated only when requested.
- **Study notes**: Read with `channel.c` to see how accepted/connected channels are classified (main/multifd/return path).

## `sources/virtualization-containers/qemu/migration/socket.h`
- **Purpose**: Header for socket migration transport entry points.
- **Important symbols/config**: `socket_send_channel_create`, `socket_connect_incoming`, `socket_connect_outgoing`, `socket_cleanup_outgoing_migration`.
- **Dependencies**: `io/channel.h`, `io/task.h`, `qemu/sockets.h`.
- **Integration role**: Minimal interface consumed by migration transport selection logic.
- **Risks**: Small surface; correctness mostly in `socket.c`.
- **Study notes**: Use as quick reference for transport lifecycle hooks.

## `sources/virtualization-containers/qemu/migration/tls.c`
- **Purpose**: TLS upgrade/handshake support for migration channels (incoming and outgoing), including credential resolution and endpoint validation.
- **Important symbols/config**:
  - Credential lookup/validation: `migration_tls_get_creds()`, `migrate_tls_creds()`, endpoint checks.
  - Handshake paths: `migration_tls_channel_process_incoming()`, `migration_tls_channel_connect()`.
  - Optional helpers: `migration_tls_client_create()`, `migration_tls_channel_end()`, `migrate_channel_requires_tls_upgrade()`.
  - Enables concurrent I/O feature for postcopy/return-path.
- **Dependencies**: QCrypto TLS creds, QIO TLS channel, migration options/state.
- **Integration role**: Wraps an existing transport channel (e.g., socket) with TLS before handing it to migration channel processing.
- **Risks**:
  - Misconfigured object IDs or wrong credential object types fail migration early.
  - Endpoint mismatch (client/server creds) is explicitly rejected.
  - Async handshake failures must propagate correctly to migration error state.
- **Study notes**: Pair with migration options (`tls-creds`, `tls-hostname`, `tls-authz`) to understand runtime behavior.

## `sources/virtualization-containers/qemu/migration/tls.h`
- **Purpose**: Public TLS migration helpers and TLS-upgrade predicate.
- **Important symbols/config**: incoming/outgoing TLS setup functions, TLS channel bye, `migrate_channel_requires_tls_upgrade()`.
- **Dependencies**: `io/channel.h`, `io/channel-tls.h`.
- **Integration role**: Interface layer used by transport/channel orchestration code.
- **Risks**: None beyond keeping call order correct (wrap before using channel for migration payload).
- **Study notes**: Small API; implementation details all in `tls.c`.

