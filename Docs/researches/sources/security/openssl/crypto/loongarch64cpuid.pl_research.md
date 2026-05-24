# Research: sources/security/openssl/crypto/loongarch64cpuid.pl

Source group: `group-026804-b2cb5d3391f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/initthread.c`
- **Purpose:** Thread-stop event framework for libcrypto; registers per-thread handler lists and invokes them on thread/context shutdown.
- **Important symbols/config:** `THREAD_EVENT_HANDLER`, `ossl_init_thread_start()`, `init_thread_stop()`, `OPENSSL_thread_stop[_ex]()`, `ossl_ctx_thread_stop()`, `ossl_init_thread_deregister()`, `FIPS_MODULE` split.
- **Dependencies:** TLS APIs (`CRYPTO_THREAD_*local*`), run-once/locks, libctx helpers, provider core callbacks in FIPS (`c_thread_start`).
- **Integration role:** Central lifecycle glue so subsystems can clean per-thread state reliably across default and FIPS-provider builds.
- **Risks:** Callback execution under global lock can create reentrancy/lock-order hazards; FIPS path defers main-thread registration (noted in code), so ordering is sensitive.
- **Study notes:** Trace who calls `ossl_init_thread_start()` and which handlers rely on `arg` filtering during partial stop.

### `sources/security/openssl/crypto/loongarch64cpuid.pl`
- **Purpose:** Perl generator for LoongArch64 assembly implementations of `CRYPTO_memcmp`, `OPENSSL_cleanse`, `OPENSSL_rdtsc`.
- **Important symbols/config:** register aliases (`$r*`, `$vr*`), emitted function labels, optional output-file argument handling.
- **Dependencies:** Build-time perlasm flow + LoongArch assembler toolchain.
- **Integration role:** Supplies arch-optimized low-level primitives replacing generic C on LoongArch64 builds.
- **Risks:** Assembly correctness/ABI assumptions; cleanse alignment loops must stay correct on edge lengths.
- **Study notes:** Compare emitted code with C fallbacks for semantic parity (especially constant-time behavior).

### `sources/security/openssl/crypto/loongarchcap.c`
- **Purpose:** Initializes LoongArch hardware capability bitmap.
- **Important symbols/config:** global `OPENSSL_loongarch_hwcap_P`, `OPENSSL_cpuid_setup()`, `getauxval(AT_HWCAP)`.
- **Dependencies:** `sys/auxv.h`, `arch/loongarch_arch.h`.
- **Integration role:** Runtime feature gating for LoongArch optimized code paths.
- **Risks:** Platform auxv availability/portability assumptions.
- **Study notes:** Check where `OPENSSL_loongarch_hwcap_P` bits are consumed.

### `sources/security/openssl/crypto/mem.c`
- **Purpose:** Core allocation API wrappers (`CRYPTO_malloc/realloc/free/...`) with optional custom hooks and debug failure injection.
- **Important symbols/config:** `allow_customize`, `malloc_impl/realloc_impl/free_impl`, `CRYPTO_set_mem_functions()`, env-driven failure sim (`OPENSSL_MALLOC_FAILURES`, `OPENSSL_MALLOC_FD`, `OPENSSL_MALLOC_SEED`).
- **Dependencies:** libc allocators, error reporting helpers, TSAN assist, alignment helper `ossl_malloc_align`.
- **Integration role:** Foundation memory layer used across libcrypto, including secure/failure-test behaviors.
- **Risks:** Custom allocator changes are only legal before first allocation; debug-failure mode can alter control flow widely.
- **Study notes:** Map callers expecting `num==0` semantics and check for allocator-hook compatibility.

### `sources/security/openssl/crypto/mem_clr.c`
- **Purpose:** Minimal portable memory cleansing implementation.
- **Important symbols/config:** `OPENSSL_cleanse()`, `volatile` function pointer `memset_func`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Baseline wipe primitive when no arch-specific override is used.
- **Risks:** Compiler/runtime behavior still platform-sensitive; volatile indirection is mitigation, not formal guarantee everywhere.
- **Study notes:** Compare with arch assembly cleanse implementations selected by build.

### `sources/security/openssl/crypto/mem_sec.c`
- **Purpose:** Public secure-memory API plus secure-heap (arena) implementation with buddy allocator.
- **Important symbols/config:** `CRYPTO_secure_malloc_*`, `secure_mem_initialized/used`, `sec_malloc_lock`; internal `sh_*` allocator state/bitmaps/freelists.
- **Dependencies:** OS VM APIs (`mmap/mprotect/mlock/madvise` or `VirtualAlloc/VirtualLock`), thread locks, cleanse.
- **Integration role:** Keeps sensitive allocations in locked/non-dumpable guarded arena with explicit cleanse-on-free.
- **Risks:** Complex allocator invariants; platform API failures degrade protections; teardown blocked when `secure_mem_used != 0`.
- **Study notes:** Review bit-table math and guard-page setup paths for each platform branch.

### `sources/security/openssl/crypto/o_dir.c`
- **Purpose:** Namespace wrapper selecting platform-specific directory iteration backend.
- **Important symbols/config:** macro remapping to `OPENSSL_DIR_*`, inclusion of `LPdir_unix/vms/win32/...`.
- **Dependencies:** `internal/o_dir.h` and per-platform C fragments.
- **Integration role:** Uniform directory traversal abstraction for config/provider/cert discovery logic.
- **Risks:** Behavior differences across included platform backends.
- **Study notes:** Inspect the active `LPdir_*.c` for target platform semantics.

### `sources/security/openssl/crypto/o_fopen.c`
- **Purpose:** Portable `openssl_fopen()` with large-file and encoding/path compatibility handling.
- **Important symbols/config:** `_FILE_OFFSET_BITS 64` on selected Unix; Windows UTF-8→UTF-16 path flow with fallback; DJGPP 8.3 dot workaround.
- **Dependencies:** stdio, Win32 APIs, `OPENSSL_malloc/free`.
- **Integration role:** Safer cross-platform file-opening utility used by higher-level file consumers.
- **Risks:** Encoding fallback ambiguity on Windows; platform-specific edge cases.
- **Study notes:** Validate caller expectations for `NULL`/error behavior vs raw `fopen`.

### `sources/security/openssl/crypto/o_init.c`
- **Purpose:** Legacy/ABI placeholder `OPENSSL_init()`.
- **Important symbols/config:** `OPENSSL_init()` is a no-op.
- **Dependencies:** minimal headers only.
- **Integration role:** Compatibility entry point.
- **Risks:** None in current implementation; risk is misunderstanding it as full initializer.
- **Study notes:** Confirm real initialization path is `OPENSSL_init_crypto` and related flows elsewhere.

### `sources/security/openssl/crypto/o_str.c`
- **Purpose:** String/memory utility layer (dup, length/copy/cat, parse, hex encode/decode, strerror wrapper, case-insensitive compare).
- **Important symbols/config:** `OPENSSL_strtoul`, `OPENSSL_hexstr2buf_ex`, `OPENSSL_buf2hexstr_ex`, `openssl_strerror_r`, `OPENSSL_strcasecmp`.
- **Dependencies:** ERR raising, ctype helpers, `to_hex`.
- **Integration role:** Common utility substrate used throughout parsing/formatting code paths.
- **Risks:** Buffer-size arithmetic and conversion edge handling are critical; mixed libc `strerror_r` variants.
- **Study notes:** Focus on callers using separator behavior and `endptr==NULL` strictness in `OPENSSL_strtoul`.

### `sources/security/openssl/crypto/packet.c`
- **Purpose:** `WPACKET` writer for structured binary encoding with nested subpackets and deferred length filling.
- **Important symbols/config:** `WPACKET_init*`, `WPACKET_start_sub_packet_len__`, `WPACKET_close/finish`, `WPACKET_fill_lengths`, `endfirst` (DER mode), optional QUIC VLINT flags.
- **Dependencies:** `BUF_MEM`, error/assert helpers, optional QUIC helpers.
- **Integration role:** Core serialization helper for TLS/crypto protocol structures.
- **Risks:** Length bookkeeping/state-machine misuse can corrupt encoding; `endfirst` and abandon-on-zero interactions are subtle.
- **Study notes:** Trace one end-to-end caller with nested packets to internalize `pwritten/packet_len/lenbytes`.

### `sources/security/openssl/crypto/param_build.c`
- **Purpose:** Builder API to accumulate typed params and materialize a packed `OSSL_PARAM[]` with data backing.
- **Important symbols/config:** `OSSL_PARAM_BLD_*push*`, internal `OSSL_PARAM_BLD_DEF`, secure/public block accounting, `OSSL_PARAM_BLD_to_param()`.
- **Dependencies:** BN conversion functions, secure allocator, aligned-block helpers.
- **Integration role:** Main construction path for provider/core parameter exchange payloads.
- **Risks:** Size/accounting mistakes would corrupt packed layout; signed/unsigned BN handling must match expectations.
- **Study notes:** Understand lifecycle: push → to_param (resets builder) → `OSSL_PARAM_free/clear_free`.

### `sources/security/openssl/crypto/param_build_set.c`
- **Purpose:** Shared helpers that either push into `OSSL_PARAM_BLD` or set values directly into existing `OSSL_PARAM[]`.
- **Important symbols/config:** `ossl_param_build_set_*`, size-probe behavior in `ossl_param_build_set_bn_pad`, multi-key BN setter.
- **Dependencies:** core params APIs + builder APIs.
- **Integration role:** Avoids duplicated export/get_params field-setting logic in keymgmt-style code.
- **Risks:** Silent success when key absent can hide wiring mistakes.
- **Study notes:** Check call sites for expectation of “must exist” vs “optional param.”

### `sources/security/openssl/crypto/params.c`
- **Purpose:** Main typed accessor/construction library for `OSSL_PARAM` (ints, uints, BN, double, strings, pointers, concat helpers).
- **Important symbols/config:** `OSSL_PARAM_get/set_*`, `general_get/set_*`, strict error macros, `OSSL_PARAM_locate`, `OSSL_PARAM_construct_*`, concat using `WPACKET`.
- **Dependencies:** endian/sign helpers, BN, ERR, packet writer.
- **Integration role:** Canonical conversion boundary between loosely-typed param buffers and concrete C types.
- **Risks:** Conversion/range/inexactness rules are nuanced; misuse of `data_size` and nullable buffers is common failure mode.
- **Study notes:** Build a matrix of allowed source/destination type conversions and failure errors.

### `sources/security/openssl/crypto/params_dup.c`
- **Purpose:** Duplicate, merge, and free param arrays with secure-data preservation.
- **Important symbols/config:** `OSSL_PARAM_dup`, `OSSL_PARAM_merge`, sentinel `OSSL_PARAM_ALLOCATED_END`, `OSSL_PARAM_free/clear_free`.
- **Dependencies:** secure allocation checks, aligned block sizing helpers.
- **Integration role:** Safe param ownership transfer/manipulation utility between subsystems/providers.
- **Risks:** `OSSL_PARAM_merge` caps list length at 128 entries and truncates silently by limit logic.
- **Study notes:** Verify callers won’t exceed merge limit; understand override rule (`p2` wins on duplicate key).

### `sources/security/openssl/crypto/params_from_text.c`
- **Purpose:** Convert textual key/value inputs into allocated typed `OSSL_PARAM` entries based on param definitions.
- **Important symbols/config:** `OSSL_PARAM_allocate_from_text`, `prepare_from_text()`, `construct_from_text()`, optional `"hex"` key prefix behavior.
- **Dependencies:** BN parse/format, hex parsing, ERR, optional BIO print helper (non-FIPS).
- **Integration role:** Bridge CLI/config text inputs to provider-friendly binary param values.
- **Risks:** Signed integer two’s-complement conversion path is subtle; incorrect size defs yield range errors.
- **Study notes:** Test negative integer and hex-octet cases against fixed param definitions.

### `sources/security/openssl/crypto/pariscid.pl`
- **Purpose:** Generates PA-RISC assembly for cpuid stubs, timing, cleanse/memcmp, and bus instrumentation.
- **Important symbols/config:** flavor-dependent `$LEVEL`, `$SIZE_T`, GNU assembler compatibility rewrites.
- **Dependencies:** Perl + assembler; optional CC probe for GNU as behavior.
- **Integration role:** Arch-specific low-level primitives for PA-RISC builds.
- **Risks:** Toolchain syntax translation branch complexity.
- **Study notes:** Inspect emitted output under 32-bit vs 64-bit flavor and GNU-as detection.

### `sources/security/openssl/crypto/passphrase.c`
- **Purpose:** Unified passphrase handling: explicit passphrase, PEM callback, OSSL callback, or UI method, with optional cache.
- **Important symbols/config:** `ossl_pw_set_*`, `ossl_pw_get_passphrase()`, `do_ui_passphrase()`, cache flags and clear helpers.
- **Dependencies:** UI subsystem, params (`OSSL_PASSPHRASE_PARAM_INFO`), secure clear alloc/realloc.
- **Integration role:** Central credential prompt/callback glue for key load/store/decrypt/encrypt flows.
- **Risks:** Caching increases sensitive-data residency; caller must size output buffers correctly.
- **Study notes:** Track ownership/cleanup of cached and explicit passphrase buffers across repeated operations.

### `sources/security/openssl/crypto/ppccap.c`
- **Purpose:** Runtime PowerPC capability detection and dispatch for timing/instrumentation primitives.
- **Important symbols/config:** global `OPENSSL_ppccap_P`, `OPENSSL_cpuid_setup()`, env override `OPENSSL_ppccap`, auxv/signal probe paths, PPC feature bits.
- **Dependencies:** OS-specific syscalls/headers, signal handling, assembly probe functions.
- **Integration role:** Enables/chooses optimized PPC code paths at runtime.
- **Risks:** Signal-based probing is fragile; cross-platform branches are extensive and easy to regress.
- **Study notes:** Validate feature-bit semantics against `arch/ppc_arch.h` consumers.

### `sources/security/openssl/crypto/ppccpuid.pl`
- **Purpose:** Perl perlasm source for PPC probe and primitive routines (atomic add, rdtsc variants, cleanse, memcmp, bus instrumentation).
- **Important symbols/config:** flavor-specific op aliases (`cmpldi/srdi/...`), translator `ppc-xlate.pl`.
- **Dependencies:** perlasm translation pipeline and PPC assembler.
- **Integration role:** Emits low-level routines referenced by `ppccap.c` and core memory/timing APIs.
- **Risks:** Generated assembly must align with C-side calling conventions and capability probes.
- **Study notes:** Cross-check symbol names (`.OPENSSL_*`) with linker/export expectations on target ABI.

### `sources/security/openssl/crypto/provider.c`
- **Purpose:** Public provider management API wrappers over internal provider store/activation machinery.
- **Important symbols/config:** `OSSL_PROVIDER_try_load[_ex]`, `OSSL_PROVIDER_load[_ex]`, `OSSL_PROVIDER_unload`, query/get params/capabilities, builtin registration.
- **Dependencies:** internal provider APIs (`ossl_provider_*`), `OSSL_LIB_CTX`.
- **Integration role:** Main application-facing entry points for dynamic/builtin provider lifecycle.
- **Risks:** Reference/activation choreography is subtle when store already contains provider.
- **Study notes:** Follow `isnew/actual` replacement path to understand duplicate-load semantics.

### `sources/security/openssl/crypto/provider_child.c`
- **Purpose:** Implements child-provider synchronization inside a libctx via core callbacks.
- **Important symbols/config:** `struct child_prov_globals`, `ossl_provider_init_as_child()`, create/remove callbacks, parent up-ref/free helpers.
- **Dependencies:** provider/core dispatch callbacks, libctx data slots, locks, EVP default-properties callback.
- **Integration role:** Keeps child libctx provider set aligned with parent/core provider events.
- **Risks:** Locking and refcount behavior around self-referencing parent/child cases is delicate.
- **Study notes:** Inspect teardown ordering (`ossl_provider_deinit_child`) and callback deregistration timing.

### `sources/security/openssl/crypto/provider_conf.c`
- **Purpose:** Config-module support for loading/configuring providers from `openssl.cnf`.
- **Important symbols/config:** `provider_conf_init/load/activate`, recursive param parsing with cycle detection (`visited` stack), directives (`identity`, `soft_load`, `module`, `activate`).
- **Dependencies:** CONF APIs, provider store APIs, libctx global data, trace/error systems.
- **Integration role:** Startup-time declarative provider activation and parameter injection.
- **Risks:** Misconfiguration can disable fallback loading; recursive section references are fatal; tri-state activation handling is non-trivial.
- **Study notes:** Reproduce a minimal config with nested parameter sections to understand recursion and name-prefix behavior.

