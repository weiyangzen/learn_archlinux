# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/config/deprecated.go

Source group: `group-035377-5d81bc1632c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/config/deprecated.go`

**Purpose**
- Compatibility/deprecation shim in Ginkgo v2’s `config` package.
- Keeps legacy type names available for compile-time compatibility (especially custom V1 reporters), while blocking old global-config access patterns.

**Important symbols / configuration**
- `type GinkgoConfigType = DeprecatedGinkgoConfigType`
- `type DeprecatedGinkgoConfigType struct { ... }`  
  - Carries legacy suite/runtime fields (seed, focus/skip, fail-fast, flake attempts, parallel node/total, hosts, etc.).
- `type DefaultReporterConfigType = DeprecatedDefaultReporterConfigType`
- `type DeprecatedDefaultReporterConfigType struct { ... }`  
  - Carries legacy reporter-output fields (color, verbosity, trace, report file, thresholds).
- Sentinel deprecation types/vars:
  - `GinkgoConfigIsNoLongerAccessibleFromTheConfigPackageUseTheDSLsGinkgoConfigurationFunctionInstead`
  - `var GinkgoConfig = ...{}`
  - `DefaultReporterConfigIsNoLongerAccessibleFromTheConfigPackageUseTheDSLsGinkgoConfigurationFunctionInstead`
  - `var DefaultReporterConfig = ...{}`
- These intentionally “poison” old global variables so field access fails at compile time with an explicit hint.

**Dependencies**
- No imports; self-contained declarations.
- Comment-level linkage to:
  - Ginkgo DSL `GinkgoConfiguration()`
  - Replacement config types in Ginkgo `types` package.

**Integration role**
- Vendored bridge layer during migration from Ginkgo v1-style config access to v2 APIs.
- Lets older code referencing type names still compile, but forces migration away from `config.GinkgoConfig` / `config.DefaultReporterConfig` globals.

**Risks**
- Future minor Ginkgo release may remove these aliases/shims; downstream vendored consumers may break.
- Developers may misread available names as fully supported APIs; comments indicate deprecation and eventual removal.
- Mixed old/new config usage can cause maintenance confusion in tests/reporters.

**Study notes**
- Migration target is explicit: use DSL `GinkgoConfiguration()` for current config copies.
- Treat `config` package symbols here as transitional only; prefer `types` + DSL access paths in new code.

