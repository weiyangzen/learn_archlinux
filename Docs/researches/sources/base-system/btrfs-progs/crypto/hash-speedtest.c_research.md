# Research: sources/base-system/btrfs-progs/crypto/hash-speedtest.c

## Purpose
CLI benchmark utility for comparing hash backend throughput and cycle cost.

## Important symbols/config
- Modes: `UNITS_CYCLES`, `UNITS_TIME`, optional `UNITS_PERF`.
- Timing helpers: `rdtsc`/`mfence`, `clock_gettime`, Linux perf-event path.
- Contestant table covers null baselines, CRC32C variants, XXH64, SHA256 and BLAKE2 across provider/ISA combinations.
- Options: `--cycles`, `--time`, `--perf`, `--filter`, plus optional iteration count.

## Dependencies
- `crypto/hash.h`, `common/cpu-utils.h`, `common/messages.h`, POSIX + optional Linux perf headers/syscall.

## Integration role
- Engineering tool for performance validation of dispatch and provider choices.

## Risks
- Uses CPU feature forcing (`cpu_set_level`) and warmup assumptions; not a controlled microbenchmark harness.
- Perf-event mode depends on host kernel permissions (`perf_event_paranoid`).

## Study notes
- Throughput numbers are sensitive to memory effects due to per-iteration buffer memset.
