## `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `00009/00031`)

### Purpose
This chunk is part of a large bidi conformance dataset used by Qt complex-text tests. It enumerates many Unicode Bidirectional Algorithm scenarios, especially around explicit formatting controls (`LRE/LRO/RLE/RLO/PDF/BN`) plus isolate controls (`LRI/RLI/FSI/PDI`).

### Important Symbols / Configuration
- Test row pattern: `CLASS CLASS ... ; N`
  - Example shape: `LRO NSM PDF L; 3`
- Block metadata:
  - `#Count:` number of cases in the current block.
  - `@Levels:` expected resolved embedding levels per position (`x` appears as “don’t care / removed” placeholder).
  - `@Reorder:` expected visual index order.
- Bidi class tokens present heavily include:
  - Strong/weak/neutral: `L R AL EN AN ES ET CS NSM ON WS S B`
  - Formatting/isolates: `LRE LRO RLE RLO PDF BN LRI RLI FSI PDI`

### Dependencies
- Consumed by Qt’s bidi test harness (parser for this exact text format).
- Semantics depend on Unicode bidi class handling in the text engine.
- Inference: `; N` is a per-test condition bitmask (as in standard BidiTest-style files), while `@Levels/@Reorder` provide expected outcomes for the block.

### Integration Role
- Acts as a golden oracle for regression testing explicit embedding/override and isolate interactions.
- This region stresses higher embedding depths and many control-character combinations (`@Levels` patterns like `x 2 x 7`, `x 3 x 4`, etc.), which are common failure points in bidi implementations.

### Risks
- Parser fragility: huge repetitive matrix with many directives/sections can expose parsing edge bugs.
- Maintenance drift: if Unicode bidi behavior/classes evolve, expected outcomes may become stale.
- Performance risk: very large combinatorial blocks can increase test runtime and memory pressure.
- High bug-surface area around `BN/PDF` and isolate boundaries, where visual reorder expectations are subtle.

### Study Notes
- Read per block, not per line: `#Count`, then `@Levels`, then `@Reorder`, then cases.
- Prioritize understanding transitions where expected ordering/levels jump (`...; 4` vs `...; 5` vs `...; 7`).
- Focus on mixed control sequences (e.g., `RLE ... PDF/BN ...`, `... RLI/FSI/PDI ...`) since this chunk is dense with those interactions.
