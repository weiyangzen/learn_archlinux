# Research: sources/security/openssl/providers/implementations/rands/seeding/rand_cpu_arm64.c

Source group: `group-027056-9bb3ea34580a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/providers/implementations/rands/seeding/build.info`
- **Purpose:** Build-time source selection for provider seeding backends.
- **Important symbols/config:** `$COMMON` baseline (`rand_unix.c`, `rand_win.c`, `rand_tsc.c`), conditional add of `rand_vxworks.c` / `rand_vms.c`, and CPU file selection: `rand_cpu_arm64.c` for `aarch64` with asm enabled, else `rand_cpu_x86.c`.
- **Dependencies:** OpenSSL build config variables (`$config{target}`, `$disabled{asm}`), static lib target `../../../libdefault.a`.
- **Integration role:** Determines which entropy acquisition implementations are compiled into the default provider library.
- **Risks:** CPU backend choice is architecture/asm-gated; misconfigured target or asm disablement can silently switch backend.
- **Study notes:** This file is the top-level routing map for all files below.

### `sources/security/openssl/providers/implementations/rands/seeding/rand_cpu_arm64.c`
- **Purpose:** Acquire entropy from Arm CPU RNG instructions.
- **Important symbols/config:** `OPENSSL_RAND_SEED_RDCPU`, `OPENSSL_armcap_P`, `ARMV8_RNG`, `OPENSSL_rndrrs_bytes`, `ossl_prov_acquire_entropy_from_cpu`.
- **Dependencies:** `crypto/rand_pool.h` pool APIs (`bytes_needed`, `add_begin`, `add_end`, `entropy_available`), `arch/arm_arch.h`.
- **Integration role:** Optional high-priority entropy source when RDCPU seeding is enabled and hardware capability is present.
- **Risks:** All-or-nothing fill behavior; partial instruction failure returns zero contribution. Depends on correct runtime capability detection.
- **Study notes:** Uses RNDRRS only (not RNDR), and credits full 8 bits entropy per byte when successful.

### `sources/security/openssl/providers/implementations/rands/seeding/rand_cpu_x86.c`
- **Purpose:** Acquire entropy from x86 hardware RNG instructions.
- **Important symbols/config:** `OPENSSL_RAND_SEED_RDCPU`, capability bits in `OPENSSL_ia32cap_P` (RDSEED preferred, fallback RDRAND), `ossl_prov_acquire_entropy_from_cpu`.
- **Dependencies:** Rand pool APIs; platform-specific intrinsics path for Tandem (`_rdrand64`) vs generic assembly helpers (`OPENSSL_ia32_rdseed_bytes`, `OPENSSL_ia32_rdrand_bytes`).
- **Integration role:** CPU entropy backend used when compiled as non-ARM fallback in `build.info`.
- **Risks:** Entropy trust differs between RDSEED and RDRAND; implementation treats successful byte generation as full entropy.
- **Study notes:** Tandem path handles big-endian chunk extraction explicitly.

### `sources/security/openssl/providers/implementations/rands/seeding/rand_tsc.c`
- **Purpose:** Experimental timestamp-counter entropy path.
- **Important symbols/config:** `OPENSSL_RAND_SEED_RDTSC`, `ossl_prov_acquire_entropy_from_tsc`, `TSC_READ_COUNT`.
- **Dependencies:** `OPENSSL_rdtsc`, x86 capability flag checks, rand pool add API.
- **Integration role:** Currently disabled by design.
- **Risks:** File hard-fails compilation with `#error` if enabled; documented internal skepticism about entropy quality.
- **Study notes:** Keep as historical/placeholder code; not expected in production seeding flow.

### `sources/security/openssl/providers/implementations/rands/seeding/rand_unix.c`
- **Purpose:** Main Unix-family entropy and nonce collection implementation.
- **Important symbols/config:** Seeding mode macros (`OPENSSL_RAND_SEED_NONE/OS/GETRANDOM/DEVRANDOM/RDCPU/RDTSC/EGD`), `ossl_pool_acquire_entropy`, `ossl_pool_add_nonce_data`, device management (`ossl_rand_pool_init/cleanup/keep_random_devices_open`), `syscall_random`.
- **Dependencies:** OS APIs (`getentropy`, `getrandom`, `syscall`, `sysctl`, `/dev/*` read/open/fstat, shared memory on Linux), OpenSSL DSO lookup for runtime symbol probing, rand pool APIs.
- **Integration role:** Primary orchestrator: tries configured sources in sequence and returns once entropy is available.
- **Risks:** Complex preprocessor matrix and many platform branches; fallback ordering/security assumptions are compile-time driven. The VOS branch in this snippet shows `ossl_rand_pool_add(pool, arg, &v, ...)` where `arg` appears undefined (possible typo or local patch artifact).
- **Study notes:** Core behavior is “first available source wins,” with retry loops and EINTR handling in `getrandom`/device reads.

### `sources/security/openssl/providers/implementations/rands/seeding/rand_vms.c`
- **Purpose:** OpenVMS-specific entropy collection with runtime upgrade path.
- **Important symbols/config:** `data_collect_method` (legacy statistical sampling), `get_entropy_method` via runtime-loaded `SYS$GET_ENTROPY`, `ossl_pool_acquire_entropy`, `ENTROPY_FACTOR 20`.
- **Dependencies:** Extensive VMS system services (`sys$getdviw`, `sys$getjpiw`, `sys$getrmi`, `sys$getsyiw`, `sys$gettim`), `dlsym/dlopen`, rand pool APIs.
- **Integration role:** VMS backend chooses high-entropy system service when present, otherwise falls back to low-quality multi-metric collection.
- **Risks:** Large platform-specific surface area; many service calls can fail. Legacy method assigns pessimistic entropy and relies on assumptions about metric unpredictability.
- **Study notes:** `JPI$_FINALEXC` requires post-processing (`massage_JPI`) because returned value is a pointer to additional words.

### `sources/security/openssl/providers/implementations/rands/seeding/rand_vxworks.c`
- **Purpose:** VxWorks entropy/nonce implementation.
- **Important symbols/config:** `OPENSSL_RAND_SEED_OS` only supported for VxWorks 7+ (`RAND_SEED_VXRANDLIB`), `ossl_pool_acquire_entropy`, retry loop with `randStatus()`/`randBytes()`.
- **Dependencies:** VxWorks `randomNumGen` API, `taskDelay`, `OPENSSL_rdtsc` + clock fallback for timer bits, rand pool APIs.
- **Integration role:** Platform backend that either uses vxRandLib entropy or (with `SEED_NONE`) contributes no internal entropy.
- **Risks:** Entropy depends on OS random subsystem state; retry count fixed at 10 may fail under low-entropy startup conditions.
- **Study notes:** Nonce path mirrors Unix/Windows pattern: pid + thread id + high-resolution timestamp.

### `sources/security/openssl/providers/implementations/rands/seeding/rand_win.c`
- **Purpose:** Windows entropy and nonce collection.
- **Important symbols/config:** Requires `OPENSSL_RAND_SEED_OS`; uses `BCryptGenRandom` on modern toolchain/target (`USE_BCRYPTGENRANDOM`), otherwise CryptoAPI fallback (`CryptAcquireContextW`/`CryptGenRandom`) plus legacy Intel CSP attempt.
- **Dependencies:** Windows APIs (`bcrypt.h` or `wincrypt.h`), optional CPU/TSC provider helpers, rand pool APIs.
- **Integration role:** Windows platform backend; may prepend CPU/TSC entropy if those seeding options are enabled.
- **Risks:** Legacy CryptoAPI/Intel CSP paths are older and provider-availability dependent; success/failure behavior is source-by-source with early return on first success.
- **Study notes:** Nonce uses process ID, thread ID, and `FILETIME`; pool init/cleanup are no-ops.



