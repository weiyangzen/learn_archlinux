# Research: sources/virtualization-containers/podman/cmd/podman/machine/os/os_unsupported.go

Source group: `group-034575-b7fb94476672`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/cmd/podman/machine/os/apply.go`
- **Purpose:** Defines `podman machine os apply` CLI command to apply an OCI/URI OS layer image to a machine VM.
- **Important symbols/config:**
  - `applyCmd` (`cobra.Command`): usage `apply [options] URI|IMAGE [MACHINE]`, args `1..2`.
  - `restart` flag (`--restart`): controls whether VM restarts after apply.
  - `apply(...)`: builds `ManagerOpts`, resolves manager via `NewOSManager`, calls `osManager.Apply(...)`.
- **Dependencies:** `cobra`, Podman CLI registry/validation/autocomplete, machine command tree, `pkg/machine/os.ApplyOptions`.
- **Integration role:** Entry point wiring from CLI layer into OS manager abstraction (guest vs host-side manager selected later).
- **Risks/notes:**
  - `Apply` is called with both positional `args[0]` and `ApplyOptions.Image`; possible duplication by design but worth tracing in manager implementation.
  - Completion intentionally returns default shell completion to allow URI/path completion, not just image names.

## `sources/virtualization-containers/podman/cmd/podman/machine/os/manager.go`
- **Purpose:** Chooses the concrete OS manager implementation based on runtime context (inside VM vs outside VM) and target VM/provider.
- **Important symbols/config:**
  - `ManagerOpts{VMName, CLIArgs, Restart}`: shared input for command handlers.
  - `NewOSManager(...)`:
    - If running inside Podman machine and no VM name: `guestOSManager()`.
    - Else: resolve default VM name (`define.DefaultMachineName`), verify VM via `shim.VMExists`, reject `WSLVirt`, return `pkgOS.MachineOS`.
  - `guestOSManager()`: currently supports only Fedora CoreOS (`pkgOS.OSTree`), else error.
  - `GetDistribution()`: parses `/etc/os-release` for `ID` and `VARIANT_ID`.
- **Dependencies:** `common/pkg/machine` (environment detection), machine `define`, machine `shim`, machine OS package.
- **Integration role:** Core dispatcher used by both `apply` and `upgrade` commands to route behavior to correct backend.
- **Risks/notes:**
  - Distribution parsing is minimal (only `ID=` and `VARIANT_ID=`); edge cases in quoting/formatting could mis-detect OS.
  - In-VM path only supports Fedora CoreOS; other guest distros hard-fail (`unsupported OS`).
  - WSL explicitly unsupported for these operations.

## `sources/virtualization-containers/podman/cmd/podman/machine/os/os_unsupported.go`
- **Purpose:** Build-tagged no-op for unsupported architectures.
- **Important symbols/config:** Build tag `!amd64 && !arm64`; `init()` intentionally empty.
- **Dependencies:** None.
- **Integration role:** Prevents registration of `podman machine os` commands on unsupported platforms at build time.
- **Risks/notes:** Behavior is silent omission of commands; discoverability relies on platform docs/help elsewhere.

## `sources/virtualization-containers/podman/cmd/podman/machine/os/upgrade.go`
- **Purpose:** Defines `podman machine os upgrade` command, including dry-run and structured output modes.
- **Important symbols/config:**
  - `upgradeCmd` (`cobra.Command`): usage `upgrade [options] [NAME]`, max one arg.
  - `upgradeOpts` package-global `opts` with flags:
    - `--dry-run/-n`
    - `--host-version` (hidden, advanced)
    - `--format/-f` (currently only `json`; implies dry-run behavior by description)
    - `--restart`
  - `upgrade(...)`: resolves manager, builds `os.UpgradeOptions{ClientVersion, DryRun}`, parses optional semver host version, validates format and flag conflicts, then calls `osManager.Upgrade(context.Background(), ...)`.
- **Dependencies:** `cobra`, `semver/v4`, Podman completion/registry/validate/version, machine OS package.
- **Integration role:** CLI-to-backend adapter for machine OS lifecycle upgrades, with compatibility/version gating inputs.
- **Risks/notes:**
  - Validation enforces `--restart` incompatible with `--dry-run` or `--format`.
  - `ValidArgsFunction` uses `common.AutocompleteImages` even though positional arg is VM name; may be intentional reuse or a potential completion mismatch to verify.
  - Hidden `--host-version` can alter version logic; useful for advanced compatibility testing but increases misuse risk.

