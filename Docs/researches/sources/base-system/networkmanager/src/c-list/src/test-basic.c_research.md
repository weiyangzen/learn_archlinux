# Research: sources/base-system/networkmanager/src/c-list/src/test-basic.c

Source group: `group-003920-364c701859ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/networkmanager/src/c-list/src/c-list.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/c-list/src/c-list.h)
- **Purpose**: Header-only intrusive circular doubly-linked list for C11. Uses a sentinel head node to avoid special-case logic and allow O(1) insert/remove at known positions.
- **Important symbols/config**:
  - `struct CList { CList *next, *prev; }`, `C_LIST_INIT`, `c_list_init()`.
  - Container conversion: `c_list_entry_offset()`, `c_list_entry(...)`.
  - Core mutation: `c_list_link_before/after`, aliases `c_list_link_tail/front`, `c_list_unlink_stale`, `c_list_unlink`.
  - List transforms: `c_list_swap`, `c_list_splice`, `c_list_split`.
  - Access/debug: `c_list_first/last`, `c_list_length`, `c_list_contains`, `c_list_flush`.
  - Iterator macro families: raw and entry-based, with `safe`, `continue`, `safe_unlink` variants.
- **Dependencies**: only standard headers (`stddef.h`, `stdint.h`); GNU-only behavior appears in iterator macros via `__typeof__` (entry iterators require GCC/Clang).
- **Integration role**: foundational utility consumed by local tests and likely reusable by other NetworkManager components as a lightweight internal collection primitive.
- **Risks**:
  - Intrusive API is unsafe if caller links an already-linked node or unlinks uninitialized nodes.
  - `c_list_unlink_stale()` intentionally leaves node self-state stale.
  - `safe_unlink` iterators require full traversal; early break can leave list inconsistent.
  - `c_list_entry()` can compute invalid pointer for sentinel head; must never dereference that value.
- **Study notes**: Understand sentinel-head invariants first, then iterator contracts (`safe` vs `continue` vs `safe_unlink`), then split/splice/swap pointer rewiring.

### [sources/base-system/networkmanager/src/c-list/src/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/c-list/src/meson.build)
- **Purpose**: Build metadata for header-only `libclist` interface and its tests.
- **Important symbols/config**:
  - `libclist_dep = declare_dependency(include_directories: '.', version: meson.project_version())`.
  - If top-level project (`not meson.is_subproject()`): installs `c-list.h` and generates pkg-config metadata (`libclist-<major>`).
  - Defines three test executables: `test-api`, `test-basic`, `test-embed`.
- **Dependencies**: Meson core functions plus `mod_pkgconfig` and project variables (`project_description`, `major`), expected from higher-level build files.
- **Integration role**: exposes include path/version to dependents and wires CI/runtime checks for API and behavior.
- **Risks**:
  - Header-only comment mentions possible future `.so`; packaging assumptions may need revision later.
  - Uses external Meson variables not defined here; fragile if parent build contract changes.
- **Study notes**: Confirm parent `meson.build` defines `major` and `mod_pkgconfig`; verify tests run in both standalone and subproject modes.

### [sources/base-system/networkmanager/src/c-list/src/test-api.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/c-list/src/test-api.c)
- **Purpose**: API surface/symbol-availability smoke test plus basic semantic assertions for exported helpers/macros.
- **Important symbols/config**:
  - `Node` embedding `CList link`.
  - `test_api()` covers null handling, link/unlink, aliases, swap/splice/split, raw iterators, first/last accessors.
  - `test_api_gnu()` (GCC/Clang guarded) exercises entry-based iterator macro symbols.
- **Dependencies**: `assert`, C stdlib headers, and `c-list.h`; GNU branch depends on compiler extensions.
- **Integration role**: ensures distributed/public API is linkable and callable across supported toolchains.
- **Risks**:
  - Focuses mostly on empty/small cases; limited adversarial coverage.
  - Comments mention shared-library linkage, but current library is header-only; intent may outlive implementation.
- **Study notes**: Use this file as API checklist: every public function/macro family should appear here at least once.

### [sources/base-system/networkmanager/src/c-list/src/test-basic.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/c-list/src/test-basic.c)
- **Purpose**: Deterministic behavioral tests for list invariants and mutation operations.
- **Important symbols/config**:
  - `assert_list_integrity()` validates bidirectional pointer consistency along full cycle.
  - `test_iterators()`: raw/safe/continue and `safe_unlink` semantics under mutation.
  - `test_swap`, `test_splice`, `test_split`, `test_flush`, `test_macros`.
  - GNU-only `test_gnu()` checks `c_list_flush` with `__attribute__((cleanup))`.
- **Dependencies**: `c-list.h`, standard assert/runtime headers, GCC/Clang for cleanup-attribute path.
- **Integration role**: main regression net for correctness of pointer rewiring and macro behavior (including single-evaluation guarantee for `c_list_entry`).
- **Risks**:
  - Coverage is scenario-based, not exhaustive/fuzzed.
  - Some locals are linked without explicit init (allowed by API, but easy pattern to misuse elsewhere).
- **Study notes**: `test_split()` blocks are the clearest reference for expected split edge-case behavior.

### [sources/base-system/networkmanager/src/c-list/src/test-embed.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/c-list/src/test-embed.c)
- **Purpose**: Validates container embedding workflow (`Entry` with `CList link`) and entry-typed iteration correctness.
- **Important symbols/config**:
  - `Entry { short foo; CList link; short bar; }`.
  - `test_entry()` checks `c_list_entry`, first/last entry helpers, raw iteration with container conversion, safe removal.
  - `test_entry_gnu()` checks `c_list_for_each_entry` and `_safe` variants under GCC/Clang.
- **Dependencies**: same runtime headers; `c-list.h`; GNU extensions for entry iterator macros.
- **Integration role**: demonstrates intended real-world intrusive usage pattern (payload struct + embedded link) and verifies ordering/data integrity across iteration/removal.
- **Risks**:
  - Assumes strict iterator contract adherence; misuse in callers can still corrupt lists.
  - No concurrency/thread-safety checks (single-threaded assumptions).
- **Study notes**: Best reference for how application structs should embed and traverse `CList` nodes safely.

