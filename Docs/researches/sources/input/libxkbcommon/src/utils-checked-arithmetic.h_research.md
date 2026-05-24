# Research: sources/input/libxkbcommon/src/utils-checked-arithmetic.h

Source group: `group-022740-0e58a7831018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/src/util-list.h`
- **Purpose**: Defines a minimal intrusive doubly linked-list API/macros (copied from Wayland, prefix removed) for internal container management without heap-owning list nodes.
- **Important symbols/config**: `struct list`, `list_init/insert/append/remove/empty/is_last`, `container_of`, `list_first_entry`, `list_last_entry`, `list_for_each`, `list_for_each_safe`.
- **Dependencies**: `config.h`, `<stdbool.h>`, `<stddef.h>`; relies on `offsetof` and GNU/C extension `__typeof__`.
- **Integration role**: Shared low-level utility used by other modules to embed `struct list` inside domain structs and iterate efficiently.
- **Risks**: Macro-heavy API has weak type safety; misuse on empty lists can dereference sentinel incorrectly; `container_of`/iteration assumes correct member layout and lifetime discipline.
- **Study notes**: Treat list head as sentinel node; verify all callers initialize heads and use `_safe` iteration when removing during traversal.

### `sources/input/libxkbcommon/src/util-mem.h`
- **Purpose**: Memory/ABI helpers for safe ownership transfer and versioned-struct size validation.
- **Important symbols/config**: `_steal`, `steal(ptr_)` macro (typed on non-Windows), `xkb_check_versioned_struct_size_`, `xkb_check_versioned_struct_size(...)`.
- **Dependencies**: `config.h`, `<assert.h>`, `<stdlib.h>`, `<stdbool.h>`, `xkbcommon/xkbcommon-errors.h`.
- **Integration role**: Supports stable API/ABI boundaries where structs carry a `size` field; centralizes forward/backward compatibility checks.
- **Risks**: `steal` requires pointer-to-pointer semantics; wrong argument type can silently break ownership logic. Version check assumes unknown trailing bytes must be zero for forward-compat.
- **Study notes**: Error semantics are explicit: invalid size, backward incompat, forward incompat; this is a key contract for public-facing extensible structs.

### `sources/input/libxkbcommon/src/utils-checked-arithmetic.h`
- **Purpose**: Provides C23-style checked integer arithmetic (`ckd_add/sub/mul`) with layered fallback paths.
- **Important symbols/config**: Feature probes `__ckd_has_include`, `__ckd_has_builtin`; macro API `ckd_add/sub/mul`; generic dispatch via `_Generic`; generated implementations `__ckd_declare_add/sub/mul`; fallback warning path.
- **Dependencies**: `config.h`; optional `<stdckdint.h>`; compiler builtins (`__builtin_*_overflow`) when available; C11 `_Generic`.
- **Integration role**: Defensive arithmetic layer to prevent overflow/truncation bugs across integer conversions/sizing calculations.
- **Risks**: Complexity is high; behavior varies by compiler mode (`__STRICT_ANSI__`, C standard level). Final fallback (`*(res)=...;0`) does no overflow detection, weakening guarantees on unsupported toolchains.
- **Study notes**: Confirm which branch your build uses; overflow guarantees depend on that branch. The generic path is portability-focused but intricate and should be regression-tested per compiler.

### `sources/input/libxkbcommon/src/utils-numbers.h`
- **Purpose**: Fast, strict numeric parsing and bit utilities avoiding locale/permissive `strto*` behavior.
- **Important symbols/config**: `parse_dec_to_uint32_t/uint64_t`, `parse_hex_to_uint32_t/uint64_t`, `digits__` lookup table, `popcount32`, `next_pow2`.
- **Dependencies**: `config.h`, `<limits.h>`, `<stdbool.h>`, `<stdint.h>`, and `utils.h` (`is_xdigit`).
- **Integration role**: Used where input may be bounded buffers (not necessarily NUL-terminated) and strict token validation is required.
- **Risks**: Return value contract (`-1` for overflow, otherwise consumed length) must be handled carefully; partial-parse success is possible by design. `next_pow2` edge behavior is intentional (`x<=1 -> 1`).
- **Study notes**: Decimal parser checks both multiply/add overflow; hex parser uses table for speed and ASCII-only semantics.

### `sources/input/libxkbcommon/src/utils-paths.c`
- **Purpose**: Implements absolute-path detection with platform-specific rules.
- **Important symbols/config**: `is_absolute_path(const char *path)`, `_WIN32` branch handling UNC/drive forms and separator checks.
- **Dependencies**: `config.h`, `utils.h`, `utils-paths.h`, plus `strlen_safe` and `is_path_separator`.
- **Integration role**: Centralized path classification used before file resolution/loading logic.
- **Risks**: API expects non-NULL/non-empty input (documented precondition); violating it can cause invalid access.
- **Study notes**: Windows logic accepts `\...`, `\\...`, and `X:\...`; non-Windows is simple leading `/`.

### `sources/input/libxkbcommon/src/utils-paths.h`
- **Purpose**: Declares path utilities and normalizes separator logic across OSes.
- **Important symbols/config**: `PATH_SEPARATOR`, `ALT_PATH_SEPARATOR` (Windows), `is_path_separator(s)`, `XKB_EXPORT_PRIVATE bool is_absolute_path(...)`.
- **Dependencies**: `config.h`, `<stdbool.h>`, `utils.h`.
- **Integration role**: Shared include for path separator abstraction; exported-private visibility lets tests/internal components use the symbol.
- **Risks**: Macro form can evaluate arguments multiple times if side-effected expressions are passed.
- **Study notes**: Keep separator decisions routed through this header to avoid platform divergence.

### `sources/input/libxkbcommon/src/utils.c`
- **Purpose**: Implements core utility functions declared in `utils.h`: file mapping/loading, safe file open, ASCII case-insensitive helpers, and `asprintf`/`vasprintf` fallbacks.
- **Important symbols/config**: `map_file`, `unmap_file`, `open_file`, `to_lower`, `istrcmp`, `istrncmp`, conditional `asprintf`/`vasprintf`; `HAVE_MMAP`, `HAVE_ASPRINTF`, `HAVE_VASPRINTF`.
- **Dependencies**: POSIX/file APIs (`open`, `fstat`, `fdopen`, `mmap`, `munmap`, stdio/stdlib), `config.h`, `utils.h`.
- **Integration role**: Foundational runtime services used by parsers/loaders and portability layers.
- **Risks**: Non-`mmap` path reads whole file into memory; callers must pair `map_file`/`unmap_file` consistently across build modes. `open_file` intentionally restricts to regular files, so special-file inputs fail.
- **Study notes**: ASCII-only compare helpers avoid locale surprises; `fdopen` error path explicitly closes fd to prevent leaks.

### `sources/input/libxkbcommon/src/utils.h`
- **Purpose**: Central internal utility header: portability shims, string/memory helpers, ASCII classification, bit helpers, file helpers, compiler attributes, and safety macros.
- **Important symbols/config**: platform guards (`_WIN32`, `HAVE_*`), helpers (`streq*`, `strcpy_safe`, `strlen_safe`, `memdup`, `is_*` char funcs), bit/math macros (`ARRAY_SIZE`, `ROUNDUP`, `msb_pos`, `one_bit_set`), branch prediction (`likely/unlikely`), visibility/attribute macros (`XKB_EXPORT_PRIVATE`, `ATTR_*`), panic/unreachable (`PANIC_UNREACHABLE`), `NOINLINE`.
- **Dependencies**: broad libc headers plus conditional Windows headers/types; declares functions implemented in `utils.c`.
- **Integration role**: Shared substrate for most of libxkbcommon internal code; unifies behavior across compilers/platforms.
- **Risks**: Macro APIs can hide side effects; some helpers assume non-NULL (`streq`) while others are NULL-tolerant (`streq_null`, `strlen_safe`) so mixing them incorrectly can crash.
- **Study notes**: This file is a policy surface: locale-independent text handling, portability abstractions, and compile-time feature negotiation are all centralized here.

