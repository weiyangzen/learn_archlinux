# Research: sources/graphics/mesa/src/compiler/rust/depth_first_search.rs

Source group: `group-020881-3f259321c108`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.clang-format`
- **Purpose:** C/C++ formatting policy for this Rust compiler subdir (mainly helper C headers/sources).
- **Important config:** `BasedOnStyle: InheritParentConfig`, `ColumnLimit: 0` (no hard wrap), `SpaceBeforeParens: ControlStatementsExceptControlMacros`.
- **Dependencies:** Inherits parent Mesa formatting config.
- **Integration role:** Keeps C glue (`rust_helpers.c/.h`, `bindings.h`) style-consistent with broader tree.
- **Risks:** `ColumnLimit: 0` can allow very long lines if contributors are not disciplined.
- **Study notes:** Formatting strategy is “local overrides on top of parent,” not standalone style.

### `.rustfmt.toml`
- **Purpose:** Rust formatting baseline.
- **Important config:** `max_width = 80`.
- **Dependencies:** Rustfmt toolchain.
- **Integration role:** Enforces narrow line width across Rust modules in this subcomponent.
- **Risks:** Minimal config; behavior otherwise depends on rustfmt defaults/version.
- **Study notes:** Very conservative formatter policy; likely chosen for Mesa-wide readability norms.

### `as_slice.rs`
- **Purpose:** Generic trait abstraction for types exposing contiguous storage plus static metadata.
- **Important symbols/configuration:** `trait AsSlice<T> { as_slice, as_mut_slice, attrs }`; blanket impl for `Box<A>` forwarding via `Deref`/`DerefMut`.
- **Dependencies:** `std::ops::{Deref, DerefMut}`.
- **Integration role:** Lets APIs accept owned/wrapped slice-like containers uniformly.
- **Risks:** `attrs()` requires `'static` metadata; implementors must ensure that contract.
- **Study notes:** Pattern is simple delegation; likely used by NIR-facing typed arrays/attributes.

### `bindings.h`
- **Purpose:** Bindgen input header defining C surface exposed to Rust.
- **Important symbols/configuration:** Includes `util/memstream.h`, `rust_helpers.h`, `nir.h`.
- **Dependencies:** Mesa util + NIR C headers, local helper header.
- **Integration role:** Single aggregation point for generated `bindings.rs`.
- **Risks:** Any include churn affects generated bindings and downstream Rust API shape.
- **Study notes:** Keep this file minimal; Meson bindgen allowlists control actual exported symbol scope.

### `bindings.rs`
- **Purpose:** Placeholder source file so rustfmt/structured source ordering stays happy.
- **Important symbols/configuration:** Intentionally empty comment-only file.
- **Dependencies:** Replaced/augmented by generated bindgen output in build.
- **Integration role:** Build-system compatibility shim.
- **Risks:** Misunderstanding could lead contributors to edit this instead of generated bindings path.
- **Study notes:** Real bindings come from `rust.bindgen(...)` in Meson.

### `bitset.rs`
- **Purpose:** Dense bitset implementation plus lazy expression streams for set algebra.
- **Important symbols/configuration:** `BitSet<K>`, `IntoBitIndex`/`FromBitIndex`, `BitSetStreamTrait`, `BitSetStream`, `binop!` macro implementing `& | ^ -` and assign ops, `find_aligned_unset_range`.
- **Dependencies:** std ops/iter; internal heavy reuse in CFG/dataflow/DFS.
- **Integration role:** Core utility for compiler analyses (visited sets, worklists, loop/reachability sets).
- **Risks:**  
  - Correctness depends on strict bit-index bijection contracts.  
  - `find_aligned_unset_range` is bit-trick-heavy and assert-driven.  
  - `remove` grows storage via `reserve_words`, which may be surprising for sparse removals.
- **Study notes:** Tests are extensive and cover algebra, alignment helper, and edge cases; stream model avoids temporaries for chained set expressions.

### `cfg.rs`
- **Purpose:** Control-flow graph container with reverse-postorder layout, dominance, and loop-header inference.
- **Important symbols/configuration:** `CFGNode`, `CFG`, `CFGBuilder`, `rev_post_order_sort`, `calc_dominance`, `detect_loops`, `dominates`, `loop_header_index`, `loop_depth`.
- **Dependencies:** `bitset`, `depth_first_search`, `HashMap`.
- **Integration role:** Foundational graph model consumed by analyses (e.g., dataflow) and likely optimization passes.
- **Risks:**  
  - Uses `unsafe` vector placement during reorder (`as_mut_ptr().write`, `set_len`); correctness relies on unique index mapping invariants.  
  - Builder edge API naming (`add_edge(s, p)` doc says edge but params can be read ambiguously) needs careful caller discipline.  
  - Assumes entry node index 0.
- **Study notes:** Loop detection matches a formal definition (dominance + back-edge reachability without header traversal), including irreducible-flow tests.

### `dataflow.rs`
- **Purpose:** Generic forward/backward worklist dataflow solvers over `CFG`.
- **Important symbols/configuration:** `FIFOSet` (unique FIFO), `BackwardDataflow`, `ForwardDataflow`, closure-based `transfer` and `join`, initial full pass + queued reprocessing.
- **Dependencies:** `cfg::CFG`, `bitset::BitSet`, `VecDeque`.
- **Integration role:** Reusable engine for liveness/reachability-like analyses without duplicating solver logic.
- **Risks:**  
  - Convergence/termination relies on monotonic transfer/join properties of user-provided closures.  
  - No built-in widening/iteration cap except what client logic provides.
- **Study notes:** Tests validate reachability/origin propagation and same-node back-edge handling.

### `depth_first_search.rs`
- **Purpose:** Iterative DFS framework trait with `pre/edge/post` hooks.
- **Important symbols/configuration:** `DepthFirstSearch` trait, `dfs` function, explicit stack (`DFSEntry`), seen-set via `BitSet`.
- **Dependencies:** `bitset::BitSet`.
- **Integration role:** Shared traversal primitive used by CFG sorting, dominance indexing, back-edge detection, reachability.
- **Risks:** API assumes node IDs are `usize` and graph is externally well-formed.
- **Study notes:** Iterative design avoids recursion depth issues; `edge` hook fires for all edges, even to already-seen nodes.

### `lib.rs`
- **Purpose:** Crate module manifest.
- **Important symbols/configuration:** `pub mod ...` exports for utilities, CFG/dataflow/DFS, memstream/NIR wrappers.
- **Dependencies:** Internal module graph.
- **Integration role:** Defines public crate surface for this compiler Rust static lib.
- **Risks:** Module-order/linkage issues if build-generated `bindings` is missing/misordered.
- **Study notes:** Presence of both analysis utilities and NIR FFI wrappers indicates mixed infrastructure + IR API crate.

### `memstream.rs`
- **Purpose:** Safe-ish Rust wrapper over Mesa/C memstream (`u_memstream`) and `FILE*` operations.
- **Important symbols/configuration:** `MemStream` with pinned `MemStreamImpl`, methods `new/flush/reset/take/take_utf8_string_lossy/position/seek/c_file`.
- **Dependencies:** `crate::bindings` (`u_memstream_*`, helper libc wrappers), `std::pin`.
- **Integration role:** Bridge for C APIs that print/write via `FILE*` (used by instruction printer).
- **Risks:**  
  - Unsafe FFI and raw pointer slice creation; safety depends on `u_memstream` invariants and no external mutation through `c_file`.  
  - `Drop` must always run to close/free correctly.
- **Study notes:** Pinning prevents moving self-referential C-owned pointers; `as_slice` always flushes first for coherence.

### `meson.build`
- **Purpose:** Build orchestration for Rust compiler library, C helper static lib, bindgen generation, tests, and proc-macro helper.
- **Important symbols/configuration:** `_compiler_rs_sources`, `_compiler_binding_types` allowlist, `_compiler_bindgen_args`, clippy/rust lint arg relaxations, `rust.bindgen(...)`, `_libcompiler_rs`, conditional `rust.test(...)`, `dep_syn` and `_libcompiler_proc_rs`.
- **Dependencies:** Meson Rust module, bindgen, Mesa headers/deps (`idep_nir_headers`, `idep_mesautil`), `syn` crate.
- **Integration role:** Central integration point tying Rust sources to Mesa build and generated FFI.
- **Risks:**  
  - Allowlist/blocklist drift can silently omit needed types/functions.  
  - Sanitizer caveat explicitly disables Rust tests under sanitized builds.  
  - Build behavior sensitive to rust/meson versions and linker flags.
- **Study notes:** Uses structured sources with `lib.rs` first; generated bindings are intentionally part of compile unit ordering.

### `nir.rs`
- **Purpose:** Rust ergonomic layer over generated NIR C bindings (typed accessors, iterators, instruction/node downcasts, constant decoding).
- **Important symbols/configuration:** `ExecListIter`, `ALUType`, `AsDef`, numerous `impl` blocks for `nir_*` types (`as_*`, `info`, `srcs_as_slice`, intrinsic const-index accessors, CFG node navigation).
- **Dependencies:** `crate::bindings::*`, C NIR globals/functions (`nir_op_infos`, `nir_instr_def`, etc.), `offset_of!`, CStr/FFI.
- **Integration role:** Main high-level API for Rust passes to inspect/manipulate NIR IR safely-ish without manual pointer arithmetic at call sites.
- **Risks:**  
  - Extensive `unsafe` casts and pointer traversals; correctness depends on C layout/type tags and lifetime assumptions.  
  - Panics/asserts on invalid bit sizes/index maps/type tags.
- **Study notes:** Strong pattern of checked enum/tag dispatch before cast; API aims to centralize unsafety into reusable wrappers.

### `nir_instr_printer.rs`
- **Purpose:** Convert a `nir_instr` to text using C printer into a memstream.
- **Important symbols/configuration:** `NirInstrPrinter { stream: MemStream }`, `instr_to_string`.
- **Dependencies:** `bindings::nir_print_instr`, `MemStream`.
- **Integration role:** Debugging/logging utility for Rust-side passes.
- **Risks:** Dependent on C printer side effects and stream reset semantics; FFI call is unsafe.
- **Study notes:** Minimal wrapper; correctness mostly delegated to `MemStream` lifecycle.

### `rust_helpers.c`
- **Purpose:** Small C shims for libc functions used by Rust FFI without broad libc bindgen exposure.
- **Important symbols/configuration:** `compiler_rs_free`, `compiler_rs_ftell`, `compiler_rs_fseek`, `compiler_rs_fwrite`.
- **Dependencies:** libc stdio/stdlib.
- **Integration role:** Narrow stable C ABI consumed by Rust (`memstream.rs` tests and stream operations).
- **Risks:** Thin wrappers but still C ABI boundary; type/size mismatches would be catastrophic.
- **Study notes:** Keeps bindgen surface minimal and controlled.

### `rust_helpers.h`
- **Purpose:** Header declarations for helper C ABI functions.
- **Important symbols/configuration:** Prototypes matching `rust_helpers.c`.
- **Dependencies:** `<stdio.h>`.
- **Integration role:** Included by `bindings.h` so bindgen generates Rust declarations.
- **Risks:** Must stay synchronized with C definitions.
- **Study notes:** Straightforward ABI contract file.

### `smallvec.rs`
- **Purpose:** Tiny enum-backed small-vector optimization for 0/1/many cases.
- **Important symbols/configuration:** `SmallVec::{None, One, Many}`, `push`, `last_mut`.
- **Dependencies:** std only.
- **Integration role:** Reduces heap allocations in compiler passes when collections are often size ≤1.
- **Risks:** Limited API surface; callers needing richer Vec semantics must convert/extend carefully.
- **Study notes:** Transition from `One` to `Many` uses `mem::replace` pattern; simple and explicit.

### `vec_pair.rs`
- **Purpose:** Keep two vectors lockstep-aligned as paired columns with shared operations.
- **Important symbols/configuration:** `VecPair<A,B>`, paired slice accessors, `push`, `append`, zipped `iter/iter_mut`, clone-based `retain`.
- **Dependencies:** std `Zip` and slices.
- **Integration role:** Useful for parallel metadata/data arrays where positional coupling matters.
- **Risks:** Invariant (`a.len()==b.len()`) enforced only by debug asserts; release builds won’t catch external invariant breaks.
- **Study notes:** `retain` is manual and clone-based (not in-place move-optimized), acceptable for “small/trivial drop” assumption noted in comments.

