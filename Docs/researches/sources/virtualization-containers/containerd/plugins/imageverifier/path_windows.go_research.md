# Research: sources/virtualization-containers/containerd/plugins/imageverifier/path_windows.go

Source group: `group-028571-3aa4e0ddf386`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/imageverifier/path_unix.go`

**Purpose**
- Defines the Unix-side default binary directory for the image verifier plugin.

**Important symbols / configuration**
- `defaultPath = "/opt/containerd/image-verifier/bin"`
- Build constraint `//go:build !windows` ensures this value is used on non-Windows targets.

**Dependencies**
- No imports; pure constant-like package variable.

**Integration role**
- Supplies `defaultPath` consumed by `defaultConfig()` in `plugin.go` to initialize `bindir.Config.BinDir`.

**Risks / caveats**
- Hardcoded absolute path may not match distro/container layouts unless overridden in runtime config.
- If directory is missing or not readable/executable, verifier discovery will fail downstream.

**Study notes**
- This file is part of OS-specific config split; behavior is selected at compile time via build tags.


## `sources/virtualization-containers/containerd/plugins/imageverifier/path_windows.go`

**Purpose**
- Defines the Windows-side default verifier binary directory.

**Important symbols / configuration**
- `defaultPath = filepath.Join(defaults.DefaultRootDir, "opt", "image-verifier", "bin")`

**Dependencies**
- `path/filepath` for OS-correct path joining.
- `github.com/containerd/containerd/v2/defaults` for `DefaultRootDir`.

**Integration role**
- Provides Windows-specific `defaultPath` used by `plugin.go` default config, aligning plugin binaries under containerd’s root hierarchy.

**Risks / caveats**
- Depends on `defaults.DefaultRootDir`; changes there alter verifier lookup location.
- If service account permissions or filesystem policy block this path, verifier execution may fail.

**Study notes**
- Unlike Unix hardcoding, this path is anchored to containerd defaults, improving environment coupling consistency on Windows.


## `sources/virtualization-containers/containerd/plugins/imageverifier/plugin.go`

**Purpose**
- Registers the image verifier plugin implementation (`bindir`) and defines default runtime configuration.

**Important symbols / configuration**
- `init()` registers `plugin.Registration` with:
  - `Type: plugins.ImageVerifierPlugin`
  - `ID: "bindir"`
  - `Config: defaultConfig()`
  - `InitFn`: casts config to `*bindir.Config` and returns `bindir.NewImageVerifier(cfg)`
- `defaultConfig()` sets:
  - `BinDir: defaultPath` (from OS-specific files)
  - `MaxVerifiers: 10`
  - `PerVerifierTimeout: 10s` via `tomlext.FromStdTime(...)`

**Dependencies**
- Internal/config: `internal/tomlext`
- Verifier impl/config: `pkg/imageverifier/bindir`
- Plugin framework: `plugins`, `plugin`, `plugin/registry`
- `time` for timeout default.

**Integration role**
- Entry point wiring between containerd plugin registry and the `bindir` verifier backend.
- Establishes baseline operational limits (parallel verifiers and timeout), which affect security checks and throughput.

**Risks / caveats**
- `InitFn` uses direct type assertion `ic.Config.(*bindir.Config)`; incompatible config type would panic.
- Default timeout (`10s`) may be too short for heavy verification workflows; too long could stall image operations.
- `MaxVerifiers` is fixed default; high/low values can impact resource pressure or verification latency.

**Study notes**
- This package is mostly bootstrap/config glue; core verification logic is delegated to `pkg/imageverifier/bindir`.

