# Research: sources/base-system/btrfs-progs/common/compat.c

- Purpose: Android-specific compatibility shims for missing pthread cancellation and GNU `qsort_r` behavior.
- Important symbols/config: Under `__ANDROID__`, defines `pthread_setcanceltype`, `pthread_setcancelstate`, `pthread_cancel` via `SIGUSR1`; sets signal handler with `btrfs_set_thread_exit_handler`; implements context-aware `qsort_r` using thread-local state.
- Dependencies: POSIX signal/pthread/libc primitives; declarations in `compat.h`.
- Integration role: Preserves expected upstream code behavior on Android NDK environments lacking full glibc APIs.
- Risks: Signal-based thread cancel is semantic approximation, not full pthread cancellation model; misuse of shared comparator context would be dangerous without TLS (handled here).
- Study notes: `qsort_r` shim carefully preserves nested/recursive sort safety by saving/restoring previous TLS context.
