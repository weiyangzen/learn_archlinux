# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/progress_reporter_manager.go

Source group: `group-035390-fa1711ba0688`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [around_node.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/around_node.go)
- **Purpose:** Flattens inherited `AroundNodes` from container nesting into each executable node in each `Spec`.
- **Important symbols/config:** `ComputeAroundNodes`, `currentNestingLevel`, `nestingLevelIndices`, `types.AroundNodes.Append`.
- **Dependencies:** `Spec/Specs/Nodes` from `internal`, `types.AroundNodes`.
- **Integration role:** Runs in suite startup (`Suite.Run`) after focus filtering; ensures runtime has correct around-wrapper chain per node.
- **Risks:** Relies on correct `NestingLevel` ordering in `spec.Nodes`; malformed ordering would mis-slice inherited around stack.
- **Study notes:** Container nodes extend inherited stack; non-container nodes receive `inherited + local` around decorators.

### [counter.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/counter.go)
- **Purpose:** Provides a local sequential index generator.
- **Important symbols/config:** `MakeIncrementingIndexCounter` closure with `idx := -1`.
- **Dependencies:** None.
- **Integration role:** Used for serial group iteration and serial-spec phase switching in `Suite.runSpecs`.
- **Risks:** Not thread-safe by itself; parallel mode replaces it with distributed client counter.
- **Study notes:** Always returns `(int, nil)`; error path is only from parallel client variant.

### [failer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/failer.go)
- **Purpose:** Thread-safe sink for first failure/panic/skip/abort outcome within node execution.
- **Important symbols/config:** `Failer` (`lock`, `state`, `failure`), methods `Panic`, `Fail`, `Skip`, `AbortSuite`, `Drain`.
- **Dependencies:** `sync.Mutex`, `types.SpecState`, `types.Failure`.
- **Integration role:** Used by node runner goroutine; `Drain` transfers outcome back to `runNode` loop.
- **Risks:** First-write-wins semantics intentionally discard later failures unless handled as additional failures elsewhere.
- **Study notes:** `Drain` resets to passed/empty for reuse between node invocations.

### [focus.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/focus.go)
- **Purpose:** Applies nested focus normalization and final skip decision pipeline.
- **Important symbols/config:** `ApplyNestedFocusPolicyToTree`, `ApplyFocusToSpecs`, `SkipCheck`, `suiteConfig` filters (`focus/skip regex`, label, semver, file filters).
- **Dependencies:** `regexp`, `strings`, `types` parsers and filter funcs.
- **Integration role:** Core pre-run filtering stage in `Suite.Run`.
- **Risks:** Uses `MustCompile` for regex (invalid regex panics); parser errors from label/semver/file filters are ignored (`_`), so bad filters may silently degrade.
- **Study notes:** Filter order is meaningful: pending/programmatic focus -> label/semver -> file -> regex.

### [group.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/group.go)
- **Purpose:** Executes one ordered execution group of specs with run-once semantics and retry/repeat logic.
- **Important symbols/config:** `runOncePair`, `runOncePairsForSpec`, `group.run`, `attemptSpec`, `evaluateSkipStatus`, `isLastSpecWithPair`.
- **Dependencies:** `Suite` internals, `types` node/state enums, time.
- **Integration role:** Encapsulates high-complexity lifecycle for ordered containers, `BeforeAll/AfterAll`, `OncePerOrdered`, retries, cleanup ordering.
- **Risks:** Cleanup/run-once decision matrix is intricate; regression risk is high around retries + ordered + cleanup-generated nodes.
- **Study notes:** `continueOnFailure` only from first ordered container marker; `runOnceTracker` persists outcomes across specs in group.

### [node.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/node.go)
- **Purpose:** Defines node model, decorator parsing/validation, function signature extraction, node collections utilities.
- **Important symbols/config:** `Node` struct, decorator marker types/constants (`Focus`, `Ordered`, etc.), `NewNode`, `NewCleanupNode`, `extractBodyFunction`, `Nodes` methods, transformer hooks (`AddTreeConstructionNodeArgsTransformer`).
- **Dependencies:** `context`, `reflect`, `slices/sort`, `sync`, `time`, `types`.
- **Integration role:** Foundation of DSL-to-runtime conversion; almost every scheduler/filter/report path depends on node metadata.
- **Risks:** Heavy reflection paths are error-prone; global node ID counter is shared mutable state; many validation branches can change behavior subtly.
- **Study notes:** `UnrollInterfaceSlice` recursively flattens args except typed label/semver slices; component semver constraints are validated and merged.

### [ordering.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/ordering.go)
- **Purpose:** Deterministic sort + randomized grouping of specs, with ordered-container and serial constraints.
- **Important symbols/config:** `SortableSpecs.Less`, `OrderSpecs`, random seed, `RandomizeAllSpecs`, priority sort (`SpecPriority`).
- **Dependencies:** `math/rand`, `sort`, `types.SuiteConfig`.
- **Integration role:** Produces execution plan consumed by `Suite.runSpecs`.
- **Risks:** Ordering correctness depends on stable assumptions about node IDs and code locations; group priority + randomization interactions can be non-obvious.
- **Study notes:** Serial groups are split only in parallel mode; ordered containers preserved as atomic execution groups.

### [output_interceptor.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/output_interceptor.go)
- **Purpose:** Generic output capture engine for stdout/stderr with pause/resume and bailout on hanging pipe close.
- **Important symbols/config:** `OutputInterceptor` interface, `genericOutputInterceptor`, `BAILOUT_TIME`, `BAILOUT_MESSAGE`, `startPipeFactory`.
- **Dependencies:** `os`, `io`, `bytes`, `time`.
- **Integration role:** Around each node/spec run to capture stdout/stderr into reports.
- **Risks:** On leaked external process FDs, uses emergency bailout and intentionally leaks goroutine/FD until process exit.
- **Study notes:** Capture can forward to alternate writer (parallel client stream) and still buffer locally.

### [output_interceptor_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/output_interceptor_unix.go)
- **Purpose:** Unix implementation using `dup/dup2` on FD 1/2.
- **Important symbols/config:** `dupSyscallOutputInterceptorImpl`, `FD_CLOEXEC` setup.
- **Dependencies:** `golang.org/x/sys/unix`, `os`.
- **Integration role:** Default `NewOutputInterceptor()` on Unix-like targets.
- **Risks:** Ignores syscall errors in several paths; interception correctness depends on low-level FD behavior.
- **Study notes:** Clone FDs live suite-wide for performance; restores stdout/stderr by duplicating clone FDs back to 1/2.

### [output_interceptor_wasm.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/output_interceptor_wasm.go)
- **Purpose:** WASM fallback.
- **Important symbols/config:** `NewOutputInterceptor` returns `NoopOutputInterceptor`.
- **Dependencies:** None.
- **Integration role:** Disables capture where global FD interception is not viable.
- **Risks:** No stdout/stderr capture in reports on wasm.
- **Study notes:** Minimal compatibility shim.

### [output_interceptor_win.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/output_interceptor_win.go)
- **Purpose:** Windows selection layer.
- **Important symbols/config:** `NewOutputInterceptor` -> `NewOSGlobalReassigningOutputInterceptor`.
- **Dependencies:** Generic interceptor from shared file.
- **Integration role:** Uses `os.Stdout/os.Stderr` reassignment strategy instead of `dup2`.
- **Risks:** Global reassignment is process-wide and can be fragile with concurrent logging.
- **Study notes:** Keeps platform-specific logic very small.

### [progress_report.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/progress_report.go)
- **Purpose:** Builds rich progress reports from current spec state + goroutine stack snapshots + optional source excerpts.
- **Important symbols/config:** `RegisterForProgressSignal`, `NewProgressReport`, `extractRunningGoroutines`, `fetchSource`, `_SOURCE_CACHE`.
- **Dependencies:** `runtime.Stack`, `os/signal`, file I/O, `types` progress/goroutine models.
- **Integration role:** Used on interrupts/timeouts/manual signals and poll-based progress emission.
- **Risks:** Stack parsing is format-sensitive; global source cache is unsynchronized; reading source files may fail silently (empty snippets).
- **Study notes:** Highlights goroutine frames by “packages of interest” inferred from current spec/node/step locations.

### [progress_report_bsd.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/progress_report_bsd.go)
- **Purpose:** BSD-like signal configuration.
- **Important symbols/config:** `PROGRESS_SIGNALS = [SIGINFO, SIGUSR1]`.
- **Dependencies:** `syscall`, `os.Signal`.
- **Integration role:** Controls which OS signals trigger progress handler registration.
- **Risks:** Platform signal availability differences.
- **Study notes:** Includes SIGINFO convenience where supported.

### [progress_report_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/progress_report_unix.go)
- **Purpose:** Linux/Solaris signal config.
- **Important symbols/config:** `PROGRESS_SIGNALS = [SIGUSR1]`.
- **Dependencies:** `syscall`, `os.Signal`.
- **Integration role:** Signal trigger list for `RegisterForProgressSignal`.
- **Risks:** Single-signal behavior may differ from BSD expectations.
- **Study notes:** Minimal target-specific constant file.

### [progress_report_wasm.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/progress_report_wasm.go)
- **Purpose:** WASM signal config shim.
- **Important symbols/config:** sets `PROGRESS_SIGNALS` to `SIGUSR1`.
- **Dependencies:** `syscall`, `os`.
- **Integration role:** Keeps API shape consistent across builds.
- **Risks:** Practical signal delivery on wasm environments may be unavailable.
- **Study notes:** Build-time compatibility, not guaranteed runtime semantics.

### [progress_report_win.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/progress_report_win.go)
- **Purpose:** Windows signal config.
- **Important symbols/config:** `PROGRESS_SIGNALS = []`.
- **Dependencies:** `os`.
- **Integration role:** Disables signal-triggered progress reports on Windows.
- **Risks:** No OS-signal path; progress relies on other triggers (timeouts/interrupt handling).
- **Study notes:** Explicitly empty list avoids unsupported signal registration.

### [progress_reporter_manager.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/progress_reporter_manager.go)
- **Purpose:** Manages user-attached progress reporter callbacks.
- **Important symbols/config:** `AttachProgressReporter` (returns detach func), `QueryProgressReporters` with context cancellation and panic recovery.
- **Dependencies:** `sync`, `sort`, `context`, `strings`, `Failer`.
- **Integration role:** Invoked by `Suite.generateProgressReport` from both suite-level and spec-context reporters.
- **Risks:** Reporters run in goroutines and can block until `ctx.Done`; panic marks spec failure via `Failer.Panic`.
- **Study notes:** Reporters are queried in stable registration order (sorted keys).

### [report_entry.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/report_entry.go)
- **Purpose:** Constructs typed report entries with optional metadata overrides.
- **Important symbols/config:** `NewReportEntry`, default visibility `Always`, value wrapping via `types.WrapEntryValue`.
- **Dependencies:** `time`, `types`.
- **Integration role:** Feeds `Suite.AddReportEntry` and reporter output/timeline.
- **Risks:** Multiple non-metadata value args are rejected (`TooManyReportEntryValues`).
- **Study notes:** Supports explicit time/location override for advanced emitters.

### [spec.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/spec.go)
- **Purpose:** Lightweight spec model and helper queries.
- **Important symbols/config:** `Spec{Nodes, Skip}`, `SubjectID`, `Text`, retry/timeouts accessors, `Specs` helpers.
- **Dependencies:** `strings`, `time`, `types`.
- **Integration role:** Core unit passed through focus/order/group execution.
- **Risks:** `SubjectID` assumes presence of `It` node; malformed specs would return zero node ID.
- **Study notes:** `FlakeAttempts`/`MustPassRepeatedly` precedence comes from last positive value in node chain.

### [spec_context.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/spec_context.go)
- **Purpose:** Implements Ginkgo’s enriched execution context with report/progress hooks.
- **Important symbols/config:** `SpecContext` interface, `NewSpecContext`, `wrapContextChain`, `GINKGO_SPEC_CONTEXT` key.
- **Dependencies:** `context`, `reflect`, `types`, `ProgressReporterManager`.
- **Integration role:** Passed into node bodies and around-node chains; used for cancellation and progress attachments.
- **Risks:** Uses string context key (intentional tradeoff); `wrapContextChain` returns nil for non-derived contexts and causes around-node failure path.
- **Study notes:** Cancellation is manually controlled (not `WithDeadline`) to capture progress before cancel.

### [suite.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/suite.go)
- **Purpose:** Central orchestrator for tree build, filtering, ordering, execution, reporting, interrupts, timeouts, and parallel coordination.
- **Important symbols/config:** `Suite` struct, phases (`PhaseBuildTopLevel/Tree/Run`), `Run`, `PushNode`, `runSpecs`, `runNode`, `runSuiteNode`, `generateProgressReport`, `selectiveLock`.
- **Dependencies:** internal modules (`interrupt_handler`, `parallel_support`), reporters, `types`, context/time/sync.
- **Integration role:** Primary runtime engine connecting all internal subsystems.
- **Risks:** Very high complexity in `runNode` state machine (timeout/interrupt/grace/progress); many shared mutable fields require lock discipline.
- **Study notes:** `selectiveLock` is intentionally scoped to fields used concurrently (progress/current-report APIs), not full suite serialization.

### [tree.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/tree.go)
- **Purpose:** Represents constructed DSL tree and expands it into executable flat `Specs`.
- **Important symbols/config:** `TreeNode`, `AppendChild`, `AncestorNodeChain`, `GenerateSpecsFromTreeRoot`.
- **Dependencies:** `types` node-type masks.
- **Integration role:** Bridge between declaration-time nesting and run-time spec lists with setup/teardown node inclusion.
- **Risks:** Correctness depends on ordering and nesting-level assignment during traversal.
- **Study notes:** Traversal composes each spec as `left setup nodes + leaf/container node + right teardown nodes`.

### [writer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/writer.go)
- **Purpose:** Thread-safe buffered writer with optional live streaming, indentation, and tee outputs.
- **Important symbols/config:** `WriterMode`, `Writer`, `Write`, `Truncate`, `TeeTo`, `GinkgoLogrFunc`.
- **Dependencies:** `bytes`, `io`, `sync`, `fmt`, `logr/funcr`.
- **Integration role:** Captures GinkgoWriter output per spec; integrated with report timeline and output interception.
- **Risks:** Tee writer errors are ignored; streaming indentation logic is line-splitting and could produce subtle formatting differences.
- **Study notes:** `Bytes()` returns a copy to avoid exposing mutable buffer storage.

