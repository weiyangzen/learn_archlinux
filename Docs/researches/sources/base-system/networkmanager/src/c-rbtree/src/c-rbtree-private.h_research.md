# Research: sources/base-system/networkmanager/src/c-rbtree/src/c-rbtree-private.h

Source group: `group-003923-46ffb71563be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/c-rbtree-private.h`
- Purpose: Test-visible private helpers for decoding `CRBNode::__parent_and_flags` (parent pointer + color/root flags).
- Important symbols/configuration: `c_rbnode_raw()`, `c_rbnode_flags()`, `c_rbnode_is_red()`, `c_rbnode_is_black()`, `c_rbnode_is_root()`, and `C_RBNODE_FLAG_MASK`/flag bits from public header.
- Dependencies: `c-rbtree.h` layout/flags, C11 types, `c-stdaux.h`.
- Integration role: Shared by implementation and tests to inspect internals without exposing them in public API.
- Risks: Relies on pointer-tagging invariants and exact flag mask semantics; misuse outside controlled code can break aliasing/alignment assumptions.
- Study notes: Read together with `c_rbnode_parent()` in the public header to understand “root flag means parent API returns `NULL`”.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/c-rbtree.c`
- Purpose: Core RB-tree algorithms: traversal helpers, insertion fixup, deletion fixup, node linking/unlinking, tree move.
- Important symbols/configuration: alignment `static_assert`s; store ordering helper `c_rbtree_store()` (volatile writes); root-pointer transfer helpers `c_rbnode_pop_root()`/`c_rbnode_push_root()`; rotation/rewire helper `c_rbnode_swap_child()`; insertion path `c_rbtree_paint_path()` + terminal rotations `c_rbtree_paint_terminal()`; deletion path `c_rbnode_rebalance_path()` + `c_rbnode_rebalance_terminal()`.
- Dependencies: public API/types from `c-rbtree.h`, internal flag helpers from `c-rbtree-private.h`, `c-stdaux` assertions/macros.
- Integration role: Single implementation object compiled into `libcrbtree`; provides all exported non-inline functions listed in symbol script.
- Risks: Highly optimized manual rotations are correctness-sensitive; subtle root-tag handling can fail if helper order changes; lockless-read safety is limited to “no loops/UB,” not linearizable correctness.
- Study notes: Follow helper contracts first, then trace by RB cases (insert cases 1–4, delete cases 1.x/2–6); mirrored branches are intentional symmetry, good candidate for invariant-based review.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/c-rbtree.h`
- Purpose: Public API and inline helpers/macros for intrusive RB-tree usage.
- Important symbols/configuration: intrusive structs `CRBNode`/`CRBTree`; tagged field `__parent_and_flags`; init macros `C_RBNODE_INIT`/`C_RBTREE_INIT`; traversal/search helpers; container macro `c_rbnode_entry`; iteration macro family including safe/postorder/unlink variants.
- Dependencies: C11 headers (`assert.h`, `stdalign.h`, `stddef.h`).
- Integration role: Consumer-facing contract; many operations are inline and compile into users directly, while structural ops link to `c-rbtree.c`.
- Risks: Requires callers to respect initialization/linking rules (`c_rbnode_is_linked()` undefined for uninitialized nodes); iterator unlink macros can corrupt tree if loop is broken early.
- Study notes: Distinguish `c_rbnode_unlink_stale()` (does not reinit) vs `c_rbnode_unlink()` (safe wrapper); learn `c_rbtree_find_slot()` as preferred insertion entry point.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/libcrbtree.sym`
- Purpose: Linker version script controlling exported ABI surface.
- Important symbols/configuration: version node `LIBCRBTREE_3`; explicit global symbol allowlist; `local: *;` hides everything else.
- Dependencies: linker support for version scripts and Meson `link_args` wiring.
- Integration role: Enforces stable shared-library API and prevents accidental symbol exports.
- Risks: Missing intended export breaks downstream link/runtime; accidental export suppression can be hard to diagnose without ABI checks.
- Study notes: Compare this file against public non-inline functions in header/c file during API changes.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/meson.build`
- Purpose: Build and test orchestration for `libcrbtree` (shared+static) plus test executables.
- Important symbols/configuration: `both_libraries('crbtree-'+major, 'c-rbtree.c')`; `-fvisibility=hidden`; optional version-script link arg via `dep_cstdaux` variable; install/pkg-config only when not subproject; conditional ptrace tests behind `use_ptrace`.
- Dependencies: Meson, `dep_cstdaux`, optional ptrace-capable environment.
- Integration role: Defines packaging boundary and test matrix used by parent project.
- Risks: Behavior differs for subproject vs standalone install; ptrace-dependent tests may be skipped or unavailable on restricted platforms.
- Study notes: `test-api` links shared lib directly for symbol-visibility validation; others mostly use declared dependency/static path.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/test-api.c`
- Purpose: Smoke test for public API reachability/semantics and symbol visibility from distributed shared library.
- Important symbols/configuration: exercises init/link/unlink/add/move/first/last/next/prev/postorder and iterator macros on mostly empty/simple trees.
- Dependencies: `c-rbtree.h`, runtime assertions.
- Integration role: Catches missing exports and API regressions that compile-time headers alone cannot detect.
- Risks: Shallow functional depth; not a full invariant proof, mainly availability/basic behavior.
- Study notes: Useful checklist of “public surface expected to be callable” when modifying symbol map or inlines.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/test-basic.c`
- Purpose: Invariant-heavy randomized insert/remove stress test using pointer-address ordering.
- Important symbols/configuration: `validate()` checks RB properties (root black, red parent constraints, equal black-height, parent-child consistency); repeated shuffle/add/remove cycles over 512 nodes.
- Dependencies: `c-rbtree.h` plus private color helpers from `c-rbtree-private.h`, libc RNG/alloc.
- Integration role: Primary correctness regression test for balancing logic after each mutation.
- Risks: Address-order keying is test-specific and not representative of domain comparators; uses `rand()%n` shuffle quality but adequate for stress.
- Study notes: Read `validate()` as an executable statement of expected invariants.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/test-map.c`
- Purpose: End-to-end map-style usage with custom comparator, lookup helpers, and all traversal/iterator variants.
- Important symbols/configuration: `Node{key,marker,rb}`; `test_compare`; exercises `c_rbtree_find_slot()` + `c_rbtree_find_entry()`; validates in-order/post-order and safe unlink macro behaviors.
- Dependencies: public API plus private header include, libc alloc/RNG.
- Integration role: Demonstrates idiomatic intrusive-map integration and verifies helper macros under mutation workloads.
- Risks: Comparator casts key through `void*` to integer domain, assuming pointer-width compatibility used by this API pattern.
- Study notes: Good reference for production-style insertion/search loop without open-coding tree descent.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/test-misc.c`
- Purpose: Focused test for `c_rbtree_move()` transfer semantics.
- Important symbols/configuration: builds tree in `t1`, moves to `t2`, verifies emptiness transitions, unlinks all nodes from destination.
- Dependencies: public API and private header, assertions.
- Integration role: Guards O(1) move behavior and root retagging correctness.
- Risks: Narrow scope; does not stress concurrent or edge timing.
- Study notes: Confirms expectation that source becomes empty and destination inherits entire structure without per-node relink.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/test-parallel.c`
- Purpose: Validates lockless-reader safety claims during concurrent structural mutation via instruction-by-instruction ptrace stepping.
- Important symbols/configuration: shared `mmap(MAP_SHARED|MAP_ANON)` context; child inserts/removes; parent runs `test_parent_step()` cycle/valid-pointer check on every `SIGTRAP`; signal protocol `SIGUSR1/SIGURG/SIGUSR2`; skip code `77` for unsupported ptrace/singlestep.
- Dependencies: Linux ptrace/wait/signal/mman/syscall stack, `c-rbtree` API/private helpers.
- Integration role: Verifies implementation promise of “no temporary loops/UB for lockless traversal,” complementing functional RB invariants.
- Risks: Platform-specific and CPU-expensive; validity criterion is structural safety, not lookup completeness/correctness.
- Study notes: Pair with `c_rbtree_store()` comment in implementation to understand memory-order intent.

### FILE: `sources/base-system/networkmanager/src/c-rbtree/src/test-posix.c`
- Purpose: Performance/semantic comparison against POSIX `tsearch(3p)` (glibc RB-tree-based implementation).
- Important symbols/configuration: minimal `PosixRBTree` wrapper (`tsearch/tfind/tdelete/twalk`); timing with `CLOCK_THREAD_CPUTIME_ID`; reports insertion/traversal/lookup/removal nanoseconds.
- Dependencies: `<search.h>` POSIX APIs, libc time/assert, `c-rbtree`.
- Integration role: Benchmark/regression reference and rationale document for intrusive API design tradeoffs.
- Risks: Microbenchmark sensitivity (allocator, CPU scheduling, libc implementation); not a formal benchmark harness.
- Study notes: Comments capture key architectural differences (embedding, traversal context, linked-state checks, removal path costs).

