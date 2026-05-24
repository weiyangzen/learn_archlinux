# Research: sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/upred_war.csv

Source group: `group-021655-688aa7480cbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/pred_raw.csv`
- **Purpose:** RAW latency table for **predicate register** dependencies on SM100 instruction classes.
- **Important symbols/config:** Rows = producer class, columns = consumer class; `none` means no modeled hazard; `1 & sb` means latency plus scoreboard gating; values like `13/14` indicate long pipeline visibility.
- **Dependencies:** Uses the shared class taxonomy (`disp_alu`, `coupled`, `fma`, `fp16`, `hfma2_mma`, `decoupled`, `guard`, etc.) expected by Nouveau latency/hazard codegen.
- **Integration role:** Drives predicate read-after-write scheduling distance in backend hazard resolution.
- **Risks / study notes:** `r2ur` row is entirely `none` (special path); `coupled/dualalu/r2p/fma` show short 4–6-cycle windows vs many 13-cycle entries, so class mis-tagging can heavily over/under-stall.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/pred_war.csv`
- **Purpose:** WAR table for predicate resources.
- **Important symbols/config:** Nearly uniform `1` cycle WAR for most writers; `none` in `r2ur` column and fully `none` `guard` row.
- **Dependencies:** Same predicate class namespace as other `pred_*` CSVs.
- **Integration role:** Prevents write-after-read clobber of predicates when reordering instructions.
- **Risks / study notes:** Highly regular matrix suggests policy-like constraints; if hardware behavior differs for edge classes, this table may hide corner hazards.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/pred_waw.csv`
- **Purpose:** WAW table for predicate writes.
- **Important symbols/config:** Mix of scalar (`1`, `2`) and split latencies (`1+7`, `2+10`), plus `1 & sb`; `guard` row is all `none`.
- **Dependencies:** Same class IDs as `pred_raw/war`.
- **Integration role:** Controls spacing between consecutive predicate writers to same destination.
- **Risks / study notes:** Composite forms (`a+b`) likely encode issue + completion phases; parser/consumer must preserve semantics, not collapse to plain integer.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/reg_raw.csv`
- **Purpose:** RAW latency matrix for **general register** dependencies.
- **Important symbols/config:** Rich class set (`alu`, `fma`, `imad_wide_*`, `fp16*`, `imma/hmma/dmma`, `branch`, `decoupled*`); frequent long tensor latencies (`19/20`), scoreboard-tagged control paths (`1 & sb`).
- **Dependencies:** Central class taxonomy used by instruction classification in SM100 scheduler/hazard model.
- **Integration role:** Primary input for register dependency distance and stall insertion.
- **Risks / study notes:** Several rows are all `none` (`disp_64`, `imad_wide_write_*`) indicating pseudo/write-only phases; correctness depends on accurate mapping of real op variants to these buckets.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/reg_war.csv`
- **Purpose:** WAR table for general registers.
- **Important symbols/config:** Mostly `1` for scalar/FP paths, `2` for tensor/branch/decoupled writers, many `none` for `imad_wide_read_*` rows and `imad_wide_write_*` columns.
- **Dependencies:** Same class vocabulary as `reg_raw/waw`.
- **Integration role:** Governs anti-dependency protection during instruction motion.
- **Risks / study notes:** Split between `1` and `2` implies pipeline-family-specific read windows; refactors that merge classes may regress hazard precision.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/reg_waw.csv`
- **Purpose:** WAW table for general registers.
- **Important symbols/config:** Heavy use of composite terms (`1+1`, `3+3`, `14+3`, `10+9`) plus scoreboard terms; `imad_wide_read_*` rows are all `none`.
- **Dependencies:** Consumed alongside `reg_raw/war` as the third hazard dimension.
- **Integration role:** Enforces spacing for back-to-back writes to same GPR destination across diverse pipelines.
- **Risks / study notes:** Large tensor/control write penalties (`13+6`, `14+3`) are easy performance footguns if classed incorrectly; composite encoding must remain parse-compatible.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/upred_raw.csv`
- **Purpose:** RAW latencies for **uniform predicate** path (`upred`).
- **Important symbols/config:** Small class set (`coupled`, `udp`, `voteu`, `u_guard`, `bra_jmp`, `uldc_mma`, `usetmaxreg`); `1 & sb` appears on `usetmaxreg` column.
- **Dependencies:** Separate from normal predicate table, indicating distinct uniform/control pipeline behavior.
- **Integration role:** Handles uniform predicate dependency timing in control/uniform instruction scheduling.
- **Risks / study notes:** Many `none` entries and sparse non-zeros mean model is selective; missed edge case in these few active arcs can be high impact.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/upred_war.csv`
- **Purpose:** WAR table for uniform predicates.
- **Important symbols/config:** Active WAR mainly from `udp`, `voteu`, `usetmaxreg` rows into predicate-like columns; broad `none` elsewhere.
- **Dependencies:** Same `upred` class set as companion files.
- **Integration role:** Anti-dependency control for uniform predicate consumers/writers.
- **Risks / study notes:** `voteu` uses `2` to `coupled/udp` while many others are `1` or `none`; this asymmetry is likely intentional and worth preserving in optimizations.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/upred_waw.csv`
- **Purpose:** WAW table for uniform predicates.
- **Important symbols/config:** Key values: `udp->udp=1`, `voteu->udp=7`, `usetmaxreg->udp=8+2`, `usetmaxreg->voteu=8`, with `1 & sb` on `usetmaxreg` self-like path.
- **Dependencies:** Same uniform predicate class schema.
- **Integration role:** Prevents uniform predicate write collisions on shared state.
- **Risks / study notes:** Long `udp`-related chains suggest serialized control path; tuning around these ops should account for nontrivial WAW costs.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/ureg_raw.csv`
- **Purpose:** RAW matrix for **uniform registers** (`ureg`) and UR-related ops.
- **Important symbols/config:** Classes include `to_ur`, `uldc`, `umov`, `r2ur`, `voteu`, texture/TMA/bindless variants; frequent `to_ur` column `1 & sb`; `r2ur` and `voteu` rows all `none`.
- **Dependencies:** Distinct UR class model parallel to GPR model.
- **Integration role:** Schedules UR producer-consumer gaps, especially for uniform/control dataflow.
- **Risks / study notes:** Bindless rows have larger latencies (e.g., to `udp/uldc/umov/elect/r2ur/voteu`), indicating extra path depth; treating bindless as regular coupled may under-stall.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/ureg_war.csv`
- **Purpose:** WAR table for uniform registers.
- **Important symbols/config:** Many classes fully `none`; active WAR originates from `to_ur/udp/uldc/umov/elect/r2ur/voteu` rows with `1`, `3`, and `1 & sb` in UR-sensitive columns.
- **Dependencies:** Same UR class taxonomy as `ureg_raw/waw`.
- **Integration role:** Captures anti-dependencies on UR reads before overwrite.
- **Risks / study notes:** Selective non-`none` pattern implies only certain ops participate in UR WAR; classification drift can accidentally introduce false freedom.

### `sources/graphics/mesa/src/nouveau/compiler/latencies/sm100/ureg_waw.csv`
- **Purpose:** WAW table for uniform register writes.
- **Important symbols/config:** Most rows `none`; active writers (`to_ur`, `udp`, `uldc`, `umov`, `elect`, `r2ur`, `voteu`) include composite delays like `4+7`, `10+1`, `4+10`, plus `1 & sb` on `to_ur` column.
- **Dependencies:** Third UR hazard dimension, paired with `ureg_raw/war`.
- **Integration role:** Enforces spacing for successive UR writes and UR-adjacent control ops.
- **Risks / study notes:** Composite and scoreboard-annotated values suggest multi-stage commit/arbiter effects; simplifying them to scalar latencies would likely break correctness/perf balance.

