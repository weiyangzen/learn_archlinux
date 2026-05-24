# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/ISA.xml

Source group: `group-021721-b9b93e044867`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/ISA.xml`

- **Purpose**
  - Declarative ISA database for Panfrost’s Bifrost/Valhall backend: it defines instruction forms, opcode matching (`mask`/`exact`), operands, modifiers, immediates, and legalization/lowering metadata.
  - Covers both executable encodings and compiler-only pseudo ops (`pseudo="true"`), including lowering hints for scheduler/codegen.

- **Important symbols/configuration**
  - Core schema elements: `<ins>`, `<src>`, `<mod>`, `<immediate>`, `<encoding>`, `<derived>`, `<swap>`, `<rewrite>`, `<reserved>`.
  - Key instruction metadata fields: `unit` (`fma` vs `add`), `message` (load/store/tex/atomic/etc), `staging` (register read/write footprint), `last`, `dests`, `table`, `unused`.
  - Encoding control is heavily rule-based:
    - `mask`/`exact` pick opcode space.
    - `derived` maps semantic enums to packed bits.
    - `swap`+`rewrite` canonicalizes commutative/comparison variants (e.g., `lt/le` rewritten to `gt/ge` with operand swap).
  - Major families present: ALU (`FADD/FMA/ICMP/IADD/ISUB/...`), control flow (`BRANCH*`, `JUMP*`), memory (`LOAD/STORE/LD_*`), texture (`TEX*`), atomics (`ATOM*`, `AXCHG`, `ACMPXCHG`), conversions, swizzles, and helper pseudo ops.

- **Dependencies**
  - Depends on compiler components that interpret this XML schema (instruction builder, encoder/decoder, scheduler, lowering passes).
  - Pseudo op comments explicitly indicate downstream lowering contracts (e.g., pseudo `ATOM_RETURN` lowered to concrete atomics).

- **Integration role**
  - Acts as the single instruction truth table linking IR semantics to hardware bit patterns.
  - Bridges architecture differences (Bifrost vs Valhall behaviors) using conditional encodings, pseudo fields, and reserved/alias handling.
  - Provides enough metadata for both code emission and validation/normalization of legal operand/modifier combinations.

- **Risks**
  - High fragility: small `mask`/`exact` or `derived` mistakes silently misencode instructions.
  - Drift risk between pseudo-op lowering assumptions and concrete instruction sets.
  - Ambiguity risk where many variants share opcode space and rely on complex predicate logic.
  - Reserved/unused paths are present; accidental activation could target undefined hardware behavior.

- **Study notes**
  - Read by pattern: instruction family -> `encoding` branches -> `derived` bit packing -> `swap/rewrite` canonicalization.
  - Track `unit` + `message` + `staging` together; they describe pipeline placement and side effects, not just opcode bits.
  - Pay extra attention to comments marking hardware quirks and “not actually encoded” pseudo fields; those are key for backend correctness.

