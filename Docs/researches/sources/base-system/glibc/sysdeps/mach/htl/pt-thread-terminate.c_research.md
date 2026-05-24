# Research: sources/base-system/glibc/sysdeps/mach/htl/pt-thread-terminate.c

Source group: `group-002785-0c350101eb2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mach/htl/Implies`
- **Purpose:** Declares sysdeps implication: selecting this directory implies `htl` (GNU Hurd Thread Library flavor) support.
- **Important config/symbols:** Single token `htl` drives build-time sysdeps resolution.
- **Dependencies:** glibc sysdeps selection machinery.
- **Integration role:** Ensures Mach/Hurd-specific pthread implementations here are composed with HTL baseline.
- **Risks:** Mis-implication would silently pick wrong thread backend.
- **Study notes:** Check neighboring `Implies` files to understand full sysdeps precedence chain.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-block-intr.c`
- **Purpose:** Builds an interruptible variant of thread blocking.
- **Important config/symbols:** Macro remap: `__pthread_block -> __pthread_block_intr`, `MSG_OPTIONS=MACH_RCV_INTERRUPT`, `RETTYPE=error_t`, `RETURN(val)=return val`.
- **Dependencies:** Template include of `pt-block.c`; Mach message interrupt semantics.
- **Integration role:** Provides EINTR-returning block primitive for cancellation/signal-aware wait paths.
- **Risks:** Macro-template pattern is concise but easy to break with future edits in shared template.
- **Study notes:** Compare with non-`_intr` call sites to see which synchronization paths tolerate interruption.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-block.c`
- **Purpose:** Core blocking primitive: waits on a per-thread Mach wakeup port.
- **Important symbols/config:** `__pthread_block(struct __pthread*)`; receives via `__mach_msg` on `thread->wakeupmsg.msgh_remote_port`; optional `MSG_OPTIONS`; asserts on unexpected errors.
- **Dependencies:** Mach IPC (`mach_msg`), HTL internal thread struct (`pt-internal.h`), errno mapping.
- **Integration role:** Fundamental wait primitive used by locks/condvar internals via wakeup-message protocol.
- **Risks:** Uses `assert_perror(err)` for non-expected failures (fatal in debug/assert-enabled contexts); behavior varies by macro-instantiated return type.
- **Study notes:** Track producers of `wakeupmsg` (`pt-thread-alloc.c`, `pt-wakeup.c`) to understand protocol invariants.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-getname-np.c`
- **Purpose:** Implements `pthread_getname_np` for Mach/HTL.
- **Important symbols/config:** `__pthread_getname_np`; guarded by `#ifdef HAVE_MACH_THREAD_GET_NAME`; local `MACH_THREAD_NAME_MAX 32`; symbol versioning to `GLIBC_2_43` plus compat alias.
- **Dependencies:** Hurd error path `__hurd_fail`, HTL ID lookup `__pthread_getid`, Mach debug name type `kernel_debug_name_t`, libc symbol-version macros.
- **Integration role:** User-facing non-portable API bridge from `pthread_t` to kernel thread name retrieval.
- **Risks:** Conditional feature: returns `ENOTSUP` when unavailable; truncation semantics depend on caller `len`; duplicate `<string.h>` include (harmless, but noisy).
- **Study notes:** Verify ABI/version-map consistency with `pt-setname-np.c` and glibc release notes around 2.43 introduction.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-setname-np.c`
- **Purpose:** Implements `pthread_setname_np` for Mach/HTL.
- **Important symbols/config:** `__pthread_setname_np`; `HAVE_MACH_THREAD_SET_NAME`; max name length `< 32`; symbol versioning (`GLIBC_2_43`) + compat stanza.
- **Dependencies:** `__pthread_getid`, `__thread_set_name`, `__hurd_fail`, symbol compat macros.
- **Integration role:** Companion to getname; exposes thread naming to apps/tools.
- **Risks:** Hard limit 31 chars (+NUL), stricter than some user expectations; returns `ENOTSUP` when kernel interface absent.
- **Study notes:** Check mismatch in compat target library (`libpthread` here vs `libc` in getname compat stanza) for intentional ABI handling.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-stack-alloc.c`
- **Purpose:** Allocates thread stacks via Mach VM.
- **Important symbols/config:** `__pthread_stack_alloc(void **, size_t)`; derives `vm_prot_t` from `GL(dl_stack_prot_flags)` and optional `PROT_EXEC`; maps with `__vm_map`.
- **Dependencies:** Mach VM APIs, dynamic loader global `dl_stack_prot_flags`, HTL internals.
- **Integration role:** Low-level stack provisioning used during thread creation.
- **Risks:** Limited error translation (`KERN_NO_SPACE -> EAGAIN`; others passed through as Mach codes); correctness depends on caller’s stacksize validation.
- **Study notes:** Cross-check with stack guard setup/deallocation paths to ensure size/protection symmetry.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-thread-alloc.c`
- **Purpose:** Allocates kernel-thread-side resources and wakeup IPC endpoint.
- **Important symbols/config:** `create_wakeupmsg`; `__pthread_thread_alloc`; static `do_create` special-cases initial thread; wakeup port queue limit set to 1.
- **Dependencies:** Mach port APIs (`allocate/insert_right/destroy/set_qlimit`), `__thread_create`, HTL globals (`__pthread_total`).
- **Integration role:** Establishes per-thread wake mechanism and kernel thread handle before start/resume.
- **Risks:** Global/static first-thread path assumes initialization ordering; returns `EAGAIN` for varied underlying Mach failures (loss of specificity).
- **Study notes:** Follow lifecycle with `pt-thread-start.c` and `pt-thread-terminate.c` to validate ownership and cleanup.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-thread-start.c`
- **Purpose:** Transitions allocated thread into runnable state.
- **Important symbols/config:** `__pthread_thread_start`; static `do_start` first-call bypass for main thread; `__thread_resume` for others.
- **Dependencies:** Mach thread self/resume APIs, HTL global count.
- **Integration role:** Completes creation flow after allocation/setup.
- **Risks:** Heavy reliance on asserts for invariants (main-thread identity/count), not graceful runtime recovery.
- **Study notes:** Confirm caller sequencing guarantees `__pthread_total` and `kernel_thread` validity.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-thread-terminate.c`
- **Purpose:** Tears down kernel thread, wakeup port, reply port handling, and optional stack region.
- **Important symbols/config:** `__pthread_thread_terminate`; computes stack mapping size including guard-page rounding; uses `__pthread_dealloc`/`__pthread_dealloc_finish`; attempts `__thread_terminate_release` then always `__thread_terminate`.
- **Dependencies:** Mach thread/port APIs, MiG reply port support (`__mig_get_reply_port`), HTL deallocation hooks.
- **Integration role:** Critical end-of-life path coupling user-thread object lifecycle with kernel resources.
- **Risks:** Comment indicates kernel lacks full `terminate_release` support, implying potential leaks; forced fallback may hide partial cleanup failures; assert-based error handling.
- **Study notes:** This is high-risk code for leaks/races; inspect call graph and kernel capability checks in surrounding sysdeps.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-timedblock-intr.c`
- **Purpose:** Generates interruptible timed-block variant.
- **Important symbols/config:** Macro remap `__pthread_timedblock -> __pthread_timedblock_intr`; `MSG_OPTIONS=MACH_RCV_INTERRUPT`; includes `pt-timedblock.c`.
- **Dependencies:** Template implementation in `pt-timedblock.c`.
- **Integration role:** Provides timeout wait that can return `EINTR`.
- **Risks:** Same macro-template maintenance hazard as other `*_intr` wrappers.
- **Study notes:** Validate which wait/cancellation paths use `_intr` vs non-interruptible variant.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-timedblock.c`
- **Purpose:** Blocks on wakeup port until absolute deadline.
- **Important symbols/config:** `__pthread_timedblock(struct __pthread*, const struct timespec*, clockid_t)`; converts absolute `timespec` to millisecond `mach_msg_timeout_t`; maps Mach timeout/interrupt to `ETIMEDOUT`/`EINTR`.
- **Dependencies:** `__clock_gettime`, Mach message receive with timeout, HTL wakeup port.
- **Integration role:** Timed wait primitive for mutex/condvar-like internals.
- **Risks:** ms granularity causes rounding; large delta cast/overflow risk depends on `mach_msg_timeout_t` width; assert on clock_gettime failure.
- **Study notes:** Review all clock-id callers to ensure consistent time base and timeout expectations.

### `sources/base-system/glibc/sysdeps/mach/htl/pt-wakeup.c`
- **Purpose:** Sends wakeup message to unblock a waiting thread.
- **Important symbols/config:** `__pthread_wakeup`; `__mach_msg` with `MACH_SEND_MSG | MACH_SEND_TIMEOUT` and zero timeout.
- **Dependencies:** Mach IPC send path; prebuilt `thread->wakeupmsg`.
- **Integration role:** Producer side of wait/wakeup protocol used by `pt-block*`.
- **Risks:** Assert on send error; queue limit 1 elsewhere means unexpected duplicate wakeups can trigger send failures if protocol violated.
- **Study notes:** Protocol correctness relies on lock/wait state discipline outside this function.

### `sources/base-system/glibc/sysdeps/mach/htl/thrd_yield.c`
- **Purpose:** C11 `thrd_yield` implementation for Mach.
- **Important symbols/config:** `thrd_yield(void)` calls `__swtch()`.
- **Dependencies:** Mach scheduler switch syscall wrapper; `thrd_priv.h`.
- **Integration role:** Standard threading API shim to kernel yield primitive.
- **Risks:** Ignores return value intentionally; behavior entirely kernel-scheduler-defined.
- **Study notes:** Minimal wrapper; broader fairness/latency behavior must be studied in Mach `swtch` semantics, not here.

