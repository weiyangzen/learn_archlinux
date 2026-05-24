# Research: sources/base-system/polkit/test/mocklibc/src/netgroup-debug.c

Source group: `group-004355-1820fb092e14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/polkit/test/mocklibc/src/Makefile.am`
- **Purpose:** Automake build definition for the mock libc test components.
- **Important symbols/configuration:**
  - Builds shared lib: `libmocklibc.la` from `pwd.c grp.c netdb.c netgroup.c netgroup.h`.
  - Builds debug binary: `mocklibc-debug-netgroup` from `netgroup-debug.c netgroup-debug.h`, linked with `libmocklibc.la`.
  - Includes `$(top_srcdir)/git.mk` if present.
- **Dependencies:** Autotools/Libtool conventions (`lib_LTLIBRARIES`, `bin_PROGRAMS`, `LDADD`).
- **Integration role:** Produces the test-only libc shim and a netgroup inspection utility used by polkit test infrastructure.
- **Risks:** Build list is manual; missing files/symbol drift can break link steps.
- **Study notes:** Check higher-level test harness for how `libmocklibc.la` is preloaded or linked into tests.

---

### `sources/base-system/polkit/test/mocklibc/src/grp.c`
- **Purpose:** Mock implementations of group database APIs (`getgr*`, `setgrent`, `endgrent`, `getgrouplist`) backed by a file.
- **Important symbols/configuration:**
  - Env var: `MOCK_GROUP` controls source file path.
  - Global state: `static FILE *global_stream` for iterative APIs.
  - Implements fallback behavior in `getgrouplist` (ensures default `gid` inclusion).
- **Dependencies:** `<grp.h>` parsing helpers (`fgetgrent`), libc I/O/string APIs.
- **Integration role:** Allows tests to control group lookups deterministically without host `/etc/group`.
- **Risks:**
  - Not thread-safe (`global_stream` shared).
  - `getgrouplist` can return duplicate gids if user appears multiple times across entries.
  - Return pointers from `fgetgrent` are libc-managed/static-ish; lifetime assumptions are fragile.
- **Study notes:** Validate caller expectations around `getgrouplist` duplicates/order and `*ngroups` contract.

---

### `sources/base-system/polkit/test/mocklibc/src/netdb.c`
- **Purpose:** Mock netgroup-related libc APIs (`setnetgrent`, `getnetgrent`, `endnetgrent`, `innetgr`) using custom parser/iterator.
- **Important symbols/configuration:**
  - Macro `INNETGR_CHECK(match, value)` performs optional-field matching.
  - Global cache/state: `global_netgroup_head`, `global_iter`.
  - Success convention comment: netgroup methods return `1` success, `0` failure.
- **Dependencies:** Internal `netgroup.h` API (`netgroup_parse_all`, `netgroup_find`, iterator/free functions); `<netdb.h>`.
- **Integration role:** Provides deterministic netgroup resolution for authorization-related tests.
- **Risks:**
  - Global state not thread-safe/reentrant.
  - `setnetgrent` frees all data on missing group; callers holding prior pointers would be invalidated.
  - `innetgr` reparses file every call (performance acceptable for tests, but behavior differs from cached systems).
- **Study notes:** Compare behavior with glibc edge cases (null host/user/domain semantics, iteration reset expectations).

---

### `sources/base-system/polkit/test/mocklibc/src/netgroup-debug.c`
- **Purpose:** CLI/debug printer for parsed netgroup structures and unrolled recursive expansion.
- **Important symbols/configuration:**
  - `netgroup_debug_print_entry/group/group_unrolled/all`.
  - `main`: no args prints all groups; one arg prints specified group unrolled; missing group exits `1`.
- **Dependencies:** `netgroup-debug.h` and transitively `netgroup.h`; stdio/stdlib.
- **Integration role:** Developer/test aid to inspect parser and recursion behavior.
- **Risks:**
  - No explicit free of `groups` before exit (minor leak in short-lived tool).
  - No usage/help output for invalid arg counts.
- **Study notes:** Useful as a fixture verifier when crafting `MOCK_NETGROUP` input files.

---

### `sources/base-system/polkit/test/mocklibc/src/netgroup-debug.h`
- **Purpose:** Public declarations for netgroup debug-print helpers.
- **Important symbols/configuration:** Function declarations for entry/group/all/unrolled printers.
- **Dependencies:** Includes `netgroup.h` and `<stdio.h>`.
- **Integration role:** Shared interface between debug tool implementation and potential other test utilities.
- **Risks:** Header comments mention behavior but no explicit ownership/lifetime notes for passed pointers.
- **Study notes:** Keep synchronized with `netgroup-debug.c` if adding new entry types/formatting.

---

### `sources/base-system/polkit/test/mocklibc/src/netgroup.c`
- **Purpose:** Core parser, data model, traversal, and memory management for mock netgroup DB.
- **Important symbols/configuration:**
  - Env var: `MOCK_NETGROUP`.
  - Triple regex: `NETGROUP_TRIPLE_REGEX` for `(host,user,domain)`.
  - Recursion cap: `NETGROUP_MAX_DEPTH` via iterator stack.
  - Key APIs: `netgroup_parse_all`, `netgroup_parse_line`, `netgroup_parse_entry`, `netgroup_find`, `netgroup_iter_next`, and free helpers.
- **Dependencies:** POSIX regex (`regcomp/regexec`), `getline`, libc alloc/string/ctype; data contracts from `netgroup.h`.
- **Integration role:** Backend engine used by `netdb.c` mock libc calls and debug binary.
- **Risks:**
  - `regcomp` static init is not synchronized (thread race possibility).
  - Child group cycles rely on depth cap; silently truncates traversal by returning `NULL` once exceeded.
  - Some allocation failure paths return `NULL` without cleaning earlier local allocations (small leak risk in parse errors).
  - `parser_copy_word` tokenization is whitespace-based only; malformed lines/comments handling is minimal.
- **Study notes:** Focus on cycle behavior, malformed input handling, and whether parser should support comments/continuations.

---

### `sources/base-system/polkit/test/mocklibc/src/netgroup.h`
- **Purpose:** Data structures and API contract for mock netgroup parsing/iteration.
- **Important symbols/configuration:**
  - `NETGROUP_MAX_DEPTH 32`.
  - Structs: `netgroup`, `entry` (union of child/triple), `netgroup_iter`.
  - Public lifecycle/parse/find/iterate function declarations.
- **Dependencies:** Paired with `netgroup.c`; consumed by `netdb.c` and debug code.
- **Integration role:** Central interface layer that decouples netgroup parser internals from libc-facing wrappers.
- **Risks:** Fixed-depth iterator size is compile-time and may be insufficient for deeply nested test data.
- **Study notes:** If tests need deeper nesting, depth constant and iterator behavior are primary adjustment points.

---

### `sources/base-system/polkit/test/mocklibc/src/pwd.c`
- **Purpose:** Mock passwd database APIs (`getpw*`, `setpwent`, `endpwent`) backed by file input.
- **Important symbols/configuration:**
  - Env var: `MOCK_PASSWD`.
  - Global state: `static FILE *global_stream`.
  - Lookup-by-name/uid implemented via linear scan over `fgetpwent`.
- **Dependencies:** `<pwd.h>` and libc I/O/string/sys types.
- **Integration role:** Enables predictable user-account resolution in tests independent of system `/etc/passwd`.
- **Risks:**
  - Not thread-safe due to global stream.
  - Linear scans per lookup; acceptable for test scale.
  - Returned entries depend on libc `fgetpwent` storage semantics.
- **Study notes:** Mirror analysis with `grp.c`; behavior parity across mock passwd/group layers matters for auth tests.

