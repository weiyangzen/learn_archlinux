# Research: sources/virtualization-containers/podman/cmd/podman/system/connection/default.go

Source group: `group-034584-f80ee559179d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/podman/cmd/podman/system/connection/add.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/cmd/podman/system/connection/add.go)
- Purpose: Implements `podman system connection add` and `podman context create` for persisting connection endpoints into Podman’s connections config.
- Important symbols/configuration: `addCmd`, `createCmd`, global `cOpts` flag bundle (`identity`, `port`, `socket-path`, TLS files, `default`, hidden `farm`), `dockerPath`, `translateDest`.
- Validation logic: Adds `ssh://` when scheme missing; parses URL; enforces scheme-specific flag constraints; validates unix socket path shape; requires TCP port; rejects partial `--tls-cert/--tls-key`.
- Dependencies: Cobra CLI, `config.EditConnectionConfig`, `config.Destination`, `ssh.Create`/`ssh.DefineMode`, `registry.PodmanConfig()` (SSH mode), `logrus` warnings.
- Integration role: Primary write path for connection records and farm membership; also compatibility surface for Docker-style context creation flags.
- Risks/edge cases:
  - TCP error text says port may come from `--port`, but code only checks URL port for TCP.
  - Unknown URI schemes are accepted with only a warning and then persisted.
  - Unix path nonexistence/permission issues warn but do not block saving.
  - `createCmd` UX is compatibility-oriented and can yield empty destination if `--docker` absent.
  - Farm append does not deduplicate connection names.
- Study notes: Follow into `common/pkg/config` for `ConnectionsFile` semantics and persistence guarantees, and `common/pkg/ssh.Create` to understand SSH-specific side effects/probing.

## [sources/virtualization-containers/podman/cmd/podman/system/connection/default.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/cmd/podman/system/connection/default.go)
- Purpose: Implements `podman system connection default` and `podman context use` to switch the active default connection.
- Important symbols/configuration: `dfltCmd`, `useCmd`, `defaultRunE`.
- Dependencies: Cobra, `common.AutocompleteSystemConnections`, `config.EditConnectionConfig`.
- Integration role: Minimal mutation path that only updates `cfg.Connection.Default` after existence check.
- Risks/edge cases:
  - If the target name is missing, returns a clear error; no auto-create behavior.
  - No fallback default selection logic when current default is invalid/removed elsewhere.
- Study notes: Compare with remove/rename flows to see how default consistency is maintained across mutations.

## [sources/virtualization-containers/podman/cmd/podman/system/connection/list.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/cmd/podman/system/connection/list.go)
- Purpose: Implements `list/ls` and `inspect` views for configured connections, including table/json/template output.
- Important symbols/configuration: `listCmd`, `inspectCmd`, `inspect()`, `--format`, `--quiet`; special format keyword `tls`.
- Dependencies: `registry.PodmanConfig().ContainersConfDefaultsRO.GetAllConnections()`, `report` package, JSON library from registry, Go `slices` and sorting.
- Integration role: Read-only reporting surface for connection inventory and scripting.
- Risks/edge cases:
  - `inspect` defaults to JSON based on `args != nil`; behavior depends on nil-vs-empty slice call pattern.
  - Name filters silently omit unknown names instead of erroring.
  - `--quiet` bypasses sorting/template output and prints names in source iteration order.
- Study notes: Inspect `GetAllConnections()` ordering/merge behavior (user/system config layering) to interpret output determinism.

## [sources/virtualization-containers/podman/cmd/podman/system/connection/remove.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/cmd/podman/system/connection/remove.go)
- Purpose: Implements `remove/rm` for one connection or all connections.
- Important symbols/configuration: `rmCmd`, `rmOpts.All`, hidden Docker-compat `--force`.
- Dependencies: Cobra argument validator, `config.EditConnectionConfig`, Go `slices.Index` for farm membership removal.
- Integration role: Destructive config mutation path; also cleans farm member lists.
- Risks/edge cases:
  - Deleting a nonexistent name is silent.
  - When `--all`, farm lists are emptied but farm keys/default metadata are not removed/reset.
  - Removing default connection sets default to empty rather than auto-selecting another existing connection.
- Study notes: Verify how other commands handle empty default and whether higher layers prompt or recover.

## [sources/virtualization-containers/podman/cmd/podman/system/connection/rename.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/cmd/podman/system/connection/rename.go)
- Purpose: Implements `rename/mv` for connection keys in config.
- Important symbols/configuration: `renameCmd`, `rename()` map key move and default-name rewrite.
- Dependencies: Cobra, autocomplete helper, `config.EditConnectionConfig`.
- Integration role: Administrative mutation path for connection naming without changing endpoint payload.
- Risks/edge cases:
  - No guard against `NEW` already existing; overwrite can occur.
  - Farm membership lists are not updated from old name to new name, causing referential drift.
  - Command is wired under `system connection` (not `context`) unlike some sibling aliases.
- Study notes: Cross-check farm consumers to determine impact of stale member names after rename.

