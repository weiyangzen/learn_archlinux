# Research: sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-akcipher.c

Source group: `group-036800-66d9f3cdd0a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/qemu/tests/bench/atomic64-bench.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/atomic64-bench.c)
- **Purpose:** Measures multithreaded throughput of atomic 64-bit reads (`qatomic_read_i64`) over a shared array.
- **Important symbols/config:** `thread_info.accesses` (per-thread op count), `range` (rounded with `pow2ceil`), start/stop flags (`test_start`, `test_stop`), 64-byte alignment to reduce false sharing.
- **Dependencies:** QEMU atomics/threading (`qatomic_*`, `qemu_thread_*`), `cpu_relax`, GLib alloc/sleep.
- **Integration role:** Standalone bench binary; prints params + aggregate Mops/s, useful for low-level atomics/read-contention profiling.
- **Risks:** Minimal arg validation (`duration=0` can break stats), assumes `range` is valid power-of-two mask input, busy-wait startup loop burns CPU.
- **Study notes:** Unlike `atomic_add-bench`, this only reads; it isolates read-path scaling and cache contention effects.

### FILE: [sources/virtualization-containers/qemu/tests/bench/atomic_add-bench.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/atomic_add-bench.c)
- **Purpose:** Benchmarks increment throughput under contention, comparing atomic increments vs per-bucket mutex locking.
- **Important symbols/config:** `use_mutex` (`-m`), optional sync profiler enable (`-p` -> `qsp_enable()`), `counts[index].val` update hot path.
- **Dependencies:** QEMU thread/mutex/atomic APIs, aligned allocation via `qemu_memalign`, GLib runtime.
- **Integration role:** Manual microbenchmark to compare lock-free vs lock-based counter updates across configurable thread/range settings.
- **Risks:** No cleanup for mutex array (acceptable for short-lived bench), weak input validation, potential divide-by-zero in throughput if `duration` is zero.
- **Study notes:** `range` strongly changes contention profile; small range stresses synchronization, large range measures scalability.

### FILE: [sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-akcipher.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-akcipher.c)
- **Purpose:** Measures RSA sign/verify speed through QEMU akcipher API for 1024/2048/4096-bit keys.
- **Important symbols/config:** `create_rsa_akcipher`, fixed `PADDING=PKCS1`, `HASH=SHA1`, `SIGN_TIMES=10000`, `VERIFY_TIMES=100000`, CLI filters (`argv[1]=alg`, `argv[2]=size`).
- **Dependencies:** `crypto/init.h`, `crypto/akcipher.h`, GLib test framework, embedded key material from `test_akcipher_keys.c.inc`.
- **Integration role:** Registered as GLib tests (`g_test_add_data_func`), used in speed suite for asymmetric crypto backend comparison.
- **Risks:** Fixed algorithm choices limit coverage; benchmark loops are fixed-count (not fixed-time), so runtime can vary heavily by host.
- **Study notes:** Verification uses signature generated in-process; this avoids I/O and isolates crypto operation throughput.

### FILE: [sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-cipher.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-cipher.c)
- **Purpose:** Benchmarks symmetric cipher encrypt/decrypt throughput for AES (128/256) across ECB/CBC/CTR/XTS and chunk sizes.
- **Important symbols/config:** `total = 2 * GiB` per phase, `ADD_TESTS(chunk)` macro for 512..65536-byte chunks, mode support gating via `qcrypto_cipher_supports`.
- **Dependencies:** QEMU crypto cipher API, QEMU units (`GiB`, `MiB`), GLib test/timer.
- **Integration role:** Auto-registered benchmark matrix in test harness; useful for backend and mode/chunk sensitivity analysis.
- **Risks:** Assumes chunk sizes divide total cleanly; no error recovery path beyond assertions.
- **Study notes:** XTS doubles key length (`nkey *= 2`), so its throughput should be interpreted separately from non-XTS modes.

### FILE: [sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-hash.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-hash.c)
- **Purpose:** Measures hashing throughput across several digest algorithms and chunk sizes.
- **Important symbols/config:** `QCryptoHashOpts {alg, chunk_size}`, total workload `2 * GiB`, generated tests via `TEST_ONE`.
- **Dependencies:** `crypto/hash.h`, `crypto/init.h`, QEMU units, GLib test framework.
- **Integration role:** Speed suite coverage for hash backends/algorithms (MD5/SHA*/RIPEMD160).
- **Risks:** Output label says MB/sec but formula uses raw `total / seconds` (unit mismatch risk); per-iteration output buffer handling should be reviewed for possible repeated allocation overhead/leak behavior.
- **Study notes:** Uses `qcrypto_hash_bytesv` with one iovec repeatedly; this emphasizes one-shot hashing API cost.

### FILE: [sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-hmac.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/benchmark-crypto-hmac.c)
- **Purpose:** Benchmarks HMAC-SHA256 throughput across chunk sizes (512B up to 64KiB).
- **Important symbols/config:** Fixed key `KEY`, fixed-time run (`while elapsed < 5s`), test names `/crypto/hmac/speed-%zu`.
- **Dependencies:** `crypto/hmac.h`, `crypto/init.h`, QEMU units, GLib test/timer.
- **Integration role:** Complements hash/cipher benches with MAC performance in the same test harness.
- **Risks:** Creates/frees HMAC context every iteration, so results include setup overhead (not pure streaming throughput); output buffer lifecycle should be reviewed for repeated allocation behavior.
- **Study notes:** Good for “small-message + setup cost” scenarios, less representative of long-lived HMAC context usage.

### FILE: [sources/virtualization-containers/qemu/tests/bench/bufferiszero-bench.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/bufferiszero-bench.c)
- **Purpose:** Measures `buffer_is_zero_ge256` throughput over zeroed buffers and available acceleration backends.
- **Important symbols/config:** Iterates lengths 1KiB→64KiB (`*4` step), per-length timed loop (`0.5s`), accelerator iteration via `test_buffer_is_zero_next_accel()`.
- **Dependencies:** `qemu/cutils.h` zero-check helpers, GLib tests, QEMU units.
- **Integration role:** Microbenchmark for cutils zero-detection implementation variants.
- **Risks:** Only benchmarks all-zero input path; does not characterize early-exit behavior for non-zero buffers.
- **Study notes:** `accel_index` is numeric only; mapping to backend name requires looking at cutils accel iterator implementation.

### FILE: [sources/virtualization-containers/qemu/tests/bench/meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/meson.build)
- **Purpose:** Build/test wiring for bench executables in this directory.
- **Important symbols/config:** `atomic_add-bench` and `atomic64-bench` are `build_by_default: false`; `benchs` map gated by `have_block`; benchmark invocations use TAP (`--tap -k`) and `suite: ['speed']`.
- **Dependencies:** `qemuutil` always; `crypto` for crypto benchmark entries.
- **Integration role:** Controls which benches are part of Meson `benchmark` runs vs manual binaries.
- **Risks:** `timeout: 0` means no timeout guard; hangs in benchmark code can stall CI jobs.
- **Study notes:** `qht-bench`/`qtree-bench` are built as executables directly, while TAP-based benches are registered through `benchmark()`.

### FILE: [sources/virtualization-containers/qemu/tests/bench/qht-bench.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/qht-bench.c)
- **Purpose:** Stress/throughput benchmark for QEMU hash table (`qht`) under mixed read/update workloads, optional concurrent resize activity.
- **Important symbols/config:**  
  `update_rate`/`resize_rate` -> `*_threshold` mapping, `QHT_MODE_AUTO_RESIZE` (`-R`), ranges (`-K/-l/-r`) rounded to power-of-two, `precompute_hash` path (`-p`), separate RW and resize thread pools.
- **Dependencies:** `qemu/qht.h`, RCU APIs (`rcu_register_thread`, read lock/unlock), QEMU atomics/threading, xxhash helper.
- **Integration role:** Main concurrency benchmark for `qht` behavior under contention and dynamic resizing.
- **Risks:** Limited input validation (negative rates/ranges not explicitly sanitized), busy-spin startup, possible divide-by-zero/NaN in ratio prints when operation counts are zero.
- **Study notes:** `-p` changes key/hash handling strategy to isolate hash-computation overhead from table operation cost.

### FILE: [sources/virtualization-containers/qemu/tests/bench/qtree-bench.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/qtree-bench.c)
- **Purpose:** Compares GLib `GTree` vs QEMU `QTree` performance across lookup/insert/remove/remove-all/traverse operations and several tree sizes.
- **Important symbols/config:** benchmark matrix (`benchmarks[]`, `impls[]`, `sizes[]`), warm-up run, minimum measurement loop (`>=200ms` total and `>=5` runs), result table with speedup ratios.
- **Dependencies:** `qemu/qtree.h`, GLib `GTree`, `get_clock()` timer.
- **Integration role:** Relative-performance report tool for internal tree implementation decisions/regression tracking.
- **Risks:** Comparator returns `*a - *b` as `int` (overflow risk in general, though current sizes are small); outputs are synthetic and single-threaded.
- **Study notes:** Throughput is normalized to Mops/s from averaged per-run nanoseconds, making cross-size comparisons straightforward.

### FILE: [sources/virtualization-containers/qemu/tests/bench/test_akcipher_keys.c.inc](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/bench/test_akcipher_keys.c.inc)
- **Purpose:** Provides embedded RSA private test keys (1024/2048/4096) for akcipher benchmark/test code.
- **Important symbols/config:** `rsa1024_priv_key`, `rsa2048_priv_key`, `rsa4096_priv_key` as static DER byte arrays.
- **Dependencies:** Included directly by `benchmark-crypto-akcipher.c`; no standalone compile role.
- **Integration role:** Keeps akcipher benchmark self-contained (no runtime key file dependency).
- **Risks:** Large static blobs increase source/binary size; keys are test material and must never be repurposed as real secrets.
- **Study notes:** If extending benchmark coverage (padding/hash/key types), this file is the place for additional deterministic fixtures.

