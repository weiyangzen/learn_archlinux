# Research: sources/virtualization-containers/containerd/pkg/deprecation/deprecation.go

Source group: `group-028512-b31857ef9dd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/deprecation/deprecation.go`

### Purpose
Defines a centralized registry of containerd deprecation warning identifiers and their user-facing messages. It standardizes how deprecated features/config fields are named, validated, and rendered.

### Important symbols / configuration
- `type Warning string`: typed identifier for deprecation keys.
- `const Prefix = "io.containerd.deprecation/"`: canonical namespace for warning IDs (noted as useful for plugin export filtering).
- Warning constants (examples):
  - CRI registry config deprecations: `CRIRegistryMirrors`, `CRIRegistryAuths`, `CRIRegistryConfigs`
  - CNI config deprecation: `CRICNIBinDir`
  - Tracing config deprecations: `TracingOTLPConfig`, `TracingServiceConfig`
  - Runtime/platform deprecations: `NRIV010Plugin`, `CgroupV1`, `CRIEnableCDI`
  - Runc task API option deprecations: `RuncOptionsTaskAPIAddress`, `RuncOptionsTaskAPIVersion`
- `EnvPrefix = "CONTAINERD_ENABLE_DEPRECATED_"`: environment variable prefix for toggling deprecated behavior (actual parsing/use is outside this file).
- `messages map[Warning]string`: source of truth for human-readable deprecation notices, including version timelines and migration guidance.
- API helpers:
  - `Valid(id Warning) bool`: checks whether ID exists in `messages`.
  - `Message(id Warning) (string, bool)`: retrieves message + presence bit.

### Dependencies
- No external imports; pure package-level constants/map/functions.
- Semantic dependency on containerd versioning policy and config schema names referenced in message text.

### Integration role
- Acts as a shared deprecation metadata layer for other packages/plugins.
- `Prefix` enables downstream filtering/selection of exported warnings.
- `Valid`/`Message` provide stable lookup primitives so callers can avoid hardcoding message text.

### Risks / maintenance concerns
- Consistency risk: warning constants and `messages` must stay in sync; otherwise `Valid` fails for declared IDs.
- Type-safety gap: `CRICNIBinDir` is untyped (`string` constant) unlike others (`Warning`), which can weaken compile-time checks.
- Message staleness risk: hardcoded removal versions/dates may drift from actual release plans.
- No ordering/metadata structure beyond freeform text; harder to programmatically enforce deprecation schedules.

### Study notes
- This file intentionally separates **identifier** from **message retrieval**, indicating callers likely transport IDs through APIs/logs and resolve text late.
- Presence of `EnvPrefix` suggests a compatibility gate system elsewhere; follow-up research should locate env parsing and enforcement paths.
- Good candidate for future schema formalization (fields like `deprecated_since`, `remove_by`, `replacement`) if machine-readable policy is needed.

