# Research: sources/base-system/btrfs-progs/tests/fsstress.c

## Purpose
Large filesystem stress generator (adapted from fstests/ltp) that runs randomized metadata/data operations across multiple processes, with optional AIO/io_uring and Btrfs subvolume operations.

## Important symbols/config
- Operation enum `opty_t` and descriptor table `ops[]` define frequencies, write/read classification, and function dispatch.
- Core runtime controls via CLI: `-d`, `-n`, `-p`, `-f op=freq`, `-s`, `-l`, `-x/-X`, `--duration`, `-c`, `-R/-w/-z`.
- Process/file tracking structures: `fent_t`, `flist_t`, directory cache `dcache`.
- Major operation families include: create/remove/rename/link/symlink, read/write/readv/writev, mmap ops, fallocate variants, fiemap, splice/copy/reflink/dedupe/exchange range, xattr ops, ioctl flag ops, fsync/sync, subvolume create/delete/snapshot.
- Signals: SIGTERM stop handling and SIGBUS longjmp path for mmap ENOSPC-style failures.
- Optional subsystems: libaio (`AIO`) and liburing (`URING`) paths.

## Dependencies
- Linux-specific syscalls/ioctls and headers.
- Optional libraries: `libaio`, `liburing`, `btrfsutil`.
- Requires target filesystem directory and sufficient permissions for requested operations.

## Integration role
Standalone chaos/stress workload tool used to discover filesystem/progs regressions under mixed concurrent operation patterns.

## Risks
- Extremely broad and stateful behavior; reproducing failures requires seed/op logs.
- Some legacy XFS ioctl shims are used as compatibility stubs; behavior may vary by filesystem/kernel.
- Resource-intensive and potentially destructive to test directory contents.

## Study notes
- Frequency table generation (`make_freq_table`) and per-op randomized pathname synthesis are central to workload shape.
- `non_btrfs_freq()` disables subvolume ops when target path is not on btrfs.
