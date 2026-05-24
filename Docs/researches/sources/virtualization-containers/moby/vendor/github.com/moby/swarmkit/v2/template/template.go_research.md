# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/template/template.go

Source group: `group-033835-98483231fd74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/template/context.go`

**Purpose**
- Defines the templating data model (`Context`, `PayloadContext`) and expansion entrypoints for task/runtime values.
- Builds safe(ish) per-task template context for container fields and config/secret payload templating.

**Important symbols / configuration**
- `Context`: exposes `.Service`, `.Node`, `.Task` fields to templates.
- `NewContext(...)`: fills service/node/task fields; `Task.Slot` falls back to `NodeID` when slot is `0`.
- `Context.Expand(...)`: parses+executes template via `newTemplate`.
- `PayloadContext`: embeds `Context` plus task/dependency-restricted getters and `sensitive` flag.
- `secretGetter`, `configGetter`, `envGetter`: template funcs used in payload templating.
- `NewPayloadContextFromTask(...)`: applies `secrets.Restrict(...)` and `configs.Restrict(...)`.

**Dependencies**
- SwarmKit API/task types: `api`, `api/naming`.
- Runtime dependency interfaces: `agent/exec`.
- Access control wrappers: `agent/secrets`, `agent/configs`.
- Go templating: `text/template` (via `newTemplate`).

**Integration role**
- Feeds all expansion paths in this package (`ExpandContainerSpec`, `ExpandSecretSpec`, `ExpandConfigSpec`).
- Enforces task-scoped access: only secrets/configs referenced in container spec by target filename are accessible.

**Risks**
- Explicit warning in code: adding fields with methods can expose callable methods in templates.
- `envGetter` returns empty string with no error when variable missing (silent fallback).
- Secret/config lookup is by target filename; duplicate names may be ambiguous.
- Payload processing converts bytes to string and back (non-text/binary payload caveat).
- `PayloadContext.sensitive` is mutable state during expansion.

**Study notes**
- Security model is “restricted getter + template surface minimization,” not full sandboxing.
- Slot fallback behavior (`NodeID` for global/non-slot tasks) matters for naming templates.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/template/expand.go`

**Purpose**
- Implements concrete expansion flows for container spec fields and templated secret/config payloads.

**Important symbols / configuration**
- `ExpandContainerSpec(...)`: copies container spec, expands `Env`, mount string fields, volume label/driver options, and `Hostname`.
- `expandEnv`, `expandMounts`, `expandMap`, `expandPayload`: helper transformers.
- `ExpandSecretSpec(...)`: expands only when `Spec.Templating.Name == "golang"`.
- `ExpandConfigSpec(...)`: same as secret expansion, additionally returns `sensitive` bool.

**Dependencies**
- Uses `Context`/`PayloadContext` expansion from same package.
- Uses `exec.DependencyGetter` for secret/config lookup during payload templating.
- Error wrapping via `pkg/errors`.

**Integration role**
- Agent-side runtime interpolation before task execution.
- Bridges task/node metadata and restricted dependency access into final runnable specs.

**Risks**
- Only selected fields are templated; others are intentionally untouched.
- Unsupported templating type returns error (`"unrecognized template type"`).
- Expansion failures return partially processed copies in some paths.
- `expandPayload` assumes text template semantics on raw bytes.

**Study notes**
- Design separates container-field templating (simple context) from payload templating (extended funcs + secret sensitivity tracking).

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/template/getter.go`

**Purpose**
- Wraps dependency getters so secrets/configs are transparently template-expanded on retrieval.

**Important symbols / configuration**
- `templatedSecretGetter.Get(...)`: fetches underlying secret then applies `ExpandSecretSpec`.
- `TemplatedConfigGetter` interface: adds `GetAndFlagSecretData(...)`.
- `templatedConfigGetter.GetAndFlagSecretData(...)`: returns expanded config + whether secret data was interpolated.
- `NewTemplatedDependencyGetter(...)`: composes templated secret/config getters and pass-through volumes getter.

**Dependencies**
- `exec.DependencyGetter`, `exec.SecretGetter`, `exec.ConfigGetter`, `exec.VolumeGetter`.
- Expansion functions from `expand.go`.

**Integration role**
- Central adapter for consumers that expect `DependencyGetter` but need templating behavior.
- Preserves volume behavior unchanged while upgrading secret/config retrieval semantics.

**Risks**
- Defensive nil-provider checks exist, but callers still must pass valid dependency graph.
- Shallow struct copy + spec replacement; behavior relies on protobuf/object copy semantics being sufficient.
- Error path returns original object alongside wrapped error in some cases.

**Study notes**
- `Get` for configs deliberately discards sensitivity flag; callers needing leakage-aware handling must use `GetAndFlagSecretData`.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/template/template.go`

**Purpose**
- Defines base template function set and template construction policy.

**Important symbols / configuration**
- Global `funcMap` includes `join(sep, ...parts)` helper.
- `newTemplate(...)`: `Option("missingkey=error")` enforces strict missing-key failures; merges optional extra funcs (`secret`, `config`, `env` in payload mode).

**Dependencies**
- Go `text/template`, `strings`.

**Integration role**
- Shared parser/executor configuration used by both `Context.Expand` and `PayloadContext.Expand`.
- Provides consistent strictness across all templating entrypoints.

**Risks**
- `join` assumes at least one arg (`s[0]`); bad template calls can trigger execution error.
- Strict missing-key behavior increases safety but can break templates with absent fields.

**Study notes**
- This file is the policy choke-point: function surface and missing-key behavior are defined here for the whole package.

