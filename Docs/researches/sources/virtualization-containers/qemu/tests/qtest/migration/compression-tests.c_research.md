# Research: sources/virtualization-containers/qemu/tests/qtest/migration/compression-tests.c

Source group: `group-036901-e3b7b6495684`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qtest/migration/Makefile`
- **Purpose:** Orchestrates generation of per-arch migration guest payload headers from assembly sources.
- **Key symbols/config:** `TARGET_LIST` (`i386 aarch64 s390x ppc64`), `SRC_PATH`, exported `__note` auto-generated header preamble.
- **Dependencies:** Subdirectory make targets per architecture (`-C $@`).
- **Integration role:** Build-time support for `bootfile.c` embedded blobs (`a-b-*` headers).
- **Risks:** Cross-build fragility (`CROSS_PREFIX`), stale generated headers if assembly changed but make not re-run.
- **Study notes:** Generation happens in subdirs; top-level `clean` loops all targets.

### `sources/virtualization-containers/qemu/tests/qtest/migration/bootfile.c`
- **Purpose:** Creates/deletes runtime guest boot image file used by migration tests.
- **Key symbols/config:** `bootpath`, `bootfile_create()`, `bootfile_delete()`, arch dispatch to `x86_bootsect`, `s390x_elf`, `ppc64_kernel`, `aarch64_kernel`; `SYM_suspend_me` patch for x86.
- **Dependencies:** Generated headers from per-arch build outputs; GLib helpers; `ARM_TEST_MAX_KERNEL_SIZE`.
- **Integration role:** Central boot payload provisioning for `framework.c` VM launch.
- **Risks:** Global mutable static buffer edits (x86 suspend byte), single global `bootpath` not thread-safe, asserts on unknown arch.
- **Study notes:** x86 enforces exact 512-byte boot sector; aarch64 size guard prevents overlap with test RAM window.

### `sources/virtualization-containers/qemu/tests/qtest/migration/bootfile.h`
- **Purpose:** Shared constants/API between C tests and assembly guest workload.
- **Key symbols/config:** per-arch memory ranges (`*_TEST_MEM_START/END`), `TEST_MEM_PAGE_SIZE`, ARM UART/kernel constraints, `MIGRATION_GUEST_CODE` gating under `__ASSEMBLER__`.
- **Dependencies:** Included by both C and asm.
- **Integration role:** Defines memory contract used by workload generation and RAM consistency checks.
- **Risks:** Range mismatch with guest code or machine memory layout can invalidate migration dirtying assumptions.
- **Study notes:** Header carefully hides C declarations from assembler consumers.

### `sources/virtualization-containers/qemu/tests/qtest/migration/colo-tests.c`
- **Purpose:** COLO migration qtests (primary/secondary failover, checkpoint timing, multifd variants).
- **Key symbols/config:** `test_colo_common()`, `MIGRATION_CAPABILITY_X_COLO`, `RETURN_PATH`, `oob`, `-snapshot`, `x-checkpoint-delay`.
- **Dependencies:** migration framework + QMP helpers + replication build support (`CONFIG_REPLICATION` at header level).
- **Integration role:** Exercises production-like COLO failover path including OOB yank and heartbeat-loss commands.
- **Risks:** Event-order sensitivity (`STOP`/`RESUME` loops), relies on expected stderr noise suppression.
- **Study notes:** Both source/target run concurrently; snapshot mode avoids RW image conflicts.

### `sources/virtualization-containers/qemu/tests/qtest/migration/compression-tests.c`
- **Purpose:** Verifies migration compression modes (zlib/zstd/qatzip/qpl/uadk) and xbzrle path.
- **Key symbols/config:** `set_multifd_compression()`, per-method start hooks, conditional compile guards (`CONFIG_ZSTD`, etc.), `MIGRATION_CAPABILITY_MULTIFD`.
- **Dependencies:** migration framework/QMP; build-time compression feature toggles.
- **Integration role:** Feature coverage for parameter plumb-through and successful migration under each codec.
- **Risks:** Sparse smoke coverage by default (only zlib), full-set behavior varies with host/build features.
- **Study notes:** xbzrle test marks `live=true` and `iterations=2` to force meaningful delta rounds.

### `sources/virtualization-containers/qemu/tests/qtest/migration/cpr-tests.c`
- **Purpose:** Tests CPR modes: `cpr-reboot`, `cpr-transfer` (including deferred incoming), `cpr-exec`.
- **Key symbols/config:** mode hooks (`migrate_set_parameter_str(..., "mode", ...)`), custom channel JSON, `defer_target_connect`, `cpr-exec-command`.
- **Dependencies:** QMP, QAPI object JSON handling, env tmpfs, KVM-gated registration.
- **Integration role:** Validates non-standard migration orchestration where destination connection timing differs.
- **Risks:** Complex channel setup and FD passing can race; `cpr-exec` argument normalization is brittle string manipulation.
- **Study notes:** `test_transfer()` appends CPR channel only to outgoing set, explicitly not migrate-incoming args.

### `sources/virtualization-containers/qemu/tests/qtest/migration/file-tests.c`
- **Purpose:** Migration-to-file coverage: plain, offset, mapped-ram, multifd, fdset, O_DIRECT, fd leak checks.
- **Key symbols/config:** `FILE_TEST_OFFSET`, `test_file_connect_outgoing_fd_leak()`, fdset add/remove hooks, mapped-ram + multifd capabilities.
- **Dependencies:** `/proc/<pid>/fd` on Linux-like systems, optional `_WIN32` exclusions, `probe_o_direct_support()`.
- **Integration role:** Ensures file backend semantics and resource hygiene across variants.
- **Risks:** Platform-specific assumptions (`/dev/full`, fdset paths), potential fdset reuse leaks if cleanup hook skipped.
- **Study notes:** Has both smoke and full-set paths; checks bad offset parsing (`0x20M`) yields QMP error.

### `sources/virtualization-containers/qemu/tests/qtest/migration/framework.c`
- **Purpose:** Core migration test harness: VM launch args, capabilities, lifecycle, dirty-memory synchronization, common precopy/postcopy/file flows.
- **Key symbols/config:** `MigrateStart`, `MigrateCommon` handling; `MAGIC_OFFSET`/`MAGIC_MARKER`; `migrate_start()/migrate_end()`; memory backend selection; `wait_for_serial()`.
- **Dependencies:** bootfile subsystem, QMP helpers/utilities, machine resolution, qtest infra.
- **Integration role:** Central execution engine used by nearly all migration test files.
- **Risks:** Global mutable state (`start_address`, `tmpfs`, src/dst state) couples tests; timing-sensitive loops and asserts may be flaky under heavy load.
- **Study notes:** Explicitly enables migration events by default; handles deferred target connect and postcopy recovery orchestration.

### `sources/virtualization-containers/qemu/tests/qtest/migration/framework.h`
- **Purpose:** Public contract for migration test framework.
- **Key symbols/config:** `MemType`, `MigrationTestEnv`, `MigrateStart`, `MigrateCommon`, failure enums, postcopy fail stages, function declarations.
- **Dependencies:** `libqtest`, QAPI migration types.
- **Integration role:** Shared config surface across all test modules.
- **Risks:** Capability array indexed by QAPI enum size (`MIGRATION_CAPABILITY__MAX`) requires ABI sync.
- **Study notes:** Documents intended semantics in detail (live vs non-live, expected failure classes).

### `sources/virtualization-containers/qemu/tests/qtest/migration/migration-qmp.c`
- **Purpose:** QMP helper layer for migration commands, parameter/capability setters, status polling, event waits.
- **Key symbols/config:** `migrate_qmp()`, `migrate_incoming_qmp()`, `migrate_set_parameter_*()`, `wait_for_migration_status()`, 120s status timeout.
- **Dependencies:** qtest QMP helpers, QAPI visitor conversions, migration-util APIs.
- **Integration role:** Normalizes command building and post-set verification used by all tests.
- **Risks:** Poll loops assert on unexpected statuses; strict expectations can break with new migration states.
- **Study notes:** Auto-injects `exit-on-error=false` for incoming migration to improve test/sanitizer behavior.

### `sources/virtualization-containers/qemu/tests/qtest/migration/migration-qmp.h`
- **Purpose:** Interface for migration QMP helper functions.
- **Key symbols/config:** prototypes for migrate commands, waits, parameter setters/getters, postcopy start.
- **Dependencies:** `migration-util.h` for shared types.
- **Integration role:** Thin API boundary separating test logic from QMP mechanics.
- **Risks:** Varargs APIs require format discipline; misuse won’t be type-safe at compile time.
- **Study notes:** Header is concise; most behavioral details live in `migration-qmp.c`.

### `sources/virtualization-containers/qemu/tests/qtest/migration/migration-util.c`
- **Purpose:** Utility layer: socket address extraction/conversion, test registration queue, machine compatibility resolution, feature probes (`O_DIRECT`, UFFD, dirty ring).
- **Key symbols/config:** `migrate_get_connect_uri()`, `migrate_set_ports()`, `migration_test_add()`, `resolve_machine_version()`, `kvm_dirty_ring_supported()`.
- **Dependencies:** QAPI socket visitors, qtest machine introspection, Linux-specific syscalls/ioctls for feature checks.
- **Integration role:** Shared infra glue across framework and individual test suites.
- **Risks:** Platform-specific probe behavior can skip large test areas; queue lifetime management must stay aligned with test framework cleanup.
- **Study notes:** Port auto-fill only runs when channel has `"port":"0"` and monitor is connected.

### `sources/virtualization-containers/qemu/tests/qtest/migration/migration-util.h`
- **Purpose:** Declarations for migration utility helpers and migration event state struct.
- **Key symbols/config:** `QTestMigrationState`, wait helpers, feature probes, test registration APIs.
- **Dependencies:** `framework.h`, `libqtest.h`.
- **Integration role:** Cross-module utility contract.
- **Risks:** Conditional inline `probe_o_direct_support()` fallback silently returns false when `O_DIRECT` undefined.
- **Study notes:** Pairs with `migration-qmp.h`; together they provide most reusable helper surface.

### `sources/virtualization-containers/qemu/tests/qtest/migration/misc-tests.c`
- **Purpose:** Misc migration validation cases: bad destination, analyze script invocation, ignore-shared behavior, UUID checks, URI/channels validation, capability conflict checks.
- **Key symbols/config:** `ANALYZE_SCRIPT`, `do_test_validate_uuid()`, `validate_caps_pair()`, flaky-test gating via `QEMU_TEST_FLAKY_TESTS`.
- **Dependencies:** framework + QMP helpers + Python script availability (`PYTHON` env).
- **Integration role:** Negative/validation coverage not tied to a single migration transport mode.
- **Risks:** External script and env dependency can reduce determinism; shared-memory tests intentionally gated due to CI instability.
- **Study notes:** Capability compatibility assertion currently checks mapped-ram vs postcopy pair.

### `sources/virtualization-containers/qemu/tests/qtest/migration/postcopy-tests.c`
- **Purpose:** Registers postcopy-focused scenarios including preempt and recovery/failure-in-recovery paths.
- **Key symbols/config:** `test_postcopy_recovery_common(..., fail_stage)`, `MIGRATION_CAPABILITY_POSTCOPY_PREEMPT`, `MIGRATION_CAPABILITY_MULTIFD`.
- **Dependencies:** framework/common postcopy helpers, environment checks (`has_uffd`, `is_x86`).
- **Integration role:** Thin scenario matrix builder on top of framework’s postcopy engine.
- **Risks:** Coverage fully conditioned on UFFD support; skip-heavy on unsupported hosts.
- **Study notes:** Smoke set includes plain + recovery + preempt when UFFD exists.

### `sources/virtualization-containers/qemu/tests/qtest/migration/precopy-tests.c`
- **Purpose:** Largest precopy scenario matrix: unix/tcp/rdma/fd transports, multifd behavior, cancellation state transitions, auto-converge, dirty-limit controls.
- **Key symbols/config:** `DIRTYLIMIT_TOLERANCE_RANGE`, multifd hooks, `test_multifd_tcp_cancel()`, `test_cancel_src_after_status()`, dirty-rate/dirty-limit QMP command wrappers.
- **Dependencies:** framework + QMP helpers + platform features (KVM dirty ring, RDMA script, OOB events).
- **Integration role:** Main migration behavior regression surface, including state-machine robustness.
- **Risks:** Many timing-based assertions and long-running slow tests; external RDMA helper script and host memlock limits add environmental fragility.
- **Study notes:** Explicit assert `MIGRATION_STATUS__MAX == 17` guards unnoticed enum additions.

### `sources/virtualization-containers/qemu/tests/qtest/migration/tls-tests.c`
- **Purpose:** TLS migration coverage across PSK and X.509, including host/cert mismatch, authz, anon client, multifd/postcopy combinations.
- **Key symbols/config:** start/end hooks for credential setup/cleanup, `tls-creds`, `tls-hostname`, `tls-authz`, `MIG_TEST_FAIL` for expected handshake failures.
- **Dependencies:** crypto test helper libraries (`crypto-tls-psk-helpers`, optional x509 helpers under `CONFIG_TASN1`), filesystem temp dirs.
- **Integration role:** Security transport validation layered onto existing migration flows.
- **Risks:** Certificate generation/linking and hostname semantics can vary across platforms; many conditional paths depend on build flags and UFFD.
- **Study notes:** Unix+x509 default-host intentionally expects failure in one path due hostname mismatch semantics.

