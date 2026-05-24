# Research: sources/base-system/glibc/sysdeps/riscv/rv64/Implies-after

Source group: `group-002994-8084a2cc6b5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/riscv/rv64/Implies-after`

**Purpose**
- Declares a sysdeps ordering rule for glibc’s RISC-V 64-bit path.
- The single entry `wordsize-64` indicates this sysdeps fragment should be applied as an implied dependency **after** this directory in sysdeps resolution.

**Important symbols / configuration**
- `wordsize-64`: a glibc sysdeps selector for 64-bit word-size behavior (type sizes/ABI-sensitive logic in related sysdeps layers).

**Dependencies**
- Depends on glibc’s sysdeps build/selection machinery understanding `Implies-after` files.
- Indirectly ties `sysdeps/riscv/rv64` to shared 64-bit support directories.

**Integration role**
- Helps compose final libc behavior for `rv64` targets by ensuring generic 64-bit overrides are included in the correct precedence phase.
- Acts as a tiny but critical ordering glue file in architecture configuration.

**Risks**
- If missing or misordered, rv64 builds may pick incorrect fallback implementations or type-size assumptions.
- Subtle ABI/runtime issues can result from wrong sysdeps precedence, even though this file is minimal.

**Study notes**
- Pair this with nearby `Implies` / `Implies-after` files in adjacent sysdeps dirs to understand full resolution order.
- Verify how `wordsize-64` influences selected headers/objects during a configured rv64 glibc build.

