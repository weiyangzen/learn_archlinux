# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/selection/operator.go

Source group: `group-029341-9d5a4784e56a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/selection/operator.go`

### Purpose
Defines the canonical selector operator type and string constants used by Kubernetes-style label/field selection logic. This is a shared vocabulary layer, not evaluator logic.

### Important Symbols / Configuration
- `type Operator string`
  - Strongly-typed alias for selector operators to reduce raw string usage.
- Constants:
  - Existence: `Exists ("exists")`, `DoesNotExist ("!")`
  - Equality: `Equals ("=")`, `DoubleEquals ("==")`, `NotEquals ("!=")`
  - Set-based: `In ("in")`, `NotIn ("notin")`
  - Numeric comparison: `GreaterThan ("gt")`, `LessThan ("lt")`

No runtime config, flags, or environment coupling in this file.

### Dependencies
- No imports; zero direct code dependencies.
- Semantic dependency on consumers mentioned in comments:
  - `labels.Requirement`
  - `fields.Requirement`

### Integration Role
Acts as a low-level contract across selector parsers/validators/evaluators in `k8s.io/apimachinery` (vendored here via containerd). Any code converting selector syntax to requirements depends on these exact token values.

### Risks
- **String token compatibility risk:** Changing any constant value breaks parser interoperability and persisted/query formats.
- **Operator ambiguity:** Supporting both `"="` and `"=="` implies callers/parsers must normalize or intentionally preserve both forms.
- **Semantic drift in vendored copy:** If upstream Kubernetes adds/removes operators, stale vendored code can diverge from expected selector behavior.

### Study Notes
- Treat this file as a protocol definition; behavior lives elsewhere.
- When tracing selector bugs, map parsed token -> `Operator` constant first, then inspect `labels/fields Requirement` handling.
- Pay attention to which operators are valid for labels vs fields in downstream validation logic.

