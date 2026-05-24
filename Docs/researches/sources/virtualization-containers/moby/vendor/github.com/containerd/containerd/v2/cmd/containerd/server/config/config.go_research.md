# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/cmd/containerd/server/config/config.go

Source group: `group-033134-cf2d3097cde5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/cmd/containerd/server/config/config.go`

**Purpose**
- Defines containerd daemon config schema and lifecycle: parse TOML, validate, migrate legacy versions, resolve imports, merge layered configs, and decode plugin-specific sub-configs.
- Centralizes backward-compat behavior for config versions (notably v1 -> v2 plugin name migration).

**Important symbols / configuration**
- `Config` struct: top-level daemon settings (`Root`, `State`, `TempDir`, `GRPC`, `TTRPC`, `Debug`, `Metrics`, `Plugins`, `ProxyPlugins`, `Timeouts`, `Imports`, `StreamProcessors`, etc.).
- `ValidateVersion()`: rejects config versions newer than `version.ConfigVersion`; enforces fully-qualified plugin URIs in `DisabledPlugins`/`RequiredPlugins`.
- `MigrateConfigTo()`, `migrations`, `v1Migrate()`, `v1MigratePluginName()`: versioned migration pipeline; rewrites legacy short plugin names to fully-qualified URIs, with ambiguity warnings.
- `LoadConfig()`: iterative import loader with cycle prevention (`loaded` map), per-file migration (for v0/v1), merge into output, and final validation.
- `loadConfigFile()`: strict TOML decode with unknown-field warning fallback; logs exact row/column on decode errors.
- `resolveImports()`: supports relative paths and glob imports.
- `mergeConfig()`: uses `mergo` with custom `sliceTransformer` (dedupe + append semantics); then explicitly replaces map values for `StreamProcessors`, `ProxyPlugins`, `Timeouts`.
- `Decode()`: plugin-specific sub-config decoding with strict mode first, then tolerant fallback with warnings.
- `V2DisabledFilter()`: converts disabled URI list into `plugin.DisableFilter`.

**Dependencies**
- External libs: `github.com/pelletier/go-toml/v2` (strict TOML decode), `dario.cat/mergo` (merge behavior).
- containerd internals: `version.ConfigVersion`, `log`, `plugin`, `errdefs`.
- Standard library: reflection-based slice merging, filesystem/path handling, I/O.

**Integration role**
- Acts as containerd server’s config boundary between on-disk TOML and runtime plugin/server initialization.
- Enables multi-file config composition via `imports`, while preserving compatibility with deprecated config layouts.
- Supplies plugin filtering (`V2DisabledFilter`) and per-plugin decode entrypoint (`Decode`) used by plugin init paths.

**Risks / edge cases**
- Migration table is index-based on `Config.Version`; adding new versions requires careful `migrations` maintenance to avoid out-of-range or skipped transforms.
- URI validity check uses `strings.ContainsAny(p, ".")`; minimal validation may accept malformed URIs if they contain dots.
- Import order is append-based BFS over `pending`; effective precedence depends on load/merge order and could surprise operators.
- Unknown TOML keys are tolerated (warn then continue), which improves compatibility but can hide typos/misconfigurations.
- `mergeConfig` has special map replacement rules only for selected maps; future map fields require explicit handling (noted in source comment), otherwise merge semantics may be wrong.

**Study notes**
- Compare merge precedence empirically for main config vs imported files, especially slices and maps.
- Trace call sites of `Decode()` to understand plugin config contract expectations.
- Review how `version.ConfigVersion` is advanced across containerd releases to ensure migration coverage stays complete.
- Check vendor sync against upstream containerd for any divergence in migration/validation behavior.

