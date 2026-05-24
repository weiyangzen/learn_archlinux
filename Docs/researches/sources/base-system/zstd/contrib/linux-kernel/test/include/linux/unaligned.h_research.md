# Research: sources/base-system/zstd/contrib/linux-kernel/test/include/linux/unaligned.h

Source group: `group-009566-98af06722c8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/compiler.h`
- **Purpose:** Minimal Linux-compat compiler-attribute shim for tests.
- **Important symbols/config:** `inline` (redefined as `__inline __attribute__((unused))`), `noinline`, `fallthrough`.
- **Dependencies:** Compiler support for GCC-style attributes.
- **Integration role:** Lets kernel-style code compile in non-kernel test harnesses without pulling full kernel headers.
- **Risks:** Redefining `inline` globally can surprise other headers; portability is tied to GCC/Clang attributes.
- **Study notes:** This is a compatibility layer, not a full semantic replacement of Linux `compiler.h`.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/errno.h`
- **Purpose:** Tiny errno shim.
- **Important symbols/config:** Only `EINVAL` (`22`) is defined.
- **Dependencies:** None.
- **Integration role:** Supports code paths returning `-EINVAL` (notably xxhash update APIs here).
- **Risks:** Incomplete errno surface; any use beyond `EINVAL` will fail.
- **Study notes:** Intentionally narrow for this test environment.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/kernel.h`
- **Purpose:** Kernel utility macro subset.
- **Important symbols/config:** `WARN_ON(x)` (no-op), `ALIGN`, `ALIGN_MASK`, `PTR_ALIGN`.
- **Dependencies:** Uses GNU `typeof`.
- **Integration role:** Provides alignment helpers expected by kernel-origin code.
- **Risks:** `WARN_ON` suppression removes diagnostics; macros assume power-of-two alignment semantics.
- **Study notes:** Behavior-focused stubs; debug observability is intentionally stripped.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/limits.h`
- **Purpose:** Pass-through wrapper.
- **Important symbols/config:** Includes standard `<limits.h>`.
- **Dependencies:** libc headers.
- **Integration role:** Preserves Linux include-path expectations while using host C limits.
- **Risks:** Host toolchain/platform differences propagate directly.
- **Study notes:** Pure indirection header.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/math64.h`
- **Purpose:** 64-bit division helper shim.
- **Important symbols/config:** `div_u64(dividend, divisor)` macro maps to plain `/`.
- **Dependencies:** Native integer division.
- **Integration role:** Satisfies kernel-style API usage in userspace tests.
- **Risks:** No kernel-specific edge handling; divide-by-zero behavior is unchanged C UB.
- **Study notes:** Minimal API-shape compatibility only.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/module.h`
- **Purpose:** Module/export macro shim for non-kernel builds.
- **Important symbols/config:** `EXPORT_SYMBOL`, `EXPORT_SYMBOL_GPL` create `void* __symbol = symbol`; `MODULE_LICENSE`, `MODULE_DESCRIPTION` are no-ops.
- **Dependencies:** Symbol names and function/object visibility in C.
- **Integration role:** Keeps kernel-style export annotations syntactically valid.
- **Risks:** Export macros introduce global aliases that may collide; metadata macros provide no runtime/license behavior.
- **Study notes:** Useful for compile-link compatibility, not module semantics.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/printk.h`
- **Purpose:** Logging stub.
- **Important symbols/config:** `pr_debug(...)` no-op.
- **Dependencies:** None.
- **Integration role:** Removes kernel logging dependency from test code.
- **Risks:** Drops debug output entirely, making troubleshooting harder.
- **Study notes:** Common in lightweight harnesses; consider temporary instrumentation when debugging.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/stddef.h`
- **Purpose:** Pass-through wrapper.
- **Important symbols/config:** Includes standard `<stddef.h>`.
- **Dependencies:** libc headers.
- **Integration role:** Maintains Linux-style include names.
- **Risks:** None beyond host standard library variance.
- **Study notes:** Boilerplate compatibility header.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/swab.h`
- **Purpose:** Byte-swap helpers.
- **Important symbols/config:** `swab32`, `swab64` use `__builtin_bswap32/64`.
- **Dependencies:** Compiler builtins.
- **Integration role:** Supports endian-conversion helpers used by hashing/unaligned reads.
- **Risks:** No `swab16`; compiler portability depends on builtin availability.
- **Study notes:** Efficient, typically compiles to single instructions on modern CPUs.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/types.h`
- **Purpose:** Basic type bridge.
- **Important symbols/config:** Pulls `<stddef.h>` and `<stdint.h>`.
- **Dependencies:** Standard C headers.
- **Integration role:** Provides `size_t`, fixed-width ints for Linux-style includes.
- **Risks:** Does not define full kernel typedef set (`u32`, etc.) unless consumers use stdint names.
- **Study notes:** Very reduced surface vs real kernel `types.h`.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/unaligned.h`
- **Purpose:** Unaligned load/store helpers for LE/BE data access in userspace tests.
- **Important symbols/config:** Endianness detection (`__LITTLE_ENDIAN`, `_IS_LITTLE_ENDIAN`), scalar helpers (`get_unaligned_le32`, `put_unaligned_be64`, etc.), generic macros (`__get_unaligned_*`, `__put_unaligned_*`, `get_unaligned`, `put_unaligned`).
- **Dependencies:** `<assert.h>`, `<linux/types.h>`, GCC builtins (`__builtin_memcpy`, `__builtin_choose_expr`, byte-swap builtins), GNU `typeof`.
- **Integration role:** Core utility for xxhash fast paths reading unaligned words safely.
- **Risks:**
  - `_swap16` appears incorrect (`0xF`/`0xF0` masks) and likely should be byte masks; current logic only handles nibbles.
  - Several conversion calls ignore returned swapped value (`_swap16(val)`/`_swap32(val)`/`_swap64(val)` without assignment), so endian fixups may be ineffective.
  - `get_unaligned_be16`/`put_unaligned_be16` are referenced but not defined.
- **Study notes:** This file is the highest-risk shim in this batch; verify with targeted endian/unaligned tests before trusting cross-endian behavior.

### `sources/base-system/zstd/contrib/linux-kernel/test/include/linux/xxhash.h`
- **Purpose:** Full xxHash32/64 API plus implementation embedded in a test-kernel-style header.
- **Important symbols/config:**
  - API macro: `XXH_API` = `static inline __attribute__((unused))` (header-only linkage).
  - Hash entry points: `xxh32`, `xxh64`, and wordsize wrapper `xxhash`.
  - Streaming state structs: `xxh32_state`, `xxh64_state`.
  - Streaming ops: `*_reset`, `*_update`, `*_digest`, `*_copy_state`.
  - Constants/primitives: `PRIME32_*`, `PRIME64_*`, `xxh_rotl32/64`, round/merge-round helpers.
- **Dependencies:** `linux/unaligned.h`, `linux/errno.h`, `linux/kernel.h`, `linux/module.h`, `linux/types.h`; compiler builtins for memcpy/memset; endian behavior from unaligned helpers.
- **Integration role:** Provides deterministic high-speed non-cryptographic hashing for kernel-style test code without external linkage.
- **Risks:**
  - Correctness depends on `unaligned.h`; endian/swap issues there can silently corrupt hashes.
  - Header-embedded implementation increases per-TU code size (though `static inline` avoids symbol clashes).
  - `xxh*_update` returns `-EINVAL` on `input == NULL` even if `len == 0`; callers must obey strict non-null contract.
- **Study notes:** Algorithm structure matches canonical xxHash flow (block rounds, tail processing, avalanche finalization); best validation path is known test vectors across LE/BE and streaming vs one-shot parity.

