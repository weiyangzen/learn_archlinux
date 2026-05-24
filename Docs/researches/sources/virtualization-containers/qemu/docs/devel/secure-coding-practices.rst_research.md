# Research: sources/virtualization-containers/qemu/docs/devel/secure-coding-practices.rst

Source group: `group-036166-372e0cf006ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/docs/devel/multi-thread-tcg.rst`
- **Purpose**: Design notes for MTTCG in system emulation (one host thread per vCPU), including correctness/perf constraints under concurrency.
- **Important symbols/config**: `TCGCPUOps::mttcg_supported`, `TCGCPUOps::guest_default_memory_order`, fallback via `--accel tcg,thread=single`, incompatibility with `--icount`; core data structures `tb_jmp_cache`, `tb_ctx.htable`, `l1_map`, `PageDesc`, `tb->jmp_lock`.
- **Dependencies**: TCG backend/frontend memory model support, QHT hash table, atomic ops (`cmpxchg`, atomic jump patching), BQL for shared hardware state, TLB synchronization helpers (`tlb_flush_*_all_cpus_synced`).
- **Integration role**: Connects translation, TB invalidation, TLB coherence, MMIO/BQL serialization, and guest memory ordering into a coherent multi-vCPU execution model.
- **Risks**: Locking mistakes in TB invalidation/list manipulation, over-serialization (BQL/flush waits), memory ordering bugs across guest/host models, atomic-width mismatch fallback correctness (`EXCP_ATOMIC` path).
- **Study notes**: Follow hot-path lock avoidance strategy; trace where barriers are emitted (`tcg_gen_mb`, `tcg_optimize`), and where cross-vCPU synchronization is forced.

### `sources/virtualization-containers/qemu/docs/devel/multiple-iothreads.rst`
- **Purpose**: How to run code in `IOThread` event loops (outside implicit main-loop/BQL assumptions).
- **Important symbols/config**: `-object iothread,id=...`, `AioContext`, legacy API blacklist (`qemu_aio_*`, `timer_new_ms`, `qemu_bh_new`), replacements (`aio_*` family), `aio_bh_schedule_oneshot`, `AIO_WAIT_WHILE`.
- **Dependencies**: Main loop/event loop internals, block layer context migration (`bdrv_try_change_aio_context`, `bdrv_get_aio_context`), drained sections (`bdrv_drained_begin/end`), notifier APIs.
- **Integration role**: Enables scaling and latency improvements by moving I/O work from main loop to per-thread contexts while preserving synchronization rules.
- **Risks**: Deadlocks/crashes from legacy APIs in IOThreads, missing reentrancy guards (`MemReentrancyGuard`), incorrect assumptions during `AioContext` migration.
- **Study notes**: Audit code for implicit-main-loop calls; convert to explicit `AioContext` plumbing first.

### `sources/virtualization-containers/qemu/docs/devel/pci.rst`
- **Purpose**: Entry point to PCI subsystem API docs.
- **Important symbols/config**: `.. kernel-doc:: include/hw/pci/pci.h`.
- **Dependencies**: Sphinx kernel-doc extraction and `include/hw/pci/pci.h` comment quality.
- **Integration role**: Documentation bridge from devel manual to authoritative header-level API.
- **Risks**: If header docs drift or are sparse, this page provides little guidance.
- **Study notes**: Read `include/hw/pci/pci.h` directly for real API surface.

### `sources/virtualization-containers/qemu/docs/devel/qapi-code-gen.rst`
- **Purpose**: Full spec for QAPI schema language, compatibility policy, and generated C code artifacts.
- **Important symbols/config**: Top-level forms (`ENUM/STRUCT/UNION/ALTERNATE/COMMAND/EVENT`, `INCLUDE`, `PRAGMA`), conditionals (`if`/`all`/`any`/`not`), feature flags (`deprecated`, `unstable`), command flags (`allow-oob`, `allow-preconfig`, `coroutine`, `gen:false`), introspection (`query-qmp-schema`).
- **Dependencies**: `scripts/qapi-gen.py`, visitor framework, QObject/QDict/QMP dispatcher, tracing hooks, schema modular includes.
- **Integration role**: Defines management-plane ABI contract (QMP/QGA) and codegen pipeline (types, visitors, commands, events, introspection).
- **Risks**: ABI breakage from schema edits (mandatory args/removals), misuse of `gen:false`, unsafe OOB handlers (no BQL, fast-lock-only), coroutine + nested loop deadlocks.
- **Study notes**: Treat compatibility section as change-control policy; check generated file families (`qapi-types`, `qapi-visit`, `qapi-commands`, `qapi-events`, `qapi-introspect`) when reviewing schema patches.

### `sources/virtualization-containers/qemu/docs/devel/qapi-domain.rst`
- **Purpose**: Reference for custom Sphinx QAPI domain syntax used by generated/manual QAPI docs.
- **Important symbols/config**: Domain implementation `docs/sphinx/qapi_domain.py`, producer `docs/sphinx/qapidoc.py`; directives (`qapi:command`, `qapi:event`, `qapi:enum`, `qapi:object`, `qapi:alternate`, `qapi:module`, `qapi:namespace`); field lists (`:arg:`, `:memb:`, `:value:`, `:feat:`, `:error:`, `:return:`).
- **Dependencies**: Sphinx domain/object-description system and info-field parsing classes (`Field`, `GroupedField`, `TypedField`).
- **Integration role**: Makes QAPI docs linkable, typed, and cross-referenceable across modules/namespaces.
- **Risks**: Field-list typos rejected unless allowlisted; ambiguous links without namespace/module context; Sphinx-version option alias changes.
- **Study notes**: For doc bugs, inspect both source comments and generated rST/domain resolution rules.

### `sources/virtualization-containers/qemu/docs/devel/qdev-api.rst`
- **Purpose**: Entry point to qdev API reference.
- **Important symbols/config**: `.. kernel-doc:: include/hw/core/qdev.h`.
- **Dependencies**: Kernel-doc comments in `qdev.h`.
- **Integration role**: Routes readers from conceptual docs to concrete device API definitions.
- **Risks**: Header/doc mismatch; conceptual gaps if kernel-doc coverage is thin.
- **Study notes**: Pair with `qom.rst` and `qom-api.rst` for lifecycle/object context.

### `sources/virtualization-containers/qemu/docs/devel/qom-api.rst`
- **Purpose**: Entry point to QOM API reference.
- **Important symbols/config**: `.. kernel-doc:: include/qom/object.h`.
- **Dependencies**: Kernel-doc extraction from `object.h`.
- **Integration role**: API anchor for QOM primitives referenced by device model docs.
- **Risks**: Same as other kernel-doc stubs: quality depends on header annotations.
- **Study notes**: Use with `qom.rst` (conceptual) for complete understanding.

### `sources/virtualization-containers/qemu/docs/devel/qom.rst`
- **Purpose**: Conceptual and practical guide to QOM type system, inheritance, interfaces, and device lifecycle.
- **Important symbols/config**: `TypeInfo`, `type_register_static`, `type_init`, `OBJECT_DECLARE_*`, `OBJECT_DEFINE_*`, `module_obj()`, class hooks (`class_init`), device hooks (`realize`, `unrealize`), `user_creatable`.
- **Dependencies**: QOM core, qdev/device model, bus hierarchy, hotplug handlers.
- **Integration role**: Foundation for most device implementations; standardizes type macros and method override patterns.
- **Risks**: Incorrect parent method chaining, lifecycle misuse (`realize`/`unrealize`), interface misuse (stateful interface structs), macro misuse causing class/layout errors.
- **Study notes**: Follow macro-based declarations/definitions unless unusual class behavior is required.

### `sources/virtualization-containers/qemu/docs/devel/rcu.rst`
- **Purpose**: RCU synchronization model and QEMU-specific APIs/patterns.
- **Important symbols/config**: `rcu_read_lock/unlock`, `synchronize_rcu`, `call_rcu1/call_rcu/g_free_rcu`, `qatomic_rcu_read`, `qatomic_rcu_set`, thread registration APIs, guard macros (`RCU_READ_LOCK_GUARD`, `WITH_RCU_READ_LOCK_GUARD`).
- **Dependencies**: Atomic memory ordering discipline, updater-side serialization (often BQL/mutex/BH), quiescent-state reporting.
- **Integration role**: High-performance read-mostly synchronization for shared structures and deferred reclamation.
- **Risks**: Violating publish/traverse ordering assumptions, missing thread register/unregister, premature reclamation, lock+RCU interaction pitfalls.
- **Study notes**: Focus on removal-vs-reclamation split; use provided patterns for refcount hybrid and resizable arrays.

### `sources/virtualization-containers/qemu/docs/devel/replay.rst`
- **Purpose**: Deterministic execution record/replay architecture for QEMU.
- **Important symbols/config**: Requires `icount`; serialization lock `replay_mutex_lock`; checkpoints; replay-aware BH APIs (`replay_bh_schedule_event`); block replay (`blkreplay`); log event taxonomy (`EVENT_*`, `REPLAY_ASYNC_EVENT_*`).
- **Dependencies**: Device models logging nondeterministic inputs, clock wrappers, block/network/input/char subsystems, VM save/restore correctness.
- **Integration role**: Cross-cutting determinism layer for debugging/reverse execution and reproducibility.
- **Risks**: Deadlocks from lock-order violations (BQL vs replay lock), nondeterministic device behavior leaking through, incomplete VM state migration/load logic.
- **Study notes**: Verify any new async or clock-driven behavior is replay-instrumented and checkpoint-synchronized.

### `sources/virtualization-containers/qemu/docs/devel/reset.rst`
- **Purpose**: Resettable interface semantics, APIs, and multi-phase reset ordering.
- **Important symbols/config**: `resettable_assert_reset/release_reset/reset`, `ResetType` variants (`COLD`, `SNAPSHOT_LOAD`, `WAKEUP`, S390-specific), phase callbacks (`enter/hold/exit`), `resettable_class_set_parent_phases`, `resettable_is_in_reset`, `resettable_change_parent`.
- **Dependencies**: BQL requirement for control calls, device/bus reset hierarchy, machine reset flow (`qemu_system_reset_request`, `qemu_devices_reset`).
- **Integration role**: Provides deterministic reset ordering across object trees and multiple reset controllers.
- **Risks**: Assert/release imbalance, side effects in wrong phase, unsupported migration-in-reset, parent-change misuse during reset phases.
- **Study notes**: Keep local-state init in `enter`; cross-object signaling in `hold/exit`; preserve parent phase chaining.

### `sources/virtualization-containers/qemu/docs/devel/rust.rst`
- **Purpose**: Status and practices for writing Rust code/devices in QEMU.
- **Important symbols/config**: MSRV `1.83.0`; Meson-first build with cargo-assisted workflows (`make clippy/rustdoc/rustfmt`, `meson devenv`); crate map (`common`, `bql`, `hw/core`, `qom`, etc.); module maturity table.
- **Dependencies**: Meson + rustc integration, generated bindings (`*-sys` crates, bindgen metadata), workspace `Cargo.toml/Cargo.lock`, BQL-aware interior mutability types (`BqlCell`, `BqlRefCell`).
- **Integration role**: Enables safe-Rust device development while preserving C/QOM interoperability.
- **Risks**: UB from invalid `&mut` reconstruction across shared QOM references, lock-safety mistakes when marking `Send/Sync`, crate-version drift between Meson subprojects and Cargo lock.
- **Study notes**: Prefer `&self` + interior mutability for QOM objects; follow existing binding idioms and procedural-macro patterns.

### `sources/virtualization-containers/qemu/docs/devel/s390-cpu-topology.rst`
- **Purpose**: QMP/QAPI behavior for s390 CPU topology and polarization control.
- **Important symbols/config**: `query-cpus-fast` extended fields (`drawer/book/socket/core`, `dedicated`, `entitlement`), `set-cpu-topology`, event `CPU_POLARIZATION_CHANGE`, query `query-s390x-cpu-polarization`.
- **Dependencies**: s390 CPU model properties (`ctop=on`), QMP event/command handling, topology config from `-smp` and per-CPU `-device`.
- **Integration role**: Management-plane interface for runtime topology/polarization administration.
- **Risks**: Operator misconfiguration of dedication/entitlement in response to guest requests; partial argument updates rely on prior state.
- **Study notes**: `core-id` is mandatory in `set-cpu-topology`; unspecified fields are sticky.

### `sources/virtualization-containers/qemu/docs/devel/s390-dasd-ipl.rst`
- **Purpose**: Explains real s390 DASD IPL flow and QEMU workaround for vfio-ccw prefetch constraint.
- **Important symbols/config**: IPL stages (READ IPL, IPL1, IPL2, final `LPSW`), CCW chaining/TIC behavior, ORB prefetch bit limitation, custom chain-splitting algorithm for READ+TIC sequences.
- **Dependencies**: Kernel vfio-ccw channel emulation behavior, BIOS-side channel program orchestration.
- **Integration role**: Bridges architectural boot protocol with practical virtualization limitations.
- **Risks**: Any change in kernel prefetch behavior or channel-program assumptions can break boot sequencing; dynamic IPL2 handling is fragile.
- **Study notes**: Key workaround principle is forced refetch by breaking chains and re-issuing start-subchannel.

### `sources/virtualization-containers/qemu/docs/devel/secure-coding-practices.rst`
- **Purpose**: Security-focused coding/audit guidance for QEMU C code and emulated device surfaces.
- **Important symbols/config**: Report path via Security Process wiki; logging invalid guest accesses with `qemu_log_mask(LOG_GUEST_ERROR, ...)` and `-d guest_errors`; `null-co` caveat (`read-zeroes=on` for security research).
- **Dependencies**: Device model robustness, migration state validation, concurrency-safe guest RAM handling.
- **Integration role**: Baseline threat-model guidance spanning device emulation, migration, and tooling.
- **Risks**: Unvalidated guest input, TOCTOU on guest memory, unsafe async register sequences, trusting migration streams.
- **Study notes**: Treat all external/guest/migration data as untrusted; copy guest descriptors before processing.

### `sources/virtualization-containers/qemu/docs/devel/stable-process.rst`
- **Purpose**: Criteria and workflow for QEMU stable backports/releases.
- **Important symbols/config**: Stable branch cadence (latest major), nomination via `Cc: qemu-stable@nongnu.org`, review/release-candidate loop on `qemu-devel`.
- **Dependencies**: Maintainer triage, mailing-list workflow, backport validation.
- **Integration role**: Governance process to move critical/regression fixes into stable series.
- **Risks**: Missing `Cc` can delay inclusion; backport conflicts may require maintainer tweaks needing author verification.
- **Study notes**: For already-merged fixes, nominate by replying in-thread and cc stable + relevant maintainers.

### `sources/virtualization-containers/qemu/docs/devel/style.rst`
- **Purpose**: Canonical coding style and safety/idiom guidance for QEMU C code.
- **Important symbols/config**: 4-space indent/no tabs, brace/declaration rules, include order (`qemu/osdep.h` first), type usage (`hwaddr`, `vaddr`, etc.), banned allocators (`malloc/free` family), preferred APIs (`g_new`, `pstrcpy`, `snprintf`), QOM/QEMU guard idioms.
- **Dependencies**: `scripts/checkpatch.pl`, GLib APIs, compiler features (GCC/Clang cleanup attrs), QEMU-specific helper libraries.
- **Integration role**: Shared baseline for readability, portability, correctness, and review consistency.
- **Risks**: Violating allocator/string/error-handling rules can introduce security and portability bugs; style drift increases review friction.
- **Study notes**: Pay special attention to sections on undefined behavior assumptions, error propagation rules, and guard/auto-cleanup patterns.

