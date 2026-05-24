# Research: sources/virtualization-containers/moby/integration-cli/cli/build/build.go

Source group: `group-032699-df7500c2e70d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration-cli/cli/build/build.go`

### Purpose
Utility helpers for integration CLI build tests. The file provides small option-style functions that mutate `*icmd.Cmd` for different build input modes (stdin/context path/fake context), build flags, and environment setup, plus cleanup callbacks for temporary resources.

### Important symbols / configuration
- `WithStdinContext(io.ReadCloser)`: appends `"-"` as build context arg and wires `cmd.Stdin`; returns cleanup that closes the reader.
- `WithDockerfile(string)`: also appends `"-"` and uses Dockerfile text as stdin (`strings.NewReader`).
- `WithBuildkit(bool)`: sets `DOCKER_BUILDKIT=1|0` in `cmd.Env` (initializing from `os.Environ()` when nil).
- `WithoutCache(*icmd.Cmd)`: adds `--no-cache`.
- `WithContextPath(string)`: sets explicit build context path argument.
- `WithExternalBuildContext(*fakecontext.Fake)`: points command dir to fake context dir and uses `"."` as context arg.
- `WithBuildContext(testing.TB, ...func(*fakecontext.Fake) error)`: constructs a fake context (`fakecontext.New`) and returns command mutator + cleanup.
- `WithFile(name, content)`: passthrough to `fakecontext.WithFile`.
- `closeBuildContext`: shared close helper; fails test via `t.Fatal` on close error.

### Dependencies
- Standard library: `io`, `os`, `strings`, `testing`.
- Internal test helper: `github.com/moby/moby/v2/internal/testutil/fakecontext`.
- Command wrapper: `gotest.tools/v3/icmd`.

### Integration role
Acts as a composable “command operator” layer for integration tests around `docker build`-like CLI invocations. It standardizes how tests provide context, set BuildKit behavior, and manage temporary build context lifecycle.

### Risks / caveats
- `WithStdinContext` explicitly ignores `closer.Close()` error (marked FIXME).
- Many helpers append positional args; misuse/order mistakes in calling code could produce invalid command layouts.
- `WithBuildkit` appends env var without deduplication; preexisting `DOCKER_BUILDKIT` may result in multiple entries.
- `WithBuildContext` eagerly creates fake context before returned mutator is used; unnecessary allocation if mutator never applied.

### Study notes
- Pattern used: `func(*icmd.Cmd) func()` (mutate command + optional teardown hook).  
- `"-"` consistently represents stdin as build context/Dockerfile source.  
- Fake context helpers (`WithBuildContext`, `WithExternalBuildContext`, `WithFile`) are central for deterministic test filesystem setup.

