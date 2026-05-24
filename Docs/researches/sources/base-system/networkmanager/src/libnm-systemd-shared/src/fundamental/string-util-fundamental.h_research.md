# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/string-util-fundamental.h

Source group: `group-004069-3966f6f014ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/assert-fundamental.h`

- **Purpose:** Unifies assertion behavior across `SD_BOOT` (EFI) and normal userspace, and routes assertion failures through logging.
- **Important symbols/config:**
  - `assert`, `assert_se`, `assert_not_reached`, `assert_message_se`, `assert_log`.
  - `efi_assert(...)` for boot mode.
  - `log_assert_failed(...)` / `log_assert_failed_unreachable(...)` macros (NM-local override).
  - `ASSERT_PTR`, `ASSERT_SE_PTR`, `ASSERT_NONNEG`, `ASSERT_SE_NONNEG`.
  - `NDEBUG`, `SD_BOOT`, `__COVERITY__` branches materially change behavior.
- **Dependencies:** `macro-fundamental.h`, `log.h`, libc `<assert.h>` when not boot, GLib-style `g_assert_not_reached()` in the NM override path.
- **Integration role:** Core safety contract layer used by almost all other “fundamental” headers.
- **Risks:**
  - In `NDEBUG`, `assert(expr)` becomes `__builtin_unreachable()` on false, which is UB if reached.
  - `assert` is globally redefined; include order and side effects matter.
  - `assert_se` intentionally keeps evaluation/logging semantics unlike standard disabled asserts.
- **Study notes:** Coverity path forces expression evaluation to suppress false positives on side-effect assertions.

---

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/iovec-util-fundamental.h`

- **Purpose:** Lightweight `iovec` helpers, including an EFI-compatible `struct iovec`.
- **Important symbols/config:**
  - `IOVEC_MAKE(base, len)`.
  - `iovec_done()`, `iovec_is_set()`, `iovec_is_valid()`.
  - `SD_BOOT` branch defines `struct iovec` and declares `free()`.
- **Dependencies:** `assert-fundamental.h`, `macro-fundamental.h` (`mfree`), libc `sys/uio.h` outside boot.
- **Integration role:** Common handling for pointer+length buffers in shared code paths.
- **Risks:** `iovec_done()` always frees `iov_base`; callers must only store heap-owned memory there.
- **Study notes:** `iovec_is_valid()` allows `NULL` or zero-length entries; it is a structural sanity check, not deep memory validation.

---

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/logarithm.h`

- **Purpose:** Bit-level math primitives (`log2`, trailing-zero count, popcount).
- **Important symbols/config:**
  - `LOG2ULL`, `LOG2U`, `log2u64`, `log2u`, `log2i`, `log2u_round_up`, `u32ctz`, `popcount`.
  - Contract: `log2(0) == 0`, `log2(1) == 0`.
  - NM disables constant-expression dispatch (`__builtin_choose_expr`) and uses runtime-style forms.
- **Dependencies:** `<stdint.h>`, compiler builtins (`__builtin_clz*`, `__builtin_ctz`, `__builtin_popcount*`).
- **Integration role:** Shared arithmetic helpers for alignment/sizing/bitset logic.
- **Risks:**
  - `log2i(int)` on negative values is not semantically meaningful (bit reinterpretation through unsigned path).
  - `popcount` macro only covers unsigned scalar families in `_Generic`.
- **Study notes:** Guards avoid undefined `clz/ctz` on zero by explicit checks.

---

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/macro-fundamental.h`

- **Purpose:** Central macro toolbox: attributes, warning pragmas, type-safe min/max, overflow-safe math, iteration, pointer/flag utilities, compile-time checks.
- **Important symbols/config:**
  - Attributes: `_cleanup_`, `_pure_`, `_printf_`, `_fallthrough_`, `_noreturn_`, etc.
  - Type-safe ops: `MAX/MIN/MAX3/MAX4`, `CLAMP`, `CMP`, `LESS_BY`.
  - Overflow-safe ops: `ADD_SAFE`, `SUB_SAFE`, `MUL_SAFE`, `INC_SAFE`, `DEC_SAFE`.
  - Misc: `ONCE`, `IN_SET` (up to 20 entries), `TAKE_PTR`, `mfree`, `ROUND_UP`, `DECLARE_FLEX_ARRAY`, `PROJECT_FILE`.
  - `SD_BOOT`, compiler version, and `NM_IGNORED` blocks alter behavior.
- **Dependencies:** Standard integer/type headers; `<sys/param.h>` in non-boot builds.
- **Integration role:** Foundational include for most shared code; establishes coding idioms and safety helpers.
- **Risks:**
  - Heavy reliance on GNU extensions (`typeof`, statement expressions, `_Generic`, builtins) reduces portability.
  - Duplicate macro blocks for `ADD/SUB/MUL_*` appear in-file (maintenance hazard).
  - `PROJECT_FILE` currently maps to full `__FILE__` in this NM variant.
- **Study notes:** `ONCE` is explicitly not a full `pthread_once` replacement; it only atomically flips a flag.

---

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/memory-util-fundamental.h`

- **Purpose:** Memory clearing/erasure helpers, cleanup-on-scope-exit patterns, and alignment utilities.
- **Important symbols/config:**
  - `memzero`, `explicit_bzero_safe`.
  - `CLEANUP_ERASE`, `CLEANUP_ERASE_PTR`, `CLEANUP_ARRAY`.
  - Trivial destructor/cleanup generator macros.
  - Alignment helpers: `ALIGN_TO`, `ALIGN_DOWN`, `ALIGN_OFFSET`, `ALIGN_PTR`, `CAST_ALIGN_PTR`.
- **Dependencies:** libc/EFI `memset` APIs, `assert-fundamental.h`, `macro-fundamental.h`.
- **Integration role:** Security- and correctness-oriented utility layer used by buffer-owning code.
- **Risks:**
  - Cleanup macros require GCC/clang cleanup attribute semantics.
  - `CLEANUP_ERASE_PTR` expects pointer-to-pointer plus correct size; misuse can erase wrong memory.
  - `ALIGN_TO*` overflow sentinel (`SIZE_MAX`/`UINT64_MAX`) must be checked by callers.
- **Study notes:** Boot path uses inline asm barrier after `memset` to reduce wipe-elision risk.

---

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/sha256-fundamental.c`

- **Purpose:** SHA-256 implementation (glibc-derived) for streaming and one-shot hashing.
- **Important symbols/config:**
  - Public flow: `sha256_init_ctx` → `sha256_process_bytes` → `sha256_finish_ctx`; shortcut `sha256_direct`.
  - Internal: `sha256_process_block`, constants `K[64]`, padding `fillbuf`.
  - Endianness via `SWAP`/`SWAP64`; alignment fast-path via `IS_ALIGNED32`.
- **Dependencies:** `sha256-fundamental.h`, `unaligned-fundamental.h`, `memory-util-fundamental.h`, `assert-fundamental.h`, `nm-sd-adapt-shared.h`, string/EFI string.
- **Integration role:** Shared cryptographic digest primitive for components needing deterministic hashes.
- **Risks:**
  - API asserts `buffer != NULL` even for `len == 0`; stricter than many hash APIs.
  - `sha256_process_bytes_and_size` companion (header) makes size-dependent digests architecture-sensitive.
  - Not documented as constant-time; unsuitable assumption for secret-dependent timing contexts.
- **Study notes:** Buffer is 128 bytes to handle block processing plus padding/length tail without extra allocations.

---

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/sha256-fundamental.h`

- **Purpose:** Declares SHA-256 context layout and public API.
- **Important symbols/config:**
  - `SHA256_DIGEST_SIZE`.
  - `struct sha256_ctx` with chaining state, total length union (`total64` / `total[2]`), and 128-byte buffer union.
  - API: init/process/finish, `sha256_direct`, `SHA256_DIRECT`.
  - `sha256_process_bytes_and_size()` prepends `size_t len` bytes before payload.
- **Dependencies:** `<stddef.h>`, `<stdint.h>`.
- **Integration role:** Contract for callers doing incremental or direct hashing.
- **Risks:**
  - `sha256_process_bytes_and_size()` is not cross-platform canonical unless `size_t` width/endianness are fixed externally.
  - `SHA256_DIRECT` returns pointer to caller-provided/compound-literal buffer; lifetime rules matter.
- **Study notes:** `TOTAL64_low/high` macros encode endian-specific word ordering for final bit-length emission.

---

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/string-util-fundamental.c`

- **Purpose:** Implements prefix/suffix string helpers over `sd_char`.
- **Important symbols/config:**
  - `startswith`, `startswith_no_case`, `endswith`, `endswith_no_case`.
  - Large `strverscmp_improved` implementation is present but NM-disabled (`NM_IGNORED`).
- **Dependencies:** `string-util-fundamental.h`, `macro-fundamental.h`, optional `<ctype.h>` in non-boot build.
- **Integration role:** Common textual matching primitives reused across config/parsing code.
- **Risks:**
  - Functions assert non-NULL inputs; callers must pre-normalize nullable strings.
  - Return type is non-const pointer derived from const input; can enable accidental mutation.
  - Header declares `strverscmp_improved`; this file’s disabled block means definition must come elsewhere or stay unused.
- **Study notes:** Empty suffix is treated as match at the string terminator (returns end pointer).

---

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/fundamental/string-util-fundamental.h`

- **Purpose:** String abstraction layer bridging UTF-16 EFI (`SD_BOOT`) and normal `char` builds, plus helper APIs/macros.
- **Important symbols/config:**
  - `sd_char` typedef and `STR_C(...)`.
  - In boot mode, remaps `strlen/strcmp/...` to `*16` variants.
  - Equality/case macros, pointer-safe compare wrappers, `strlen_ptr`, `strempty`, `yes_no`, `on_off`.
  - `memory_startswith`, `STRV_FOREACH`, ASCII classification helpers.
  - Declares `strverscmp_improved`.
- **Dependencies:** EFI headers in boot mode or libc `<string.h>`, plus `assert-fundamental.h`, `macro-fundamental.h`.
- **Integration role:** Enables shared source to compile against two character models with minimal call-site branching.
- **Risks:**
  - Global macro remapping of standard string names can surprise includers if header ordering is inconsistent.
  - `memory_startswith` pointer arithmetic returns byte pointer; caller must cast appropriately.
  - Possible declaration/definition mismatch risk for `strverscmp_improved` in this NM fork.
- **Study notes:** ASCII helpers are locale-independent by design, avoiding `ctype` locale side effects.

