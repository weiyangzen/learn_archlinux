# Research: sources/desktop/gtk/gtk/gtkconstraintexpressionprivate.h

Source group: `group-010514-bcc3c750ad45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkconstraintexpressionprivate.h`
- **Purpose:** Private API for the solver’s algebra layer: constraint variables, linear expressions, sets/iterators, and an expression builder used to construct normalized equations.
- **Important symbols/config:** `GtkConstraintVariable*` lifecycle/classification APIs (`is_external`, `is_pivotable`, `is_restricted`, `is_dummy`); `GtkConstraintExpression*` mutation/substitution APIs; `GtkConstraintExpressionBuilder`; opaque iter structs with dummy fields to preserve ABI for private internals.
- **Dependencies:** `gtkconstrainttypesprivate.h`; tightly coupled with `GtkConstraintSolver` callbacks passed into expression mutation functions.
- **Integration role:** Core abstraction boundary between high-level layout/constraints and Cassowary tableau operations in `gtkconstraintsolver.c`.
- **Risks:** Misuse of ref/unref or subject/substitution APIs can corrupt tableau state; builder usage appears stateful and order-sensitive.
- **Study notes:** Read alongside `gtkconstraintsolver.c` to understand why expression ops accept `subject`/`solver` hooks.

## `sources/desktop/gtk/gtk/gtkconstraintguide.c`
- **Purpose:** Implements `GtkConstraintGuide`, an invisible constraint target representing flexible spacing or alignment anchors in `GtkConstraintLayout`.
- **Important symbols/config:** Internal `GuideValue` slots (`min/nat/max` width/height); `bound_attributes` map for solver vars; per-dimension `GtkConstraintRef* constraints`; default strength `GTK_CONSTRAINT_STRENGTH_MEDIUM`; max defaults `G_MAXINT`.
- **Dependencies:** `gtkconstraintlayoutprivate.h`, `gtkconstraintexpressionprivate.h`, `gtkconstraintsolverprivate.h`, GObject property system.
- **Integration role:** On property/layout changes, adds/removes solver constraints:
  - min => required `>=`
  - nat => stay constraint at configurable strength (skipped when min==max)
  - max => required `<=` (skipped when max is unbounded)
- **Risks:** `layout` pointer is non-owning; stale layout/solver transitions rely on correct `detach` calls. Constraint churn on repeated property updates may impact performance.
- **Study notes:** Key logic is `gtk_constraint_guide_update_constraint`; understand how NAT constraints are conditionally materialized.

## `sources/desktop/gtk/gtk/gtkconstraintguide.h`
- **Purpose:** Public API for creating/configuring guides.
- **Important symbols/config:** Type declaration and size/strength/name getters/setters; all exported as `GDK_AVAILABLE_IN_ALL`.
- **Dependencies:** GTK public type/enum headers.
- **Integration role:** App-facing surface used directly or via builder XML `<guide>`.
- **Risks:** API accepts `-1` sentinel in set_*_size helpers (implemented in `.c`); callers must respect object ownership when adding to layout.
- **Study notes:** Minimal surface; semantics are in `.c` and layout integration.

## `sources/desktop/gtk/gtk/gtkconstraintguideprivate.h`
- **Purpose:** Private bridge between layout manager and guide internals.
- **Important symbols/config:** `update`, `detach`, attribute lookup, layout getter/setter.
- **Dependencies:** Public guide/layout headers plus private constraint types.
- **Integration role:** Used by `gtkconstraintlayout.c` to attach/detach guide constraints and fetch guide variables.
- **Risks:** Exposes mutable internal linkage (`set_layout`), so call ordering matters during add/remove/root/unroot.
- **Study notes:** Treat as lifecycle contract for guide ownership inside layout.

## `sources/desktop/gtk/gtk/gtkconstraintlayout.c`
- **Purpose:** Main constraint-based layout manager implementation, including measure/allocate, constraint/guide bookkeeping, GtkBuildable XML parsing, and VFL ingestion.
- **Important symbols/config:**  
  - `GtkConstraintLayout` state: solver pointer, bound attribute vars, constraint/guide hash sets, optional observer `GListStore`s.  
  - `gtk_constraint_layout_get_attribute()` synthesizes derived attrs (`right`, `bottom`, `centerX/Y`) and non-negative size constraints.  
  - `layout_add_constraint()` resolves target/source (super, child, guide) and builds expression `source*multiplier + constant`.  
  - Measure path uses temporary edit variables to compute min for given opposite size; allocate path pins super geometry with required stay constraints.
- **Dependencies:** Private constraint/solver/expression/guide/VFL parser modules; GtkBuildable internals.
- **Integration role:** Central orchestrator between widget tree, declarative constraints, and global root solver.
- **Risks:**  
  - Unknown target/source emits critical and drops constraint.  
  - Duplicated attribute-resolution logic exists (`get_layout_attribute` vs generic helper), increasing drift risk.  
  - Observe APIs explicitly note potential slowdown from extra bookkeeping.
- **Study notes:** High-value functions: `layout_add_constraint`, `gtk_constraint_layout_measure`, `gtk_constraint_layout_allocate`, builder `custom_finished`, and VFL adders.

## `sources/desktop/gtk/gtk/gtkconstraintlayout.h`
- **Purpose:** Public API for constraint layout manager and child type.
- **Important symbols/config:** Constructors; add/remove constraint/guide; bulk removal; VFL adders (`...description` and `...descriptionv`); observer APIs; parser error quark macro.
- **Dependencies:** Public GTK layout/constraint/guide headers.
- **Integration role:** App-level entry point for programmatic and VFL-based constraint setup.
- **Risks:** Variadic VFL API is easy to misuse (name/target pairs + NULL terminator).
- **Study notes:** Prefer `...descriptionv` for safer call patterns in internal code.

## `sources/desktop/gtk/gtk/gtkconstraintlayoutprivate.h`
- **Purpose:** Private layout hooks required by guide/constraint internals.
- **Important symbols/config:** `gtk_constraint_layout_get_solver`, `gtk_constraint_layout_get_attribute`.
- **Dependencies:** Public layout + private solver types.
- **Integration role:** Enables other private modules to share solver/variable-resolution logic.
- **Risks:** Exposes solver coupling; incorrect use before rooting can return `NULL`.
- **Study notes:** Understand rooting lifecycle before calling these helpers.

## `sources/desktop/gtk/gtk/gtkconstraintprivate.h`
- **Purpose:** Private struct definition for public `GtkConstraint` object.
- **Important symbols/config:** Stores source/target attrs/targets, relation, multiplier/constant, strength, solver ref handle (`GtkConstraintRef*`), active flag.
- **Dependencies:** Public `gtkconstraint.h` + private types.
- **Integration role:** Glue between public immutable-ish constraint objects and attached solver constraint references.
- **Risks:** State coherence depends on correct attach/detach; stale `constraint_ref` or `solver` would desync removal.
- **Study notes:** Pair with `layout_add_constraint` and `gtk_constraint_detach` call sites to trace lifecycle.

## `sources/desktop/gtk/gtk/gtkconstraintsolver.c`
- **Purpose:** Cassowary-style incremental simplex solver implementation backing GTK constraints.
- **Important symbols/config:**  
  - Core tables: `rows`, `columns`, marker/error maps, edit/stay maps, infeasible rows, objective variable `Z`.  
  - Constraint normalization in `gtk_constraint_solver_new_expression` (slack/dummy/error vars by relation+strength).  
  - Algorithms: `optimize`, `dual_optimize`, `pivot`, substitution, artificial variable fallback.  
  - Modes: freeze/thaw (`auto_solve`), edit phase (`add_edit_variable`, `begin_edit`, `suggest_value`, `end_edit`).
- **Dependencies:** Expression/variable private APIs, GLib containers, math/float utilities.
- **Integration role:** Numerical engine used by layout and guides; immediately updates external variable values used for measurement/allocation.
- **Risks:**  
  - Numerical tolerance (`1e-8`, `G_APPROX_VALUE`) can affect stability near degeneracy.  
  - Heavy reliance on consistent map invariants; misuse of add/remove paths can leave inconsistent tableau.  
  - Critical logs indicate several failure modes (unbounded objective, invalid edit/stay usage).
- **Study notes:** Best reading order: add-constraint path (`_add_constraint` → `_new_expression` → direct/artificial add), then remove path, then edit/freeze flows.

## `sources/desktop/gtk/gtk/gtkconstraintsolverprivate.h`
- **Purpose:** Private solver API surface.
- **Important symbols/config:** Lifecycle (`new`, `clear`), solve control (`freeze/thaw/resolve`), variable creation, add/remove constraint/stay/edit, edit-phase APIs, debug string/statistics exporters.
- **Dependencies:** `gtkconstrainttypesprivate.h`.
- **Integration role:** Contract consumed by layout, guide, and expression internals.
- **Risks:** Many APIs require preconditions (edit phase, variable registration); violations log critical errors.
- **Study notes:** Use as index into solver implementation; function names map closely to internal operations.

## `sources/desktop/gtk/gtk/gtkconstrainttypesprivate.h`
- **Purpose:** Shared private forward declarations/types for solver stack.
- **Important symbols/config:** Opaque declarations for `GtkConstraintVariable`, `GtkConstraintExpression`, `GtkConstraintExpressionBuilder`, `GtkConstraintRef`, `GtkConstraintSolver`.
- **Dependencies:** public gtk types/enums.
- **Integration role:** Reduces header coupling among private modules.
- **Risks:** Opaque typing hides ownership semantics; must infer from each module API.
- **Study notes:** Lightweight but foundational include for all constraint internals.

## `sources/desktop/gtk/gtk/gtkconstraintvflparser.c`
- **Purpose:** Parses VFL (Visual Format Language) text into normalized `GtkConstraintVfl` records.
- **Important symbols/config:**  
  - Parser state includes orientation, default spacing, metrics/views lookup tables, error offset/range.  
  - Grammar handlers: relation, predicate (object/attr/operators/priority), view clauses, spacing forms (`-`, `-N-`, `-(predicate)-`), superview `|`.  
  - Priority tokens map to GTK strengths (`weak/medium/strong/required`) or numeric.
- **Dependencies:** private parser header + GTK enums + GLib utilities.
- **Integration role:** Feeds `gtk_constraint_layout_add_constraints_from_descriptionv`, which turns parsed records into real `GtkConstraint` objects.
- **Risks:**  
  - Strict grammar; many user-facing parse failures.  
  - Only known views/metrics accepted; missing map entries are hard errors.  
  - Attribute parsing is case-sensitive to expected tokens (with explicit handling list).
- **Study notes:** Error UX is good: offset/range support squiggly diagnostics in layout layer.

## `sources/desktop/gtk/gtk/gtkconstraintvflparserprivate.h`
- **Purpose:** Private API for VFL parser and parsed constraint struct.
- **Important symbols/config:** `GtkConstraintVfl` fields (`view1/attr1/relation/view2/attr2/constant/multiplier/strength`) and parser lifecycle/config/parse/query functions.
- **Dependencies:** private constraint types.
- **Integration role:** Used by layout VFL entry points as an intermediate representation.
- **Risks:** Returned `GtkConstraintVfl*` is raw array memory from parser helper; ownership/cleanup must follow caller contract.
- **Study notes:** Good boundary for unit tests around grammar-to-IR conversion.

## `sources/desktop/gtk/gtk/gtkcountingbloomfilterprivate.h`
- **Purpose:** Header-only counting bloom filter utility for fast probabilistic membership checks (notably CSS-style lookups).
- **Important symbols/config:**  
  - Fixed config: `GTK_COUNTING_BLOOM_FILTER_BITS=12`, size `4096` buckets.  
  - Storage: `guint8 buckets[]`; stack init macro `GTK_COUNTING_BLOOM_FILTER_INIT`.  
  - Inline ops: add/remove/may_contain on 16-bit hash modulo bucket count.
- **Dependencies:** GLib only.
- **Integration role:** Lightweight performance helper likely embedded in hot paths without allocation.
- **Risks:**  
  - Single-hash/single-bucket design has higher false-positive pressure than multi-hash bloom filters.  
  - Counter saturation at 255 is sticky (add/remove both short-circuit), so long-lived heavy collisions can produce persistent positives.
- **Study notes:** Good candidate for collision/saturation behavior tests if used in high-churn sets.

