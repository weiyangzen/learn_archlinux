# Research: sources/base-system/gawk/bootstrap.sh

Source group: `group-002106-90d576c16301`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/awk.h`

**Purpose**
- Central internal header for gawk runtime/compiler: portability glue, core data model (`NODE`, `INSTRUCTION`), opcode/type enums, global runtime flags/state, and cross-module API declarations.

**Important symbols / configuration**
- Core IR/data types:
  - `NODETYPE`, `OPCODE`, `NODE`, `INSTRUCTION`, `Regexp`, `IOBUF`, `SRCFILE`, `AWK_CONTEXT`.
- Execution/value flags:
  - `NODE.flags` bits (`STRING`, `NUMBER`, `NUMCUR`, `STRCUR`, `USER_INPUT`, `NUMINT`, `REGEX`, etc.).
  - Global `do_flags` bitmask (`DO_POSIX`, `DO_TRADITIONAL`, `DO_LINT_*`, `DO_SANDBOX`, `DO_MPFR`, `DO_CSV`, etc.).
- Platform/feature toggles:
  - `HAVE_MPFR`, `HAVE_UCHAR_H`, `__MINGW32__`, `VMS`, `USE_REAL_MALLOC`, `MEMDEBUG`, etc.
- Stack/refcount helpers:
  - `PUSH/POP/PEEK`, `dupnode`, `unref`, `DEREF`, `force_string`, `force_number`, `fixtype`, `boolval`.
- Memory/block alloc abstractions:
  - `getnode/freenode`, `getbucket/freebucket`, `emalloc/ezalloc/erealloc`.

**Dependencies**
- System headers (`stdio`, `wchar`, `signal`, `sys/stat`, etc.) and optional MPFR/GMP.
- Internal headers: `regex.h`, `dfa.h`, `minrx.h`, `gawkapi.h`, `floatmagic.h`.
- Declares interfaces consumed/provided across `array.c`, `awkgram.c`, `eval.c`, `io.c`, `node.c`, `symbol.c`, `builtin.c`, etc.

**Integration role**
- Defines the ABI contract across nearly all gawk C files.
- Serves as bytecode/runtime “schema”: parser emits `INSTRUCTION`s defined here; evaluator interprets them using macros/flags here.
- Encodes feature compatibility and behavior switches used throughout parse and runtime paths.

**Risks**
- Very high coupling: changes in struct layout/flag semantics can silently break many modules.
- Heavy macro aliasing (field overlays by node type) increases type confusion risk.
- Inline refcount/memory helpers are correctness-critical; misuse can cause leaks/UAF.
- Portability branches are extensive; easy to regress niche platforms.

**Study notes**
- Read with `awkgram.y` and `eval.c` together to map parse output → execution.
- Track `NODE.flags` lifecycle carefully; many semantics depend on bit combinations.
- For numeric behavior, follow both non-MPFR and MPFR branches.


### `sources/base-system/gawk/awkgram.y`

**Purpose**
- Combined lexer + Bison grammar for gawk source parsing.
- Builds bytecode-like instruction lists (`Op_*`) for rules, statements, expressions, functions, includes/namespaces, and builtins.

**Important symbols / configuration**
- Grammar tokens/precedence define awk syntax and ambiguity resolution.
- Parser state globals/kludges:
  - `want_regexp`, `want_source`, `want_namespace`, `in_print`, `in_parens`, `break_allowed`, `continue_allowed`, `rule`.
- Keyword/builtin table:
  - `tokentab[]` maps text → token class/opcode, arity (`A(n)`), compatibility flags (`NOT_OLD`, `NOT_POSIX`, `GAWKX`), and builtin handlers.
- Core constructors/optimizers:
  - `mk_program`, `append_rule`, `mk_assignment`, `optimize_assignment`, `mk_binary`, `mk_boolean`, `mk_condition`, `mk_for_loop`, `mk_getline`.
- Namespace/include/load handling:
  - `@include`, `@nsinclude`, `@load`, `@namespace`; `qualify_name`, `validate_qualified_name`.
- Diagnostics:
  - `yyerror`, `warning_ln`, `lintwarn_ln`, `error_ln`, plus include-stack context.

**Dependencies**
- Depends on `awk.h` for all runtime/compiler types and module APIs.
- Calls into symbol/regex/ext/io helpers (`lookup`, `install_symbol`, `make_regexp`, `load_ext`, `find_source`, etc.).
- Uses global mode flags (`do_lint`, `do_posix`, `do_traditional`, `do_pretty_print`, `do_mpfr`).

**Integration role**
- Front-end of gawk compiler pipeline:
  - source text → tokens → instruction lists → `parse_program()` emits final program via `mk_program()`.
- Drives rule block assembly (`BEGIN`, main rules, `END`, `BEGINFILE`, `ENDFILE`) and jump-target wiring.
- Registers function usage/definition metadata for lint checks.

**Risks**
- Non-reentrant design: many mutable globals and scanner/parser shared state.
- Complex control-flow patching (`break/continue`, conditional/range ops) is brittle.
- Numerous feature-mode branches (POSIX/traditional/lint/mpfr/pretty-print) create high path diversity.
- Inline optimizations may alter semantics if edge cases are missed (assignment/concat/folding).
- Namespace and include timing is subtle (`@namespace` applied in scanner due to parse timing).

**Study notes**
- Start with `parse_program()`, `yylex()`, `mk_program()`, then follow `mk_*` builders.
- Use `tokentab` as the single map for keyword semantics, extension status, and builtin arity.
- Comment-handling path is intertwined with pretty-print/profiling behavior; treat separately from normal parse flow.


### `sources/base-system/gawk/bootstrap.sh`

**Purpose**
- Timestamp bootstrap helper for Git worktrees: `touch`es generated/derived files so build tools don’t treat them as stale.

**Important symbols / configuration**
- Sequential `touch` operations for:
  - autotools artifacts (`aclocal.m4`, `configure`, `configh.in`, `Makefile.in`),
  - parser outputs (`awkgram.c`, `command.c`),
  - docs/info and i18n outputs (`doc/*.info`, `po/*.gmo`, `po/stamp-po`),
  - test/build files (`test/Maketests`, `pc/Makefile.tst`).
- Uses `sleep` between phases to enforce monotonic timestamp ordering.
- Uses `find ... | xargs touch` for bulk file sets.

**Dependencies**
- POSIX shell plus `touch`, `find`, `xargs`, `sleep`.
- Assumes repository layout with `extension/`, `awklib/`, `doc/`, `po/`, etc.

**Integration role**
- Developer/build maintenance utility; not part of runtime.
- Prevents accidental autoreconf/regeneration churn in checked-out sandboxes.

**Risks**
- `find | xargs` without null delimiters is fragile with whitespace/newlines in paths.
- Blind touching can mask genuinely outdated generated files.
- Relies on fixed relative paths; layout drift will silently reduce effectiveness.
- Sleep-based ordering can be flaky on coarse timestamp filesystems.

**Study notes**
- Treat as build hygiene script.
- If modernizing, prefer `find ... -print0 | xargs -0 touch` and explicit existence checks/logging.

