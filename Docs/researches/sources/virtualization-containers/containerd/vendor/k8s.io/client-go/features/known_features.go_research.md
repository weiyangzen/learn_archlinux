# Research: sources/virtualization-containers/containerd/vendor/k8s.io/client-go/features/known_features.go

Source group: `group-029364-36c1bba560e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/virtualization-containers/containerd/vendor/k8s.io/client-go/features/envvar.go

**Purpose**
Implements the default `client-go` feature-gate backend (`envVarFeatureGates`) that resolves feature states from `KUBE_FEATURE_<FeatureName>` environment variables, with runtime overrides via `Set`/`SetForTesting`.

**Important symbols / configuration**
- `newEnvVarFeatureGates(features map[Feature]FeatureSpec)`: clones known features and initializes state.
- `envVarFeatureGates.Enabled(key)`: precedence order is `Set` override -> env var snapshot -> `FeatureSpec.Default`; panics for unknown feature.
- `Set` and `SetForTesting`: mutable overrides, with lock enforcement bypass only in testing path.
- `getEnabledMapFromEnvVar()`: one-time env read via `sync.Once`; parses booleans only.
- Env var contract: `KUBE_FEATURE_<feature>` values must parse as bool (`true/false/1/0/...` per `strconv.ParseBool`).
- Lock behavior: if `FeatureSpec.LockToDefault` and env/set tries to diverge, it is rejected/logged.

**Dependencies**
- Stdlib: `os`, `strconv`, `sync`, `sync/atomic`, `fmt`.
- K8s libs: `naming.GetNameFromCallsite`, `utilruntime.HandleErrorWithLogger`, `klog`.
- Relies on local `Feature`/`FeatureSpec` model from `features` package.

**Integration role**
Acts as the package’s default global gate implementation used by `FeatureGates()` until replaced; suitable for libraries/components that want env-only toggles without wiring a larger featuregate registry.

**Risks**
- `Enabled` panics on unknown feature, so callers must only query registered keys.
- Env vars are snapshotted once; later environment changes do not apply.
- Replacing gates after first `Enabled` read can produce mixed behavior (warned elsewhere).
- Logging is non-contextual (`klog.Background()`), which can reduce traceability in embedded consumers.

**Study notes**
Focus on concurrency design: `sync.Once` for initialization, `atomic.Value` for immutable map swap, RW lock for set-overrides. This file is the precedence and mutation core of feature evaluation.

---

## sources/virtualization-containers/containerd/vendor/k8s.io/client-go/features/features.go

**Purpose**
Defines public feature-gate APIs and global lifecycle: access (`FeatureGates()`), registration helpers, and replacement of default implementation.

**Important symbols / configuration**
- Types: `Feature`, `FeatureSpec`, `VersionedSpecs`, `Gates`, `Registry`, `VersionedRegistry`.
- Release markers: `Alpha`, `Beta`, `GA`, `Deprecated`.
- `FeatureGates()`: loads global gates from `atomic.Value` wrapper.
- `AddFeaturesToExistingFeatureGates` / `AddVersionedFeaturesToExistingFeatureGates`: exports built-in feature sets into external registries.
- `ReplaceFeatureGates(newFeatureGates)`: swaps global implementation and warns if default env-backed gates were already consumed.
- `unversionedFeatureGates(...)`: picks last (latest) spec per feature and strips `Version`.
- `init()`: installs default env-var-based gate set at package load.

**Dependencies**
- `sync/atomic` for global gate pointer safety.
- `k8s.io/apimachinery/pkg/util/version` for version fields.
- `utilruntime.HandleErrorWithContext` for late-replacement warning.

**Integration role**
Bridge layer between `client-go` and host binaries (e.g., Kubernetes components) that may want centralized feature-gate control. Supports both standalone env-var mode and external gate ownership.

**Risks**
- Global mutable singleton can create init-order sensitivity across imports.
- `unversionedFeatureGates` assumes versioned specs are ordered; it takes the final element without sorting/validation.
- Swapping gates after use is allowed but explicitly risky and only warned, not prevented.

**Study notes**
Track startup flow: `init()` sets defaults, consumers may call `Add*` then `ReplaceFeatureGates` early to avoid env snapshot side effects and warning conditions.

---

## sources/virtualization-containers/containerd/vendor/k8s.io/client-go/features/known_features.go

**Purpose**
Declares the canonical list of `client-go` feature keys plus their versioned default/phase metadata (`defaultVersionedKubernetesFeatureGates`).

**Important symbols / configuration**
- Feature constants include: `AtomicFIFO`, `ClientsAllowCARotation`, `ClientsAllowCBOR`, `ClientsAllowTLSCacheGC`, `ClientsPreferCBOR`, `InOrderInformers`, `InOrderInformersBatchProcess`, `InformerResourceVersion`, `UnlockWhileProcessingFIFO`, `WatchListClient`.
- `defaultVersionedKubernetesFeatureGates` maps each feature to one or more `FeatureSpec` entries (`Version`, `Default`, `PreRelease`, optional `LockToDefault`).
- Notable transitions:
- `InOrderInformers` becomes GA at `1.36` and locked to default (`true`).
- `InformerResourceVersion` flips default `false -> true` at `1.35`.
- `WatchListClient` flips default `false -> true` at `1.35`.

**Dependencies**
- `k8s.io/apimachinery/pkg/util/version` for `version.MustParse(...)`.

**Integration role**
Source-of-truth inventory consumed by `features.go` to build runtime gates (versioned export and unversioned default gate initialization).

**Risks**
- Metadata drift risk: comments, release phase, and map entries must stay aligned.
- `MustParse` would panic on invalid version literals (safe here if literals remain valid).
- Relationship constraints are documented textually (e.g., `ClientsPreferCBOR` depends on `ClientsAllowCBOR`) and not enforced in this file.

**Study notes**
This file is policy/data, not behavior. For behavior analysis, pair it with `unversionedFeatureGates` and `envVarFeatureGates.Enabled` to see how defaults and locks become runtime decisions.

