# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/run/run_command.go

Source group: `group-035387-2982b2f44015`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/run/run_command.go`

### Purpose
Implements Ginkgo’s `run` CLI command and the end-to-end suite execution loop: discover suites, compile, run, repeat/until-fail behavior, cleanup, reporting, and process exit handling.

### Important Symbols / Configuration
- `BuildRunCommand()`: wires defaults (`SuiteConfig`, `ReporterConfig`, `CLIConfig`, `GoFlagsConfig`), builds flags, installs interrupt handling, and returns a `command.Command`.
- `SpecRunner`: runtime holder for configs, flag set, and interrupt handler.
- `(*SpecRunner).RunSpecs(args, additionalArgs)`: core orchestration logic.
- `orcMessage(iteration int)`: escalating “keep running” messages for long `--until-it-fails` sessions.
- Config-sensitive behavior:
- `cliConfig.RandomizeSuites`, `KeepGoing`, `Repeat`, `UntilItFails`, `ComputedNumCompilers()`
- `suiteConfig.Timeout`, `RandomSeed`
- reporter verbosity / `Succinct` auto-toggle for multi-suite runs
- exit code override for programmatic focus via `types.GINKGO_FOCUS_EXIT_CODE`

### Dependencies
- Internal Ginkgo orchestration:
- `internal.FindSuites`, `VerifyCLIAndFrameworkVersion`
- `internal.NewOrderedParallelCompiler` + `StartCompiling/Next/StopAndDrain`
- `internal.RunCompiledSuite`, `Cleanup`, `FinalizeProfilesAndReportsForSuites`, `FailedSuitesReport`
- CLI framework:
- `command.Command`, `Abort*` helpers
- Types/config/flags:
- `types.BuildRunCommandFlagSet`, `VetAndInitializeCLIAndGoConfig`
- Interrupts/output:
- `interrupt_handler.NewInterruptHandler`, `SwallowSigQuit`
- `formatter.ColorableStdOut`

### Integration Role
This file is the command-layer coordinator between user CLI input and lower-level Ginkgo internals. It does not implement compilation or test execution directly; it sequences those subsystems, applies policy (keep-going, timeout, retry loops), and determines final user-visible outcome and exit status.

### Risks / Edge Cases
- `suiteConfig.Timeout` is mutated to remaining time (`time.Until(endTime)`) per suite; behavior depends on cumulative runtime and may surprise when repeated runs occur.
- Random seed is regenerated each outer iteration unless `--seed` is set, reducing reproducibility in `Repeat`/`UntilItFails` flows.
- Flow control is heavily state-driven (`TestSuiteState...`), so incorrect state transitions in internals could skip/stop unexpectedly.
- Uses `command.Abort(...)` for termination paths; callers should expect process-style exits rather than ordinary returns.
- Interrupt handling stops/drains compiler pipeline mid-run; partial progress is expected.

### Study Notes
- Read this alongside:
- suite state definitions and transitions in `internal`
- ordered parallel compiler implementation
- `RunCompiledSuite` and report finalization paths
- For behavior analysis, trace in order: discovery/filtering -> compile loop -> per-suite run decisions -> repeat logic -> cleanup/finalize -> exit-code branch.

