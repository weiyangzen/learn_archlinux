# Research: sources/virtualization-containers/podman/contrib/win-installer/build.ps1

Source group: `group-034612-1fff74cd5d00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/contrib/win-installer/.gitignore`
- **Purpose:** Keeps Windows installer build outputs and temporary working dirs out of git.
- **Important entries:** `artifacts/`, `fetch/`, `docs/`, `obj/`, `current/`, generated installers (`*.msi`, `podman-*setup.exe`, `engine.exe`), WiX intermediates (`*.wixobj`, `*.wixpdb`), logs, `shasums`.
- **Integration role:** Matches the workflow in `build.ps1` and `test.ps1`, which generate/copy these files during packaging and validation.
- **Risks:** `docs/` is ignored globally in this folder, so any intentionally edited local docs copy here will be untracked.
- **Study notes:** This file signals the expected local build lifecycle: fetch release -> expand/copy artifacts -> build MSI -> produce checksums/logs.

### `sources/virtualization-containers/podman/contrib/win-installer/build.ps1`
- **Purpose:** End-to-end MSI build pipeline for Podman on Windows, from release artifact acquisition to optional code signing and checksum append.
- **Important symbols/configuration:**
- `param(...)`: `Version` (validated semver with optional `v` prefix), `Architecture` (`amd64|arm64`), optional `LocalReleaseDirPath`, `RemoteReleaseRepoUrl`.
- Version normalization: `$Version = $Version.TrimStart('v')`.
- Requirement checks: `dotnet` presence and global `wix` tool availability.
- Working dirs lifecycle: delete/recreate `docs`, `artifacts`, `fetch`.
- Artifact sources: either GitHub release download (`podman-remote-release-windows_<arch>.zip`) + `shasums`, or local zip copy.
- Build constants: arch map `amd64 -> x64`, `arm64 -> arm64`; `dotnet build` with `DefineConstants="VERSION=$Version"`, `InstallerPlatform`, `OutputName`.
- Post-build: optional `SignItem`, optional SHA256 line append to `shasums`.
- **Dependencies:** PowerShell, .NET SDK, WiX (`dotnet tool`), `utils.ps1` helpers (`DownloadReleaseFile`, `SignItem`, `ExitOnError`), GitHub release layout conventions.
- **Integration role:** Primary producer of distributable `podman-<version>.msi`; prepares files consumed by install tests.
- **Risks:**
- `dotnet tool list --global wix` via `Invoke-Expression` is brittle and unusual for checking tool presence.
- Artifact copy uses recursive name search; unexpected duplicate filenames in zip could copy wrong file.
- Cleanup deletes local `docs/artifacts/fetch` unconditionally in script root.
- Signing depends on env vars and `AzureSignTool.exe`; partial env config silently disables signing.
- **Study notes:** Core behavior is deterministic if release naming is stable; most failure modes come from external tooling/version drift and release asset naming changes.

### `sources/virtualization-containers/podman/contrib/win-installer/test.ps1`
- **Purpose:** Scenario-driven integration test harness for installer/uninstaller behavior across scope (`user`/`machine`), provider (`wsl`/`hyperv`), update paths, and legacy migration.
- **Important symbols/configuration:**
- `scenario` switch controls targeted flows (`installation-*`, `update-*`, `all`, plus existence checks).
- Path models for machine/user/legacy: executable paths, config file paths, registry keys.
- Provider config file target: `99-podman-machine-provider.conf` under ProgramData/AppData.
- Execution primitives: `Install-Podman-Package`, `Uninstall-Podman-Package`, legacy bundle install/uninstall.
- Validation primitives: object existence/non-existence, config presence, provider content parsing.
- Update orchestrator: `Update-Podman-Package` with config mutation modes (`none`, `switch-provider`, `delete-config-file`).
- **Dependencies:** Windows + PowerShell, `msiexec`, admin rights for machine scope, `utils.ps1` (legacy installer retrieval), actual MSI/EXE artifacts/log paths.
- **Integration role:** Regression safety net for installer semantics and upgrade/uninstall behavior; codifies expected persistence rules for configuration.
- **Risks:**
- High environment coupling: writes real install locations/registry, so cleanup reliability matters.
- Some update scenarios are intentionally commented out, leaving gaps for “previous MSI -> current MSI”.
- Provider config parsing assumes fixed file format (`Skip 1 | ConvertFrom-StringData`).
- Uses `-shouldFail` for some upgrade paths; expected failure assumptions may become stale as installer behavior evolves.
- **Study notes:** Best read as executable specification of installer contract. The `all` scenario documents currently supported lifecycle paths and known unsupported ones (commented blocks).

### `sources/virtualization-containers/podman/contrib/win-installer/utils.ps1`
- **Purpose:** Shared utility layer for GitHub artifact retrieval, network download, exit handling, signing, and architecture normalization.
- **Important symbols/configuration:**
- `Get-Latest-Podman-Setup-From-GitHub` and `Get-Podman-Setup-From-GitHub`: query GitHub releases API, resolve legacy/new asset names, download EXE to script root.
- `DownloadReleaseFile`: wrapper around `Invoke-WebRequest`, optional hard-fail mode with special 404 exit code `2`.
- `ExitOnError`: process-level fail-fast on non-zero `$LASTEXITCODE`.
- `SignItem`: optional Azure Key Vault signing path gated by env vars (`APP_ID`, `TENANT_ID`, `CLIENT_SECRET`, `CERT_NAME`, plus `VAULT_ID` usage) and `AzureSignTool.exe`.
- `Get-Current-Architecture`: maps runtime arch to installer arch labels.
- PATH mutation at end pre-seeds likely tool locations.
- **Dependencies:** GitHub API availability/rate limits, PowerShell web cmdlets, AzureSignTool + Azure Key Vault credentials for signing.
- **Integration role:** Centralizes nontrivial external interactions used by both build and test scripts.
- **Risks:**
- In fallback asset search, `$newLatestTag` is set only when tag starts with `v`; otherwise second filename may use an unset variable.
- `SignItem` validates some env vars but not `VAULT_ID` before constructing Key Vault URL.
- Global PATH mutation may mask system/path issues and introduces machine-specific assumptions.
- **Study notes:** This file encodes backward compatibility logic for old/new installer asset names; that compatibility behavior is critical for legacy update tests.

