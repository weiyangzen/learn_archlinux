# Research: sources/virtualization-containers/qemu/tests/unit/test-aio-multithread.c

Source group: `group-036992-47c11f1ba03c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-aio-multithread.c`
- **Purpose:** Stress-tests `AioContext` behavior across multiple `IOThread`s: lifecycle, cross-thread coroutine scheduling, and mutex correctness/performance (`CoMutex`, MCS fair mutex on Linux, `QemuMutex`).
- **Important symbols/config:** `NUM_CONTEXTS=5`; thread-local `id`; `ctx_run()` helper runs BH synchronously on remote context via `done_event`; counters `count_here/count_other/count_retry`; stop flags and `to_schedule[]`.
- **Dependencies:** `qemu/aio.h`, coroutine APIs, `iothread.h`, atomics, `qemu/futex.h` under `CONFIG_LINUX`.
- **Integration role:** Validates primitives used by block/network/event-loop code when coroutines and locks cross `AioContext`s.
- **Risks/study notes:** Timing-sensitive loops (`g_usleep`) and randomized scheduling can be flaky under slow/oversubscribed CI; tests rely on memory-ordering (`qatomic_set_mb`) and careful wakeup ordering to avoid false failures.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-aio.c`
- **Purpose:** Functional coverage for core AIO primitives: BH scheduling/cancel/delete, event notifier behavior, timer scheduling, coroutine enter/chaining, and worker-thread `aio_co_enter`.
- **Important symbols/config:** Global `ctx = qemu_get_aio_context()`; duplicated suites for direct `aio_poll()` and GLib `GSource` path (`g_main_context_iteration`); `ChainData` with 25k iterations checks non-nesting queue chaining.
- **Dependencies:** Main loop init (`qemu_init_main_loop`), timers, sockets/event notifiers, coroutine core, GLib test framework.
- **Integration role:** Guards correctness of low-level async dispatch semantics that higher-level subsystems assume.
- **Risks/study notes:** Several tests intentionally depend on subtle polling semantics (“may or may not call callback”); timer tests need dummy fd notifier to force blocking poll behavior.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-authz-list.c`
- **Purpose:** Unit-tests in-memory list-based authorization object policies.
- **Important symbols/config:** `qauthz_list_new()` default policy (`ALLOW`/`DENY`), ordered rule list operations (`append`, `insert`, `delete`), formats (`EXACT`, `GLOB`).
- **Dependencies:** QOM module init (`module_call_init(MODULE_INIT_QOM)`), `authz/list.h`.
- **Integration role:** Verifies deterministic rule precedence and mutation semantics used by auth backends.
- **Risks/study notes:** Behavior is order-sensitive; tests imply first-match/ordered policy effects are critical.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-authz-listfile.c`
- **Purpose:** Tests file-backed auth list parsing/loading and evaluation.
- **Important symbols/config:** Temporary config files with JSON snippets (`policy`, `rules`, `format`); `qauthz_list_file_new(..., refresh=false, ...)`.
- **Dependencies:** `authz/listfile.h`, QOM init, temporary dir APIs.
- **Integration role:** Covers config-driven auth policy wiring (filesystem input to runtime access checks).
- **Risks/study notes:** Helper ignores `name` arg and always writes `default-deny.cfg`; tests still pass but filename uniqueness isn’t truly exercised.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-authz-pam.c`
- **Purpose:** Validates PAM-backed auth object behavior without relying on host PAM config.
- **Important symbols/config:** Test overrides of `pam_start`, `pam_acct_mgmt`, `pam_end`; only service `"qemu-vnc"` and user `"fred"` authenticate.
- **Dependencies:** `authz/pamacct.h`, libpam headers, QOM init.
- **Integration role:** Ensures QEMU PAM auth integration handles success/failure/error pathways predictably.
- **Risks/study notes:** Link-time symbol interposition is build/linker-sensitive; assumes test binary resolves local PAM stubs first.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-authz-simple.c`
- **Purpose:** Smoke test for exact-identity auth object.
- **Important symbols/config:** `qauthz_simple_new("authz0","cthulu",...)`; strict equality checks with near-miss usernames.
- **Dependencies:** `authz/simple.h`, QOM init.
- **Integration role:** Baseline correctness for simplest `QAuthZ` implementation.
- **Risks/study notes:** Very narrow scope; no Unicode/case-folding/normalization coverage.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-base64.c`
- **Purpose:** Verifies base64 decoder success and malformed-input rejection.
- **Important symbols/config:** `qbase64_decode(input, len, &out_len, &err)`; checks embedded NUL, missing terminator (`-2` length), invalid chars.
- **Dependencies:** `qemu/base64.h`, QAPI error handling.
- **Integration role:** Protects utility decoding used by config/protocol helpers.
- **Risks/study notes:** Tests focus on decode path only; no encode round-trip coverage here.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-bdrv-drain.c`
- **Purpose:** Extensive regression suite for block drain/quiesce semantics, including nested drains, graph mutations mid-drain, iothread interactions, and block job pause/resume behavior.
- **Important symbols/config:** Custom drivers `bdrv_test`, `bdrv_test_top_driver`, `bdrv_replace_test`; drain modes `BDRV_DRAIN_ALL` vs `BDRV_DRAIN`; many targeted regressions (`drop_intermediate`, `replace_child mid-drain`, detach/delete during drain).
- **Dependencies:** Internal block APIs (`block_int.h`, `blockjob_int.h`), `BlockBackend`, coroutines, AIO, iothreads, graph locks.
- **Integration role:** Core safety net for one of the most failure-prone areas: synchronization between I/O completion, graph rewrites, and job lifecycle.
- **Risks/study notes:** Highly concurrency-sensitive with deliberate poll/yield races; brittle if lock/poll ordering changes. Good file to study historical bug patterns in drain infrastructure.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-bdrv-graph-mod.c`
- **Purpose:** Validates permission propagation and graph-modification correctness (append/replace) under complex topologies.
- **Important symbols/config:** Synthetic drivers with custom `bdrv_child_perm` (`no_perm`, `exclusive_writer`, `write_to_selected`); tests for loop prevention, topological permission update requirements, and “greedy” filter append path.
- **Dependencies:** Block graph internals, main loop, permission model.
- **Integration role:** Ensures block graph rewrites preserve permission invariants and avoid invalid intermediate states.
- **Risks/study notes:** Relies on nuanced permission math; failures often indicate deep regression in traversal/update order.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-bitcnt.c`
- **Purpose:** Table-driven validation of population-count helpers (`ctpop8/16/32/64`).
- **Important symbols/config:** Precomputed vectors across edge patterns/all-ones/high-bit cases.
- **Dependencies:** `qemu/host-utils.h`.
- **Integration role:** Guards fundamental bit primitives used broadly in emulation/util paths.
- **Risks/study notes:** Deterministic and low risk; only correctness vectors, no perf/arch-specific behavior checks.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-bitmap.c`
- **Purpose:** Tests bitmap offset-copy helpers and set/set-atomic behavior across alignment boundaries.
- **Important symbols/config:** `BMAP_SIZE=1024`; `bitmap_copy_with_dst_offset`, `bitmap_copy_with_src_offset`, `bitmap_set`, `bitmap_set_atomic`, bit-finding assertions.
- **Dependencies:** `qemu/bitmap.h`.
- **Integration role:** Validates low-level bitmap operations used by migration/dirty tracking/memory tooling.
- **Risks/study notes:** Uses randomized seed values for first copy test; still deterministic per run but useful to rerun when debugging bit-shift regressions.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-bitops.c`
- **Purpose:** Verifies signed bit extraction and bit shuffle/unshuffle transforms.
- **Important symbols/config:** `sextract32/64`, `half_shuffle32/64`, `half_unshuffle32/64` with known vectors.
- **Dependencies:** `qemu/bitops.h`.
- **Integration role:** Ensures correctness of reusable bit-manipulation primitives.
- **Risks/study notes:** `test_sextract64` intentionally reuses 32-bit vectors too; good sanity for cross-width semantics.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-block-backend.c`
- **Purpose:** Confirms drain APIs complete pending async flush requests even when they error.
- **Important symbols/config:** `blk_aio_flush()` callback expects `-ENOMEDIUM`; compares `blk_drain()` vs `blk_drain_all()`.
- **Dependencies:** Block backend API, main loop, block init.
- **Integration role:** Verifies “drain means completion” contract independent of I/O success.
- **Risks/study notes:** Narrow but important for error-path liveness guarantees.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-block-iothread.c`
- **Purpose:** Tests block operations and graph/job AioContext propagation when nodes run in IOThreads.
- **Important symbols/config:** Dummy `bdrv_test` implements basic coroutine ops; broad sync-op matrix (success/early-error paths); block job migration across contexts; propagation cases (`basic`, `diamond`, `mirror`), attach/detach context preservation.
- **Dependencies:** Block internals, block jobs, `iothread.h`, `blkverify`, mirror job machinery.
- **Integration role:** Ensures cross-context operation safety and that context switches propagate consistently through graph and jobs.
- **Risks/study notes:** Complex interactions between permissions, graph topology, and job contexts; regressions may appear as hangs rather than direct asserts.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-blockjob-txn.c`
- **Purpose:** Verifies transactional behavior across one/multiple block jobs: success, failure, cancellation, and race handling.
- **Important symbols/config:** `TestBlockJob` with iteration-based completion; `JobTxn`; callback maps cancelled-success to `-ECANCELED`; race test manually advances one coroutine job.
- **Dependencies:** Block job internals, main loop, `null-co://` backend.
- **Integration role:** Protects atomicity semantics: non-zero result in one job should cancel peers in same transaction.
- **Risks/study notes:** Timing/order sensitive around kicks and completion; specifically targets fail/cancel race window.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-blockjob.c`
- **Purpose:** Covers block job ID validation/uniqueness and cancellation behavior across job lifecycle states.
- **Important symbols/config:** `mk_job()` checks ID acceptance/rejection; `CancelJob` state machine with manual finalize/dismiss flags; tests for `CREATED`, `RUNNING`, `PAUSED`, `READY`, `STANDBY`, `PENDING`, `CONCLUDED`.
- **Dependencies:** Block job internals, backend creation via `null-co://`, monitor block naming helpers.
- **Integration role:** Ensures management-plane guarantees (stable job IDs, valid cancellation transitions).
- **Risks/study notes:** Heavily status-transition dependent; useful reference for expected job FSM behavior.

## FILE: `sources/virtualization-containers/qemu/tests/unit/test-bufferiszero.c`
- **Purpose:** Validates `buffer_is_zero()` correctness across size/alignment/offset combinations and accelerator variants.
- **Important symbols/config:** Large static buffer (8 MiB); exhaustive small-size loops; `test_buffer_is_zero_next_accel()` dispatches alternate implementations unless perf mode.
- **Dependencies:** `qemu/cutils.h`.
- **Integration role:** Ensures optimized zero-detection backends preserve semantics.
- **Risks/study notes:** Potentially expensive loop space; split perf vs non-perf mode controls runtime and coverage style.

