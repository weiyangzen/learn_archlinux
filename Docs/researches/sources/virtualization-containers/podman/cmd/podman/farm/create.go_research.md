# Research: sources/virtualization-containers/podman/cmd/podman/farm/create.go

Source group: `group-034568-46b65931fbe3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/cmd/podman/farm/build.go`

- **Purpose**: Implements `podman farm build`, orchestrating multi-arch builds across farm nodes and assembling results into a manifest list.
- **Important symbols/config**:
  - `buildOptions` bundles `common.BuildFlagsWrapper` plus farm-specific flags: `local`, `platforms`, `farm`.
  - `buildCommand` (`cobra.Command`) defines CLI behavior and attaches flags.
  - Hidden-flag guard via `common.FarmBuildHiddenFlags`.
  - Requires `--tag`; validates first tag contains `/` (expects fully-qualified-ish ref).
  - Sets `opts.Output=""` before remote builds and preserves original as `manifestName`.
- **Dependencies**:
  - CLI infra: `cobra`, `registry.Commands`, `utils.AliasFlags`.
  - Build parsing/flags: `common.DefineBuildFlags`, `common.ParseBuildOpts`.
  - Farm runtime: `pkg/farm.NewFarm`, `Farm.Schedule`, `Farm.Build`.
  - Logging and temp cleanup: `logrus`, `os.RemoveAll`.
- **Integration role**: This is the core execution path of the farm feature; it bridges generic Podman build flags to farm scheduling/execution and manifest assembly.
- **Risks/edge cases**:
  - Full-image-name validation is shallow (`strings.Contains(tag[0], "/")`), may accept invalid refs.
  - Only first `--tag` value is validated.
  - Mutating `opts.Output` relies on downstream behavior for unnamed per-node images.
  - `tls-verify` is only propagated if explicitly set, so node-side config divergence is intentional but potentially surprising.
- **Study notes**:
  - Trace `pkg/farm` for schedule semantics and how manifest creation/push occurs.
  - Review `common.FarmBuildHiddenFlags` to understand intentionally unsupported build flags.

---

### FILE: `sources/virtualization-containers/podman/cmd/podman/farm/create.go`

- **Purpose**: Implements `podman farm create`, creating a farm and optionally attaching existing system connections.
- **Important symbols/config**:
  - `createCommand` requires `NAME`, optional `[CONNECTIONS...]`.
  - Uses `config.EditConnectionConfig` transactional edit.
  - Sets `cfg.Farm.Default` if this is the first farm (`len(cfg.Farm.List) == 1`).
- **Dependencies**:
  - `go.podman.io/common/pkg/config` for connection/farm persistence.
  - `slices.Contains` for duplicate suppression within a farm.
- **Integration role**: Entry point for defining farm topology in Podman’s connection config.
- **Risks/edge cases**:
  - Fails hard if any supplied connection is unknown; no partial create.
  - Empty farm creation is allowed and persisted.
- **Study notes**:
  - Confirm config file locking/atomicity guarantees inside `EditConnectionConfig`.
  - Compare behavior with `podman system connection add --farm` flow mentioned in help text.

---

### FILE: `sources/virtualization-containers/podman/cmd/podman/farm/farm.go`

- **Purpose**: Defines top-level `podman farm` command namespace.
- **Important symbols/config**:
  - `farmCmd` with `RunE: validate.SubCommandExists` to enforce subcommand usage.
  - Registered globally via `registry.Commands`.
- **Dependencies**:
  - `cobra` command tree.
  - `validate.SubCommandExists`.
- **Integration role**: Anchor parent command for `build/create/list/remove/update`.
- **Risks/edge cases**:
  - Minimal logic; main risk is discoverability/help quality rather than runtime behavior.
- **Study notes**:
  - Validate that all farm subcommands are consistently registered under this parent in init order.

---

### FILE: `sources/virtualization-containers/podman/cmd/podman/farm/list.go`

- **Purpose**: Implements `podman farm list|ls`, with table, template, or JSON output.
- **Important symbols/config**:
  - `lsOpts.Format` controls output rendering.
  - Retrieves farms via `registry.PodmanConfig().ContainersConfDefaultsRO.GetAllFarms()`.
  - Sorts by `Name` for stable listing.
  - Uses `report` package for templating and header rendering.
- **Dependencies**:
  - `config.Farm` type for format autocomplete.
  - `common.AutocompleteFormat`, `report.New/Parse/Execute`.
- **Integration role**: Read-only visibility into farm definitions and default/read-write metadata.
- **Risks/edge cases**:
  - `if format == "" && len(args) > 0 { format = "json" }` is effectively dead with `validate.NoArgs`.
  - Output headers use `[]map[string]string`, while data rows are struct values; relies on report package flexibility.
- **Study notes**:
  - Check `GetAllFarms()` origin and whether it merges multiple config scopes.
  - Confirm expected meaning of `.ReadWrite` in displayed model.

---

### FILE: `sources/virtualization-containers/podman/cmd/podman/farm/remove.go`

- **Purpose**: Implements `podman farm remove|rm`, deleting selected farms or all farms.
- **Important symbols/config**:
  - `rmOpts.All` (`--all/-a`) path clears `cfg.Farm.List` and `cfg.Farm.Default`.
  - Non-`--all` path validates args, deletes existing keys, warns for missing farms.
  - Reassigns default farm to first remaining map key if needed.
- **Dependencies**:
  - `config.EditConnectionConfig`.
  - `logrus` for non-fatal warnings.
- **Integration role**: Cleanup and lifecycle management of farm definitions.
- **Risks/edge cases**:
  - Error text typo: `"requires at lease 1 arg(s)"`.
  - New default selection from map iteration is nondeterministic.
  - Mixed existing/non-existing farm args can still succeed partially.
- **Study notes**:
  - Decide whether nondeterministic default reassignment is acceptable UX.
  - Verify warning/error behavior matches other Podman remove commands.

---

### FILE: `sources/virtualization-containers/podman/cmd/podman/farm/update.go`

- **Purpose**: Implements `podman farm update` for membership changes and default-farm toggling.
- **Important symbols/config**:
  - Flags: `--add`, `--remove`, `--default`.
  - Uses `cmd.Flags().Changed("default")` to distinguish explicit false from unset.
  - Builds a temporary map (`cMap`) for dedupe and add/remove mutation, then writes back list.
- **Dependencies**:
  - `config.EditConnectionConfig`.
  - `slices.Contains` for removal checks.
- **Integration role**: Mutable maintenance path for existing farms without recreate/remove cycles.
- **Risks/edge cases**:
  - Final connection order becomes nondeterministic (map iteration) after updates.
  - Removing unknown connection from farm is hard error (aborts full update).
  - `--default=false` explicitly clears any default farm, which may surprise users.
- **Study notes**:
  - If deterministic config diffs matter, connection list should be sorted before save.
  - Compare strict failure semantics for `--remove` with user expectations for idempotent ops.

