# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/log/context.go

Source group: `group-033793-ea3c522faa86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/log/context.go`

**Purpose**
Provides context-scoped logging helpers around `logrus.Entry`, including structured fields and hierarchical `"module"` tagging.

**Important symbols / configuration**
- `G`: alias of `GetLogger`, used as short-form logger accessor.
- `L`: default logger entry (`logrus.StandardLogger()` wrapped as `Entry`).
- `loggerKey`, `moduleKey`: unexported context keys to avoid key collisions.
- `Fields = map[string]any`: convenience alias for structured field injection.
- `WithLogger`, `WithFields`, `WithField`: attach/extend logger in `context.Context`.
- `WithModule`: appends module path (`parent/child`) and adds `"module"` field to logger.
- `GetLogger`, `GetModulePath`: safe fallbacks to default logger / empty module.

**Dependencies**
- Go stdlib: `context`, `path`.
- External: `github.com/sirupsen/logrus`.

**Integration role**
Acts as the common logging context layer for swarmkit components: callers pass `context.Context` through call chains, enrich it with fields/modules, and retrieve a consistent logger without explicit logger plumbing everywhere.

**Risks / edge cases**
- Type assertions (`logger.(*logrus.Entry)`, `module.(string)`) can panic if context values under these keys are corrupted or set incorrectly.
- `WithField` forces `value string`; non-string values require `WithFields`.
- `path.Join` normalizes path elements; module names containing `..` or slashes may be normalized unexpectedly.
- Deduplication in `WithModule` only avoids immediate duplicate leaf module (`path.Base(parent) == module`), not broader cycle prevention.

**Study notes**
- Check where `WithModule` is called to understand module-path conventions.
- Verify whether any external code writes to these context keys (should not, keys are private types).
- Confirm logging formatters include `"module"` and other fields in output.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/log/grpc.go`

**Purpose**
Bridges gRPC internal logging (`grpclog.LoggerV2`) to swarmkit’s logrus-based logging setup.

**Important symbols / configuration**
- `logrusWrapper{*logrus.Entry}`: adapter implementing gRPC logger interface behavior.
- `V(l int) bool`: translates gRPC verbosity index to logrus level check via `logrusLevel := 4 - l`.
- `init()`: creates `context` with module `"grpc"` and globally installs wrapper via `grpclog.SetLoggerV2(...)`.

**Dependencies**
- Go stdlib: `context`.
- External: `github.com/sirupsen/logrus`, `google.golang.org/grpc/grpclog`.
- Internal coupling: uses `WithModule` and `G` from same `log` package.

**Integration role**
Global initialization point that redirects all gRPC library logs into the same structured logging pipeline used by swarmkit, tagged with module `grpc`.

**Risks / edge cases**
- Global side effect in `init()` replaces gRPC logger process-wide at import time; can conflict with other logger setup expectations.
- Level-mapping logic in `V` is compact but non-obvious; future changes in gRPC/logrus level semantics could silently break verbosity behavior.
- Because this is vendored code, upstream changes may diverge from local expectations during upgrades.

**Study notes**
- Validate actual gRPC call paths that rely on `V()` to ensure intended verbosity gating.
- Audit import order / multiple logger initializers in the broader repo to detect logger override conflicts.
- When debugging missing gRPC logs, inspect `logrus` global level and this `V` mapping first.

