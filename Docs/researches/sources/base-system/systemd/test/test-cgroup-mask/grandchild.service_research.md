# Research: sources/base-system/systemd/test/test-cgroup-mask/grandchild.service

Source group: `group-009038-94e4e8cd6747`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `daughter.service`
- **Purpose:** Minimal oneshot service used to place a unit into `parent.slice` during cgroup/controller mask tests.
- **Important symbols/config:** `Slice=parent.slice`, `Type=oneshot`, `ExecStart=true` (no-op success command).
- **Dependencies:** Requires `parent.slice` unit semantics; relies on systemd service/slice placement behavior.
- **Integration role:** Acts as a child workload under a shared parent slice, likely compared with sibling services for inheritance/controller behavior.
- **Risks:** `ExecStart=true` does not exercise runtime resource usage, so tests validate placement/accounting setup more than real enforcement.
- **Study notes:** In these tests, service units are mostly probes for cgroup tree structure, not workload stress.

### `grandchild.service`
- **Purpose:** Oneshot service attached to a deeper slice level (`parent-deep.slice`) for hierarchy-depth testing.
- **Important symbols/config:** `Slice=parent-deep.slice`, `Type=oneshot`, `ExecStart=true`.
- **Dependencies:** Depends on `parent-deep.slice` and its configured properties (notably memory accounting in that slice file).
- **Integration role:** Represents a “grandchild/deeper” node to verify propagation and masking behavior across multiple slice levels.
- **Risks:** No real process pressure; may miss bugs only visible under sustained CPU/IO/memory activity.
- **Study notes:** Useful when validating whether parent/ancestor controller state is inherited or blocked at deeper levels.

### `nomem.slice`
- **Purpose:** Defines a parent slice explicitly disabling the memory controller.
- **Important symbols/config:** `DisableControllers=memory`.
- **Dependencies:** Requires unified cgroup v2 controller semantics in systemd tests; interacts with child units requesting memory features.
- **Integration role:** Core negative test fixture: children under this slice should not effectively use memory controller settings/accounting.
- **Risks:** Behavior can differ across kernel/systemd versions if controller availability or delegation rules vary.
- **Study notes:** Key file for understanding controller masking logic; examine children (e.g., `nomemleaf.service`) for conflict scenarios.

### `nomemleaf.service`
- **Purpose:** Leaf service under `nomem.slice` that requests both IO and memory-related settings to test controller masking effects.
- **Important symbols/config:** `Slice=nomem.slice`, `IOWeight=200`, `MemoryAccounting=true`, `Type=oneshot`, `ExecStart=true`.
- **Dependencies:** Inherits disabled memory controller from `nomem.slice`; IO controller config depends on availability.
- **Integration role:** Contradiction fixture: asks for memory accounting where parent disables memory, validating systemd’s handling/reporting.
- **Risks:** If test assertions are weak, memory-related directives may appear accepted but be ineffective; easy false confidence.
- **Study notes:** Compare expected unit properties vs actual cgroup files to confirm what is applied versus ignored/masked.

### `parent-deep.slice`
- **Purpose:** Intermediate/deeper slice enabling memory accounting.
- **Important symbols/config:** `MemoryAccounting=yes`.
- **Dependencies:** Interacts with services assigned to this slice (e.g., `grandchild.service`) and ancestor slice/controller state.
- **Integration role:** Positive memory-accounting fixture at a deeper hierarchy level, likely contrasted with `nomem.slice`.
- **Risks:** If ancestor disables memory controller, local `MemoryAccounting=yes` may not have effect; tests must check actual controller activation.
- **Study notes:** Important for inheritance precedence analysis: local accounting intent vs parent controller mask.

### `parent.slice`
- **Purpose:** Parent slice with IO weighting for child services.
- **Important symbols/config:** `IOWeight=200`.
- **Dependencies:** Used by `daughter.service` and `son.service`; IO controller must be available/enabled for effect.
- **Integration role:** Shared parent context to test sibling behavior and inherited/default resource settings.
- **Risks:** IO weight on slice may be untested in practice due to no-op child commands.
- **Study notes:** Good anchor for studying how slice-level resource controls differ from per-service directives.

### `son.service`
- **Purpose:** Child service in `parent.slice` with explicit CPU weighting.
- **Important symbols/config:** `Slice=parent.slice`, `CPUWeight=100`, `Type=oneshot`, `ExecStart=true`.
- **Dependencies:** Depends on `parent.slice`; CPU controller availability required for weight relevance.
- **Integration role:** Sibling contrast unit to validate per-service resource directives within a common parent slice.
- **Risks:** With immediate-exit command, CPU weight impact is mostly declarative, not behaviorally exercised.
- **Study notes:** Pair with `daughter.service` to compare units with and without per-service controller settings under identical slice placement.

