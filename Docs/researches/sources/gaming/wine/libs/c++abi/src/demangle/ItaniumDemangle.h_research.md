# Research: sources/gaming/wine/libs/c++abi/src/demangle/ItaniumDemangle.h

Source group: `group-020015-17bddba1d0b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/c++abi/src/demangle/Compiler.h`
- **Purpose:** Portability/shim header for demangler code copied from LLVM; normalizes compiler feature checks and debug-only dump annotations.
- **Important symbols/config:** `snprintf` remap to `_snprintf_s` for MSVC `< 1900`; fallback `#define __has_attribute(x) 0`; `DUMP_METHOD` becomes `__attribute__((noinline, used))` in non-`NDEBUG` builds when supported.
- **Dependencies:** No project-local dependencies; consumed by demangler headers needing `DUMP_METHOD` and attribute probing.
- **Integration role:** Keeps shared LLVM-derived demangler sources buildable across Wine-supported toolchains (notably older MSVC behavior).
- **Risks:** Macro-level substitutions (`snprintf`) can have side effects if included broadly; attribute behavior differs by compiler, so debug dump visibility is not uniform.
- **Study notes:** Tiny but foundational portability layer; worth checking first when cross-compiler demangle build issues appear.

### FILE: `sources/gaming/wine/libs/c++abi/src/demangle/ItaniumDemangle.h`
- **Purpose:** Core Itanium ABI demangler implementation (AST node model + recursive-descent parser + printer) in a header-only style.
- **Important symbols/config:** `FOR_EACH_NODE_KIND` drives node enum/visitor/type mapping; `Node` caches (`RHSComponentCache`, `ArrayCache`, `FunctionCache`) optimize formatting decisions; `AbstractManglingParser<Derived, Alloc>` holds parser state (`Names`, `Subs`, `TemplateParams`, `ForwardTemplateRefs`) and parse routines for names/types/exprs/encodings; `PODSmallVector` is local POD-only storage; `FloatData<>` controls float literal mangled widths by architecture; top-level `parse()` supports `_Z...`, block-invoke extensions, and standalone type parsing.
- **Dependencies:** Includes local `Compiler.h`, `StringView.h`, `Utility.h`; uses standard headers for memory, ctype, algorithms, assertions, numeric ops.
- **Integration role:** Main engine used by c++abi demangling entrypoints to turn mangled symbols into printable C++ signatures/special names.
- **Risks:** Very large, stateful parser with many ABI/extensions branches; correctness is sensitive to substitution/template-pack state and recursion depth; dynamic allocations (`malloc/realloc`) terminate on OOM; comments explicitly note incomplete feature support (e.g., C++ modules TS) and some TODOs/FIXMEs.
- **Study notes:** Read in layers: (1) `Node`/printing contract, (2) parser state containers, (3) key nonterminals (`parseType`, `parseExpr`, `parseName`, `parseEncoding`), (4) substitution/template-param handling, (5) special-name/function-encoding assembly.

### FILE: `sources/gaming/wine/libs/c++abi/src/demangle/StringView.h`
- **Purpose:** Minimal internal `StringView` utility for pointer-range string slices used by parser/printer without STL string ownership.
- **Important symbols/config:** `StringView` stores `[First, Last)` pointers; constructors from literals/C strings/ranges; helpers like `startsWith`, `substr`, `dropFront`, `consumeFront`, `popFront`; equality operator compares size/content.
- **Dependencies:** `<algorithm>`, `<cassert>`, `<cstring>` only.
- **Integration role:** Lightweight token/view primitive used throughout demangle parsing and output composition.
- **Risks:** Boundary behavior is non-std-string_view-like (`substr`/`dropFront` clamp with `size()-1`), which can be surprising and fragile around empty/near-empty views; pointer arithmetic correctness is critical.
- **Study notes:** Treat this as a custom API, not `std::string_view`; verify call sites assume its specific clamping semantics.

### FILE: `sources/gaming/wine/libs/c++abi/src/demangle/Utility.h`
- **Purpose:** Shared demangler utilities: dynamic `OutputStream`, RAII state swap helper, and output-stream initialization helper.
- **Important symbols/config:** `OutputStream` manages growable char buffer, append/stream operators, numeric formatting, and pack-expansion indices (`CurrentPackIndex`, `CurrentPackMax`); `SwapAndRestore<T>` safely mutates/restores parser/printing state; `initializeOutputStream` allocates/initializes backing buffer.
- **Dependencies:** Local `StringView.h`; standard C/C++ headers for memory and limits.
- **Integration role:** Central runtime plumbing for AST printing and parser state transitions (especially pack expansion and temporary parse mode toggles).
- **Risks:** Manual memory management with `realloc`/raw pointers requires strict invariant maintenance; buffer/end helpers assume non-empty positions in some paths; OOM handling is hard-fail (`terminate`).
- **Study notes:** Understand `OutputStream` cursor semantics and `SwapAndRestore` usage before touching parser/printing logic; many subtle behaviors in `ItaniumDemangle.h` rely on these two types.

