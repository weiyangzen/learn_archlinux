# Research: sources/security/openssl/crypto/README-sparse_array.md

Source group: `group-026803-c2ad01738f7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/LPdir_nyi.c`
- **Purpose:** Fallback “not yet implemented” directory iterator backend.
- **Important symbols/config:** `LP_DIR_CTX` dummy struct; `LP_find_file()`, `LP_find_file_end()` always fail with `errno = EINVAL`.
- **Dependencies:** `LPdir.h`, `errno`.
- **Integration role:** Compiles when no platform-specific `LPdir_*` backend is available, preserving API linkage.
- **Risks:** Callers must treat this backend as hard failure; no partial functionality.
- **Study notes:** Useful as the baseline contract for expected error signaling.

## FILE: `sources/security/openssl/crypto/LPdir_unix.c`
- **Purpose:** POSIX directory iteration backend for `LP_find_file` API.
- **Important symbols/config:** `LP_ENTRY_SIZE` derivation from `PATH_MAX`/`NAME_MAX` with floor `255`; `LP_dir_context_st` (`DIR *dir`, `entry_name`); VMS-special duplicate filtering block under `__VMS`.
- **Dependencies:** `<dirent.h>`, `opendir/readdir/closedir`, `OPENSSL_strlcpy`, `OPENSSL_strcasecmp`, `malloc/free`.
- **Integration role:** Primary Unix-like implementation used by higher-level file enumeration code.
- **Risks:** Returned filename pointer is context-owned and overwritten on next call; `readdir()` EOF/error both return `NULL` (caller needs `errno` semantics).
- **Study notes:** One-time context allocation and explicit teardown pattern is repeated across other `LPdir_*` backends.

## FILE: `sources/security/openssl/crypto/LPdir_vms.c`
- **Purpose:** VMS-native directory enumeration via RMS/lib$ APIs.
- **Important symbols/config:** `VMS_context`, descriptors (`filespec_dsc`, `result_dsc`), `EVMSERR` fallback, wildcard suffix `"*.*;"`.
- **Dependencies:** VMS headers (`descrip.h`, `namdef.h`, `rmsdef.h`, `lib$routines.h`, `str$routines.h`), `lib$find_file`, `lib$find_file_end`, `str$free1_dx`, `vms_rms.h`.
- **Integration role:** VMS-specific implementation matching same `LP_find_file` abstraction.
- **Risks:** Strict VMS directory syntax required; non-translatable VMS status collapses into `errno=EVMSERR` + `vaxc$errno`; pointer-size handling (`__INITIAL_POINTER_SIZE==64`) is delicate.
- **Study notes:** Performs manual filename extraction (strip device/dir/version); good example of platform ABI adaptation.

## FILE: `sources/security/openssl/crypto/LPdir_win.c`
- **Purpose:** Windows directory enumeration backend (Win32/WinCE via macros).
- **Important symbols/config:** `FindFirstFile`/`FindNextFile` usage, wildcard appending logic, `CP_DEFAULT` (`CP_UTF8` else `CP_ACP`), TCHAR-path conversion blocks.
- **Dependencies:** `windows.h`, `tchar.h`, conversion APIs (`MultiByteToWideChar`, `WideCharToMultiByte`), `FindClose`.
- **Integration role:** Shared Windows implementation reused by thin wrappers (`LPdir_win32.c`, `LPdir_wince.c`).
- **Risks:** Errors normalized to `EINVAL` (loss of detailed reason); stack allocations via `_alloca`; encoding fallback behavior depends on compile flags.
- **Study notes:** Strongly macro-configured for ANSI vs Unicode builds and WinCE quirks.

## FILE: `sources/security/openssl/crypto/LPdir_win32.c`
- **Purpose:** Win32 variant selector for `LPdir_win.c`.
- **Important symbols/config:** Defines `LP_SYS_WIN32`, `LP_MULTIBYTE_AVAILABLE`, then includes shared implementation.
- **Dependencies:** Preprocessor-only wrapper around `LPdir_win.c`.
- **Integration role:** Build-target specialization without code duplication.
- **Risks:** Include-based composition can hide symbol provenance when debugging.
- **Study notes:** Pattern appears elsewhere in OpenSSL for platform forks.

## FILE: `sources/security/openssl/crypto/LPdir_wince.c`
- **Purpose:** WinCE variant selector for `LPdir_win.c`.
- **Important symbols/config:** Defines `LP_SYS_WINCE`; intentionally leaves `LP_MULTIBYTE_AVAILABLE` undecided.
- **Dependencies:** Shared include of `LPdir_win.c`.
- **Integration role:** WinCE-specific build path.
- **Risks:** Charset conversion feature set is intentionally incomplete/conditional.
- **Study notes:** Comments document unresolved conversion capability assumptions for WinCE.

## FILE: `sources/security/openssl/crypto/README-sparse_array.md`
- **Purpose:** Design documentation for `sparse_array.c`.
- **Important symbols/config:** `OPENSSL_SA_BLOCK_BITS`, `SA_BLOCK_MAX`, `SA_BLOCK_MASK`, `SA_BLOCK_MAX_LEVELS`; dynamic tree-height rules.
- **Dependencies:** Conceptual dependency on `size_t` bit width and compile-time block-size tuning.
- **Integration role:** Explains performance/space tradeoffs used by internal sparse lookup structures.
- **Risks:** Node reclamation is not performed on delete; height never shrinks.
- **Study notes:** Key complexity target is O(log base `SA_BLOCK_MAX` n), often effectively constant for moderate indices.

## FILE: `sources/security/openssl/crypto/aligned_alloc.c`
- **Purpose:** Internal aligned allocation helper with uniform free behavior.
- **Important symbols/config:** `ossl_malloc_align(num, alignment, freeptr, file, line)`; power-of-two alignment validation (`<=65536`); pointer-mask alignment math.
- **Dependencies:** `CRYPTO_malloc`, `ossl_size_add`, alloc error reporters in `mem_alloc_utils`.
- **Integration role:** Backend used by higher-level aligned allocation APIs while preserving standard `CRYPTO_free` path.
- **Risks:** Caller must free `*freeptr`, not returned aligned pointer.
- **Study notes:** Intentionally avoids `_aligned_malloc` to prevent allocator/free mismatch on Windows.

## FILE: `sources/security/openssl/crypto/alphacpuid.pl`
- **Purpose:** Perl generator for Alpha assembly CPUID/utility routines.
- **Important symbols/config:** Emits `OPENSSL_cpuid_setup`, `OPENSSL_atomic_add`, `OPENSSL_rdtsc`, `OPENSSL_cleanse`, `CRYPTO_memcmp`, `OPENSSL_instrument_bus*`.
- **Dependencies:** Perl, target assembler syntax, build rule `GENERATE[alphacpuid.s]`.
- **Integration role:** Architecture-specific low-level primitives for libcrypto.
- **Risks:** Generated assembly is hard to validate automatically; platform-obsolete paths may get low test coverage.
- **Study notes:** `CRYPTO_memcmp` stays constant-time style (accumulate XOR/or).

## FILE: `sources/security/openssl/crypto/arm64cpuid.pl`
- **Purpose:** Generates AArch64 assembly probes and low-level helpers.
- **Important symbols/config:** Probes for AES/SHA/PMULL/SM3/SM4/SHA512/SVE/SVE2/RNG; `OPENSSL_cleanse`; `CRYPTO_memcmp`; RNG byte-fill routines `OPENSSL_rndr_asm` / `OPENSSL_rndrrs_asm`.
- **Dependencies:** `arm-xlate.pl` translator, `arch/arm_arch.h`.
- **Integration role:** Supplies runtime feature probing and fast primitives consumed by `armcap.c` and crypto implementations.
- **Risks:** Uses raw `.inst` encodings for newer instructions; portability depends on assembler/toolchain tolerance.
- **Study notes:** Includes Apple-specific counter register choice in `_armv7_tick` path.

## FILE: `sources/security/openssl/crypto/armcap.c`
- **Purpose:** Runtime ARM/AArch64 capability detection and policy flags.
- **Important symbols/config:** Globals `OPENSSL_armcap_P`, `OPENSSL_arm_midr`, `OPENSSL_armv8_rsa_neonized`; env override `OPENSSL_armcap`; feature bits from `arch/arm_arch.h`.
- **Dependencies:** OS-specific detection paths: Windows APIs, Apple `sysctl`, `getauxval`, or SIGILL probing; assembly probes from `arm64cpuid.S`/`armv4cpuid.S`.
- **Integration role:** Central gate for selecting accelerated implementations (AES, PMULL, SHA, SVE, RNG, SHA3 unroll variants, etc.).
- **Risks:** Complex platform matrix; detection fallback via signals is fragile; policy lists for MIDR tuning can stale as new CPUs appear.
- **Study notes:** Includes microarchitecture-based performance toggles beyond raw ISA availability (e.g., SHA3 worth-using flags).

## FILE: `sources/security/openssl/crypto/armv4cpuid.pl`
- **Purpose:** Generates 32-bit ARM assembly utilities and probe stubs.
- **Important symbols/config:** `OPENSSL_atomic_add` (ldrex/strex or spinlock fallback), `OPENSSL_cleanse`, `CRYPTO_memcmp`, probe entrypoints `_armv7_neon_probe`, `_armv8_*_probe`.
- **Dependencies:** `arm-xlate.pl`, `arch/arm_arch.h`, assembler mode switches for thumb/arm.
- **Integration role:** Feeds CPUID/runtime detection and primitive ops on ARMv4+ targets.
- **Risks:** Legacy compatibility code paths (pre-ARMv6 spinlock) are difficult to exercise.
- **Study notes:** Byte-encoded crypto instructions avoid assembler feature dependency.

## FILE: `sources/security/openssl/crypto/array_alloc.c`
- **Purpose:** Safe array allocation wrappers with overflow-checked size computation.
- **Important symbols/config:** `CRYPTO_malloc_array`, `CRYPTO_calloc`, `CRYPTO_realloc_array`, secure and aligned variants.
- **Dependencies:** `ossl_size_mul` helpers, core allocators (`CRYPTO_malloc/zalloc/realloc/...`).
- **Integration role:** Shared allocation safety layer for libcrypto and providers.
- **Risks:** Caller still responsible for semantic bounds and element lifetime; only arithmetic overflow is guarded.
- **Study notes:** Consistent fail-fast NULL on multiplication overflow.

## FILE: `sources/security/openssl/crypto/asn1_dsa.c`
- **Purpose:** Lightweight DER encode/decode for DSA/ECDSA signature `(r,s)` sequences.
- **Important symbols/config:** Tags `ID_SEQUENCE(0x30)`, `ID_INTEGER(0x02)`; length codec supports content up to `0xffff`.
- **Dependencies:** `BIGNUM`, `WPACKET`, `PACKET`.
- **Integration role:** Internal strict DER handling for signature serialization and parsing.
- **Risks:** Enforces canonical positive INTEGER format; non-canonical encodings rejected (expected but can break permissive inputs).
- **Study notes:** Two-pass length strategy for non-null packet encoding is explicit and clean.

## FILE: `sources/security/openssl/crypto/bsearch.c`
- **Purpose:** OpenSSL custom binary search with optional thunk comparator and flags.
- **Important symbols/config:** `ossl_bsearch()`, flags `OSSL_BSEARCH_VALUE_ON_NOMATCH`, `OSSL_BSEARCH_FIRST_VALUE_ON_MATCH`.
- **Dependencies:** Comparator function(s); `internal/cryptlib.h` for flags.
- **Integration role:** Reused lookup primitive where OpenSSL needs nonstandard match semantics.
- **Risks:** Assumes sorted input and stable comparator contract; `int` sizes/counts may constrain huge tables.
- **Study notes:** “First duplicate” backtracking path is built-in.

## FILE: `sources/security/openssl/crypto/build.info`
- **Purpose:** Build-system manifest for crypto core objects, generated assembly, and arch selection.
- **Important symbols/config:** `SUBDIRS`, `$CPUIDASM_*`, `$CPUID_COMMON`, `SOURCE[...]`, `DEFINE[...]`, `GENERATE[...]`, uplink conditional blocks.
- **Dependencies:** Configure target vars (`asm_arch`, `uplink_arch`, disabled flags), generator Perl scripts.
- **Integration role:** Decides which CPUID/capability implementation gets compiled into libcrypto/providers.
- **Risks:** Misconfigured target mappings silently alter security/performance profile; conditional duplication across modules can drift.
- **Study notes:** `cpuid.c` + `ctype.c` explicitly shared into providers to keep env parsing behavior consistent.

## FILE: `sources/security/openssl/crypto/c64xpluscpuid.pl`
- **Purpose:** Generates TI C64x+ DSP assembly primitives.
- **Important symbols/config:** Routines for `OPENSSL_rdtsc`, `OPENSSL_cleanse`, `CRYPTO_memcmp`, atomic add, CPU wipe, bus instrumentation.
- **Dependencies:** TI assembler dialect, EABI symbol aliasing.
- **Integration role:** Architecture-specific acceleration/support path when targeting C64x+.
- **Risks:** Niche architecture path likely low CI coverage.
- **Study notes:** Includes explicit register scrubbing routine (`OPENSSL_wipe_cpu`), relevant for sensitive data handling.

## FILE: `sources/security/openssl/crypto/comp_methods.c`
- **Purpose:** Build and free built-in SSL compression method stack.
- **Important symbols/config:** `ossl_load_builtin_compressions()`, zlib registration into `STACK_OF(SSL_COMP)`.
- **Dependencies:** `COMP_zlib`, `SSL_COMP` stack APIs, compile flag `OPENSSL_NO_COMP`.
- **Integration role:** Populates per-libctx compression methods (referenced from `context.c`).
- **Risks:** Compression generally discouraged in TLS security contexts; code is guarded by feature flags and method availability.
- **Study notes:** Uses simple integer IDs (`SSL_COMP_ZLIB_IDX`) not wire NIDs.

## FILE: `sources/security/openssl/crypto/context.c`
- **Purpose:** Implements `OSSL_LIB_CTX` lifecycle, default/global context behavior, and indexed subsystem storage.
- **Important symbols/config:** `struct ossl_lib_ctx_st`; init/deinit order comments (`P1/P2` dependencies); default context run-once + thread-local override.
- **Dependencies:** Thread locks/TLS, provider store, method stores, rand context, property/namemap systems, compression methods, FIPS conditionals.
- **Integration role:** Central dependency container for almost all modern OpenSSL runtime state.
- **Risks:** Strict destruction ordering is critical; any new ctx member must be inserted into init/deinit and switch index mapping consistently.
- **Study notes:** `ossl_lib_ctx_get_data()` is the key service locator; review alongside `OSSL_LIB_CTX_*_INDEX` definitions when tracing subsystems.

## FILE: `sources/security/openssl/crypto/core_algorithm.c`
- **Purpose:** Iterates provider algorithm tables and maps them into method stores with pre/post hooks.
- **Important symbols/config:** `ossl_algorithm_do_all()`, callback bundle in `algorithm_data_st`, `algorithm_do_map()` control flow (`-1/0/1` semantics).
- **Dependencies:** Provider query/unquery APIs, store reservation callbacks supplied by caller.
- **Integration role:** Generic engine used by fetch/construction layers across operation IDs.
- **Risks:** Callback contracts are subtle; incorrect reserve/unreserve or pre/post logic can cause missed or duplicate constructions.
- **Study notes:** Distinguishes hard errors vs “already handled by another thread” soft skips.

## FILE: `sources/security/openssl/crypto/core_fetch.c`
- **Purpose:** Method construction orchestration from provider algorithms into permanent or temporary stores.
- **Important symbols/config:** `ossl_method_construct()`, temporary store decision (`no_store && !force_store`), pre/post operation-bit checks.
- **Dependencies:** `OSSL_METHOD_CONSTRUCT_METHOD` vtable (`construct/get/put/destruct/lock`), provider operation bit APIs.
- **Integration role:** Core fetch path for EVP/provider method resolution.
- **Risks:** Store locking and operation-bit races are correctness-critical under concurrency.
- **Study notes:** Always constructs before lookup to honor optional property preference changes from newly loaded providers.

## FILE: `sources/security/openssl/crypto/core_namemap.c`
- **Purpose:** Thread-safe mapping between algorithm names and numeric identities.
- **Important symbols/config:** `OSSL_NAMEMAP`, hashtable (`namenum_ht`), reverse stack (`numnames`), truncation limit `NAMEMAP_NAME_LEN=64`.
- **Dependencies:** locks, TSAN helpers, hashtable, legacy OBJ/EVP databases for pre-population (non-FIPS).
- **Integration role:** Canonical naming bridge for provider and legacy algorithm naming.
- **Risks:** Names longer than 64 bytes are truncated for hash keying (collision/alias behavior must be understood); conflict detection paths raise errors.
- **Study notes:** Lazy pre-population includes compatibility aliases like `RSA-PSS`/OID names.

## FILE: `sources/security/openssl/crypto/cpt_err.c`
- **Purpose:** Registers CRYPTO library reason-string table.
- **Important symbols/config:** `CRYPTO_str_reasons[]`, `ossl_err_load_CRYPTO_strings()`.
- **Dependencies:** ERR subsystem, generated from `util/mkerr.pl`.
- **Integration role:** Human-readable error decoding.
- **Risks:** Generated file; manual edits are overwritten.
- **Study notes:** New reason codes must flow through generator inputs, not direct edits.

## FILE: `sources/security/openssl/crypto/cpuid.c`
- **Purpose:** x86/x86_64 CPUID setup and generic fallbacks for low-level primitives when asm objects absent.
- **Important symbols/config:** `OPENSSL_ia32cap_P[]`, env parser `OPENSSL_ia32cap`, `OPENSSL_cpuid_setup`; fallback `CRYPTO_memcmp`, `OPENSSL_rdtsc`, `OPENSSL_instrument_bus*`.
- **Dependencies:** optional asm entrypoints (`OPENSSL_ia32_cpuid`), internal ctype helpers for locale-agnostic parsing.
- **Integration role:** Initializes CPU capability vector driving optimized code paths.
- **Risks:** Env overrides can disable protections/perf features; parsing supports mask semantics that can surprise users.
- **Study notes:** Special handling clears AVX-related detailed bits when parent capability is off.

## FILE: `sources/security/openssl/crypto/cryptlib.c`
- **Purpose:** Core platform utility routines: fatal reporting, service detection, hard abort (`OPENSSL_die`).
- **Important symbols/config:** Windows-specific `OPENSSL_isservice`, `OPENSSL_showfatal`; non-Windows stderr fallback.
- **Dependencies:** OS APIs (`GetUserObjectInformationW`, EventLog, MessageBox, etc.), signals/abort.
- **Integration role:** Last-resort diagnostics and invariant-failure termination.
- **Risks:** Fatal-path code must avoid secondary failures; platform branches are complex.
- **Study notes:** Uses GUI/eventlog path when no console stderr is available on Windows.

## FILE: `sources/security/openssl/crypto/ctype.c`
- **Purpose:** Locale-independent character classification and case conversion (ASCII-centric, EBCDIC-aware).
- **Important symbols/config:** `ctype_char_map[128]`, `ossl_ctype_check`, fast `ossl_isdigit/isupper/islower/tolower/toupper`.
- **Dependencies:** `openssl/ebcdic.h`, optional charset translation tables.
- **Integration role:** Shared safe parsing primitive (notably CPUID env parsing).
- **Risks:** Intentionally ignores locale behavior; callers expecting locale-aware semantics will differ.
- **Study notes:** EBCDIC paths convert to ASCII before classification.

## FILE: `sources/security/openssl/crypto/cversion.c`
- **Purpose:** Version/build metadata API implementation.
- **Important symbols/config:** `OpenSSL_version_num`, `OPENSSL_version_*`, `OpenSSL_version(int t)` switch for dirs/platform/cpuinfo.
- **Dependencies:** `buildinf.h` generated macros; `OPENSSL_info`.
- **Integration role:** Public version introspection endpoint.
- **Risks:** Windows-context strings depend on run-once init and path retrieval helpers.
- **Study notes:** `OPENSSL_CPU_INFO` delegates to runtime CPU settings availability.

## FILE: `sources/security/openssl/crypto/defaults.c`
- **Purpose:** Exposes default install/module directories; Windows can override from registry (`OSSL_WINCTX` builds).
- **Important symbols/config:** `ossl_get_openssldir`, `ossl_get_modulesdir`, `ossl_get_wininstallcontext`; registry key composition includes major.minor + context.
- **Dependencies:** Windows registry APIs + UTF-16/UTF-8 conversion, run-once init.
- **Integration role:** Supplies canonical path defaults to config/provider loading and info APIs.
- **Risks:** Registry read failures yield NULL/empty pointers in WinCTX mode; callers should handle missing dirs.
- **Study notes:** Non-Windows is compile-time constants (`OPENSSLDIR`, `MODULESDIR`).

## FILE: `sources/security/openssl/crypto/der_writer.c`
- **Purpose:** DER encoding helpers for common primitive/constructed values with optional context tags.
- **Important symbols/config:** `ossl_DER_w_*` functions (boolean, octet string, uint32, BIGNUM, null, sequence begin/end), context-tag helpers `int_start_context/int_end_context`.
- **Dependencies:** `WPACKET`, DER tag constants (`internal/der.h`), BIGNUM internals.
- **Integration role:** Reusable writer utilities for internal DER-producing code paths.
- **Risks:** Correct zero-length subpacket handling is subtle and central; any packet flag misuse can corrupt output framing.
- **Study notes:** Context-tag emission intentionally conditional on whether subpacket wrote bytes.

## FILE: `sources/security/openssl/crypto/deterministic_nonce.c`
- **Purpose:** RFC 6979 deterministic nonce generation for DSA/ECDSA.
- **Important symbols/config:** `ossl_gen_deterministic_nonce_rfc6979`; helpers `bits2int`, `bits2octets`, `int2octets`; KDF setup with `"HMAC-DRBG-KDF"`.
- **Dependencies:** BIGNUM, EVP KDF APIs, core names (`OSSL_KDF_PARAM_*`), constant-time BN helpers.
- **Integration role:** Produces deterministic per-message nonce `k`, reducing RNG-failure risk in signatures.
- **Risks:** Digest/KDF fetch failure or misconfigured provider properties breaks signing path; constant-time handling must remain intact.
- **Study notes:** Retries KDF output until `1 < k < q`; temporary buffers are cleared with `OPENSSL_clear_free`.

## FILE: `sources/security/openssl/crypto/dllmain.c`
- **Purpose:** Windows DLL lifecycle hook for OpenSSL.
- **Important symbols/config:** `DllMain` handles process/thread attach/detach; invokes `OPENSSL_cpuid_setup`, `OPENSSL_thread_stop`, optional destructor.
- **Dependencies:** Windows loader events.
- **Integration role:** Early CPU init and thread cleanup in shared-library deployments.
- **Risks:** Loader-lock constraints apply in `DllMain`; only safe minimal actions should remain here.
- **Study notes:** Cygwin excludes thread-stop call branch.

## FILE: `sources/security/openssl/crypto/ebcdic.c`
- **Purpose:** EBCDIC↔ASCII translation tables and block conversion helpers on EBCDIC platforms.
- **Important symbols/config:** `os_toascii[]`, `os_toebcdic[]`, `ebcdic2ascii`, `ascii2ebcdic`; multiple table variants (`CHARSET_EBCDIC_TEST`, `_OSD_POSIX`, fallback).
- **Dependencies:** `openssl/ebcdic.h`, charset compile defines.
- **Integration role:** Enables protocol/text handling on non-ASCII hosts.
- **Risks:** Platform table correctness is critical; wrong mappings can corrupt data and parsing.
- **Study notes:** Non-EBCDIC builds compile a non-empty translation unit placeholder instead.

## FILE: `sources/security/openssl/crypto/ex_data.c`
- **Purpose:** Generic extensible per-object data index/callback framework.
- **Important symbols/config:** index registration/free (`CRYPTO_get_ex_new_index`, `CRYPTO_free_ex_index`), object attach/get/set/dup/free APIs, class lock handling.
- **Dependencies:** `OSSL_EX_DATA_GLOBAL` in libctx, thread locks, callback stacks.
- **Integration role:** Foundation for attaching custom user/library metadata to many OpenSSL object types.
- **Risks:** Callback ordering/lifetime and thread safety are subtle; cleanup path not intended for concurrent teardown.
- **Study notes:** Free callbacks execute by descending priority after sorting.

## FILE: `sources/security/openssl/crypto/getenv.c`
- **Purpose:** Safe environment variable retrieval with privilege checks and Windows UTF-8 support.
- **Important symbols/config:** `ossl_safe_getenv`; Windows path gated by `OPENSSL_WIN32_UTF8`; glibc `secure_getenv` or `issetugid` fallback.
- **Dependencies:** OS environment APIs, codepage conversions on Windows.
- **Integration role:** Centralized env access for security-sensitive configuration.
- **Risks:** On privileged execution contexts, returns NULL by design; caller must handle absent vars.
- **Study notes:** Windows conversion includes ACP edge-case flags handling.

## FILE: `sources/security/openssl/crypto/ia64cpuid.S`
- **Purpose:** IA-64 assembly implementations of CPUID-adjacent primitives.
- **Important symbols/config:** `OPENSSL_cpuid_setup`, `OPENSSL_rdtsc`, `OPENSSL_atomic_add`, `OPENSSL_cleanse`, `CRYPTO_memcmp`, `OPENSSL_instrument_bus*`.
- **Dependencies:** IA-64 ISA/assembler, platform ABI differences (`ADDP` macro).
- **Integration role:** Hardware-specific low-level path used when IA-64 enabled.
- **Risks:** Legacy architecture path with likely minimal modern runtime coverage.
- **Study notes:** `CRYPTO_memcmp` loop uses predicate/rotating register idioms for constant-time accumulation.

## FILE: `sources/security/openssl/crypto/indicator_core.c`
- **Purpose:** Stores per-libctx indicator callback hook.
- **Important symbols/config:** `INDICATOR_CB`, `OSSL_INDICATOR_set_callback`, `OSSL_INDICATOR_get_callback`.
- **Dependencies:** libctx data index `OSSL_LIB_CTX_INDICATOR_CB_INDEX`.
- **Integration role:** Lightweight callback registry used by indicator/reporting features.
- **Risks:** No internal locking in set/get; thread-safety depends on external synchronization expectations.
- **Study notes:** Allocation/free are minimal wrappers (`OPENSSL_zalloc`/`OPENSSL_free`).

## FILE: `sources/security/openssl/crypto/info.c`
- **Purpose:** Implements `OPENSSL_info()` runtime info strings (paths, CPU settings, seed sources, separators).
- **Important symbols/config:** `ossl_cpu_info_str`, run-once `init_info_strings`, arch-specific capability string formatting.
- **Dependencies:** CPUID globals per architecture, `buildinf.h`, defaults/path helpers, jitterentropy (if enabled).
- **Integration role:** Public introspection surface used by diagnostics and version reporting.
- **Risks:** Output length caps vary by arch; highly formatted strings can truncate if capability sets grow.
- **Study notes:** CPU setting string strips `CPUINFO:` prefix for `OPENSSL_INFO_CPU_SETTINGS` return.

## FILE: `sources/security/openssl/crypto/init.c`
- **Purpose:** Global OpenSSL initialization/cleanup orchestration (`OPENSSL_init_crypto`, `OPENSSL_cleanup`).
- **Important symbols/config:** run-once stages for base, error strings, algorithms, config, async; option bit tracking (`optsdone`); global cleanup destructor flow.
- **Dependencies:** Nearly all core subsystems (threads, rand, conf, providers/libctx, BIO/EVP/ERR/object teardown).
- **Integration role:** Entry point controlling one-time process-wide initialization semantics and shutdown ordering.
- **Risks:** Initialization ordering and recursion guards are critical; option races are handled but complex; cleanup intentionally optional and platform-dependent.
- **Study notes:** `OPENSSL_INIT_LOAD_CONFIG` path has thread-local reentrancy guard to avoid recursive config loading.

