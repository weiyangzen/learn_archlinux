# Research: sources/base-system/gawk/str_array.c

Source group: `group-002111-2db3f8525417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/node.c`
- **Purpose:** Core `NODE` value management: numeric/string coercion, duplication, reference counting, escape parsing, wide-char conversion, typed-regex node creation, and low-level block allocation.
- **Important symbols/config:** `r_force_number`, `r_format_val`, `r_dupnode`, `make_str_node`, `make_typed_regex`, `r_unref`, `parse_escape`, `str2wstr`/`wstr2str`, `cmp_awknums`; function pointers (`make_number`, `str2number`, `format_val`, `cmp_numbers`) enable pluggable numeric behavior.
- **Dependencies:** `awk.h` types/macros (`NODE`, flags, `getnode`, `emalloc`...), optional MPFR/GMP paths (`HAVE_MPFR`), locale/mbstate APIs, regex teardown via `refree`, and formatter path via `format_args`/`fmt_list`.
- **Integration role:** This is the central value-conversion and value-lifecycle layer used by eval, array indexing, formatting, regex nodes, and multibyte-aware string operations.
- **Risks:** Flag-state invariants are delicate (`NUMCUR/STRING/NUMBER/USER_INPUT`); temporary string mutation for parsing; static buffers in escape/magic-number helpers; locale/MB conversion edge cases; ownership-sensitive frees (`freenode` vs `unref`, shared pointers).
- **Study notes:** Track node flags transitions first, then refcount rules; pay special attention to `Node_elem_new`, typed regex cleanup, and MPFR branches.

### `sources/base-system/gawk/nonposix.h`
- **Purpose:** Portability shims for non-POSIX platforms (mainly MinGW/VMS).
- **Important symbols/config:** `FAKE_FD_VALUE`, MinGW `WIF*`/`WEXITSTATUS` replacements, `w32_status_to_termsig`, `setlocale` remap to `w32_setlocale`, fallback prototypes (`getuid`, `setenv`, `unsetenv`, `strsignal`, etc.).
- **Dependencies:** Platform macros (`__MINGW32__`, `VMS`), replacement implementations under `pc/`.
- **Integration role:** Keeps shared code compiling/running where POSIX process/env APIs are missing or behavior differs.
- **Risks:** Macro semantics may diverge from Unix expectations; redefining `setlocale` is invasive and globally visible.

### `sources/base-system/gawk/printf.c`
- **Purpose:** Full awk-side `printf`/`sprintf` engine: format-string parser, argument selection, integer/float formatting, locale grouping, and output dispatch with redirection.
- **Important symbols/config:** `format_args`, `printf_common`, `do_printf`, `do_sprintf`, `struct flags`, helpers like `format_signed_integer`, `format_unsigned_integer`, `format_float`, `format_out_of_range`, `adjust_flags`, `compute_zero_flag`; supports positional `$`, dynamic `*`, quote flag, and `%C/%S` aliases.
- **Dependencies:** `awk.h` runtime (`NODE`, stack ops, redirection), libc `snprintf`, locale (`LC_NUMERIC`), optional MPFR/GMP formatting paths.
- **Integration role:** Used by both expression evaluation and I/O runtime; also reused by `node.c` for number-to-string formatting.
- **Risks:** High parser complexity and many mode interactions (`do_posix`, `do_traditional`, lint); global `setlocale` toggling is process-wide; many allocation/reallocation paths; subtle width/precision/sign corner cases.
- **Study notes:** Read in this order: parser in `format_args` → `adjust_flags`/`compute_zero_flag` → integer/float formatting helpers.

### `sources/base-system/gawk/profile.c`
- **Purpose:** Bytecode pretty-printer and profiler output generator (`--profile`), reconstructing readable awk source from instruction streams.
- **Important symbols/config:** `pprint` (large opcode dispatcher), `pp_*` stack/string helpers, `pp_func`, `dump_prog`, `redir2str`, namespace printers (`pp_namespace*`), signal dump hooks (`SIGUSR1`/`SIGHUP`).
- **Dependencies:** `awk.h` opcodes/instruction graph, global source/function metadata, comment/namespace structures, profiling counters.
- **Integration role:** Debugging/analysis surface for compiled program IR, functions, includes, and execution counts.
- **Risks:** Opcode switch must stay synchronized with VM opcodes; global static formatter state is non-reentrant; comment/indent/newline handling is easy to regress.
- **Study notes:** Focus on stack discipline (`pp_push`/`pp_pop`) and control-flow constructs (`if/else`, loops, ternary) since most formatting correctness depends on them.

### `sources/base-system/gawk/re.c`
- **Purpose:** Regex compilation/matching abstraction with GNU-regex+optional DFA path or `minrx` fallback; includes dynamic regex caching and syntax selection by mode.
- **Important symbols/config:** `make_regexp`, `research`, `re_update`, `resetup`, `re_cache_get`, `check_bracket_exp`, `using_utf8`; syntax flag `syn`; env toggle `GAWK_NO_DFA`.
- **Dependencies:** `awk.h`, `localeinfo.h`, GNU regex/dfa APIs (`re_compile_pattern`, `dfacomp`, `dfaexec`) and `minrx_*` APIs; escape parser from `node.c`.
- **Integration role:** Central regex backend for match operators, dynamic regex nodes, and RS-as-regex behavior.
- **Risks:** Temporarily writes `s[len]='\0'` (requires writable buffer); mixed-engine behavior differences; DFA intentionally bypassed in some cases due historical bugs; many static caches/flags.
- **Study notes:** Separate compile-time flow (escape translation + engine selection) from run-time flow (`research` decision tree + backref fallback).

### `sources/base-system/gawk/replace.c`
- **Purpose:** Conditional inclusion of replacement implementations for missing libc/system functions.
- **Important symbols/config:** `#include "missing_d/...c"` gated by `HAVE_*` macros; MinGW-specific console-safe stdio workaround and `HAVE_STRFTIME` hack.
- **Dependencies:** `awk.h`/`config.h`, `missing_d` sources, platform macros.
- **Integration role:** Build-time portability glue so upper layers can call expected APIs uniformly.
- **Risks:** Build-configuration sensitivity; potential symbol conflicts if feature detection is wrong.

### `sources/base-system/gawk/str_array.c`
- **Purpose:** Associative array backend for string-indexed arrays, including lookup/insert/remove/clear/list/copy/dump and hash-table growth policy.
- **Important symbols/config:** `str_array_func`, `env_array_func` (special `ENVIRON` hooks), `STR_CHAIN_MAX`, selectable hash (`AWK_HASH`: `awk`, `gst`, `fnv1a`), `grow_table`, `str_find`.
- **Dependencies:** `awk.h` array/NODE APIs, env APIs (`setenv`, `unsetenv`, `environ`), runtime flags (`do_posix`).
- **Integration role:** Primary implementation for awk associative arrays and ENVIRON side effects.
- **Risks:** Collision/perf sensitivity to hash and growth tuning; index-freezing rules are subtle (string identity vs numeric metadata); recursive clear/copy ownership paths can be fragile.
- **Study notes:** Follow lifecycle: `str_lookup` insertion path + freeze rules, then `grow_table` rehashing and `ENVIRON` overrides.

### `sources/base-system/gawk/symbol.c`
- **Purpose:** Symbol table management (globals, params, functions), function parameter scoping, execution contexts, and bytecode instruction pool allocation/free.
- **Important symbols/config:** `init_symbol_table`, `install_symbol`/`lookup`, `install_params`/`remove_params`, `get_symbols`, context API (`new_context`, `push_context`, `pop_context`, `free_context`), instruction allocators (`bcalloc`, `bcfree`), persistent root struct for PMA.
- **Dependencies:** `awk.h`, array ops, persistent allocator hooks (`pma_get_root`, `pma_set_root`), regex cleanup (`refree`) during bytecode teardown.
- **Integration role:** Core compiler/runtime registry and memory-management backbone for symbols and instruction objects.
- **Risks:** Multiple overlapping tables and namespace rewrites can produce subtle resolution behavior; context stack correctness is critical; persistent-state version/option mismatches can break reloads.
- **Study notes:** Build a map of table precedence (`param` > `global` > `func` > `symbol`) and separately trace instruction-pool lifecycle.

### `sources/base-system/gawk/version.c`
- **Purpose:** Exposes build-time package version string.
- **Important symbols/config:** `const char *version_string = PACKAGE_STRING;`
- **Dependencies:** `config.h` for `PACKAGE_STRING`.
- **Integration role:** Used by diagnostics/version output and persistent-state compatibility checks (seen in `symbol.c`).
- **Risks:** Minimal; correctness depends on build metadata generation.

