# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id_unsupported.go

Source group: `group-034197-a5d96e320a24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/README.md`
- **Purpose:** Minimal package landing doc for `go.opentelemetry.io/otel/sdk/resource`.
- **Important symbols/config:** None beyond package badge link.
- **Dependencies:** `pkg.go.dev` badge URL only.
- **Integration role:** Signals this directory is vendored OTel resource SDK code.
- **Risks:** No operational logic; documentation is extremely sparse.
- **Study notes:** Real behavior is in Go files; this README is not authoritative for semantics.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/auto.go`
- **Purpose:** Core detector orchestration and error aggregation (`Detect`, internal `detect`).
- **Important symbols/config:** `ErrPartialResource`, `Detector` interface, `Detect(ctx, detectors...)`.
- **Dependencies:** `context`, `errors.Join`, `fmt`, local `Merge`, `ErrSchemaURLConflict`.
- **Integration role:** Central pipeline combining all detector outputs into one `Resource`.
- **Risks:** Non-partial detector errors skip merge for that detector; schema conflicts blank `schemaURL`; callers must inspect returned error even with non-nil resource.
- **Study notes:** Merge order is sequential and deterministic; later detectors can overwrite earlier keys.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/builtin.go`
- **Purpose:** Built-in detectors for SDK metadata, host name, default service name, and default service instance ID.
- **Important symbols/config:** `telemetrySDK`, `host`, `StringDetector`, `defaultServiceNameDetector`, `defaultServiceInstanceIDDetector`.
- **Dependencies:** `os`, `filepath`, `github.com/google/uuid`, `otel/sdk.Version`, semconv `v1.40.0`.
- **Integration role:** Supplies default identity attributes used by `Default()`/`WithService`.
- **Risks:** Service instance ID is random UUID per process lifetime; `os.Executable` fallback produces `unknown_service:go`; host name may fail.
- **Study notes:** `StringDetector` validates attribute value via `attribute.Valid()` before creating resource.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/config.go`
- **Purpose:** Option/config system for constructing resources via detectors.
- **Important symbols/config:** `config{detectors,schemaURL}`, `Option`, `With*` helpers (`WithEnv`, `WithHost`, `WithProcess`, etc.).
- **Dependencies:** Local detector types; `attribute.KeyValue`.
- **Integration role:** Builds detector list and schema configuration consumed by `resource.New`.
- **Risks:** `WithProcess` and `WithProcessCommandArgs` can leak sensitive CLI args; detector order affects override behavior.
- **Study notes:** `WithAttributes` is implemented as a detector (`detectAttributes`) and merges like others.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/container.go`
- **Purpose:** Detect container ID from Linux cgroup data.
- **Important symbols/config:** `cgroupPath=/proc/self/cgroup`, regex `cgroupContainerIDRe`, `cgroupContainerIDDetector`.
- **Dependencies:** `os`, `bufio.Scanner`, `regexp`, semconv container ID key.
- **Integration role:** Implements `WithContainer` / `WithContainerID`.
- **Risks:** Regex may miss newer runtime formats; comment notes ECS mismatch; scanner ignores scan errors.
- **Study notes:** Returns `Empty()` when no ID found (not error), enabling graceful non-container operation.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/doc.go`
- **Purpose:** Package-level documentation and API intent.
- **Important symbols/config:** Describes `Resource`, `Detector`, `OTEL_RESOURCE_ATTRIBUTES`.
- **Dependencies:** None runtime.
- **Integration role:** Clarifies stability boundary: API stable, detector attribute set may evolve.
- **Risks:** Users may over-assume detector output stability.
- **Study notes:** Good high-level orientation before reading implementation.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/env.go`
- **Purpose:** Environment-based resource detector.
- **Important symbols/config:** `OTEL_RESOURCE_ATTRIBUTES`, `OTEL_SERVICE_NAME`, `errMissingValue`.
- **Dependencies:** `os.Getenv`, `url.PathUnescape`, `otel.Handle`, semconv service name.
- **Integration role:** Parses env attrs, merges with explicit service name (service env var takes precedence).
- **Risks:** Malformed key/value pairs become partial-resource error; unescape failures logged and raw value retained.
- **Study notes:** Values are comma-split pairs; missing `=` entries are tracked as invalid and surfaced via wrapped partial error.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id.go`
- **Purpose:** Cross-platform host ID detection abstraction and Linux/BSD/Darwin readers.
- **Important symbols/config:** `hostIDProvider`, `platformHostIDReader`, `hostIDDetector`.
- **Dependencies:** `strings`, `errors`, semconv host ID key.
- **Integration role:** `WithHostID` path for `host.id` attribute generation.
- **Risks:** Source locations/commands are platform-specific and brittle; errors propagate directly.
- **Study notes:** Reader selection is done by build-tagged files assigning `platformHostIDReader`.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id_bsd.go`
- **Purpose:** BSD/Solaris build-tag wiring for host ID reader.
- **Important symbols/config:** `platformHostIDReader = &hostIDReaderBSD{...}`.
- **Dependencies:** Local `execCommand`, `readFile`.
- **Integration role:** Compile-time OS-specific binding.
- **Risks:** Depends on `/etc/hostid` or `/bin/kenv` availability.
- **Study notes:** No logic beyond dependency injection.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id_darwin.go`
- **Purpose:** Darwin build wiring for host ID reader.
- **Important symbols/config:** `platformHostIDReader = &hostIDReaderDarwin{...}`.
- **Dependencies:** Local `execCommand`.
- **Integration role:** Enables macOS-specific host ID detection path.
- **Risks:** Reliant on `ioreg` output format.
- **Study notes:** Thin glue file; behavior lives in `host_id.go`.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id_exec.go`
- **Purpose:** Shared command execution helper for OSes requiring shell commands.
- **Important symbols/config:** `execCommand(name, arg...)`.
- **Dependencies:** `os/exec`.
- **Integration role:** Used by BSD/Darwin readers.
- **Risks:** External command failures become detector failures.
- **Study notes:** Uses `cmd.Output()` only; no stderr parsing.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id_linux.go`
- **Purpose:** Linux build wiring for host ID reader.
- **Important symbols/config:** `platformHostIDReader = &hostIDReaderLinux{...}`.
- **Dependencies:** Local `readFile`.
- **Integration role:** Enables `/etc/machine-id` based host ID on Linux.
- **Risks:** Missing machine-id files cause detection error.
- **Study notes:** Minimal compile-time selector.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id_readfile.go`
- **Purpose:** Shared file-read helper for host ID readers on Unix-like targets.
- **Important symbols/config:** `readFile(filename)`.
- **Dependencies:** `os.ReadFile`.
- **Integration role:** Injected into platform readers for testability and reuse.
- **Risks:** Direct file access may fail under restricted environments.
- **Study notes:** Returns raw file content string; trimming happens in reader logic.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id_unsupported.go`
- **Purpose:** Fallback host ID behavior on unsupported OSes.
- **Important symbols/config:** `hostIDReaderUnsupported.read() -> "<unknown>"`.
- **Dependencies:** None.
- **Integration role:** Guarantees detector returns placeholder rather than failing on unsupported targets.
- **Risks:** Emits non-unique host ID (`<unknown>`) which can reduce telemetry cardinality quality.
- **Study notes:** Controlled via negative build-tag expression.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/host_id_windows.go`
- **Purpose:** Windows host ID detection using registry MachineGuid.
- **Important symbols/config:** Registry path `SOFTWARE\Microsoft\Cryptography`, value `MachineGuid`.
- **Dependencies:** `golang.org/x/sys/windows/registry`.
- **Integration role:** Windows implementation behind `hostIDDetector`.
- **Risks:** Registry permission or value absence causes detector error.
- **Study notes:** Uses 64-bit view (`WOW64_64KEY`) intentionally.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/os.go`
- **Purpose:** OS type and OS description detectors plus GOOS-to-semconv mapping.
- **Important symbols/config:** `osTypeDetector`, `osDescriptionDetector`, `mapRuntimeOSToSemconvOSType`.
- **Dependencies:** `runtimeOS()` provider from process layer, semconv OS keys.
- **Integration role:** Implements `WithOS`, `WithOSType`, `WithOSDescription`.
- **Risks:** Unknown GOOS values mapped to lowercase custom string, potentially outside known semconv enum.
- **Study notes:** Provider setters indicate test seams for mocking.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/os_release_darwin.go`
- **Purpose:** Parse macOS plist files to build release label string.
- **Important symbols/config:** `getPlistFile`, `parsePlistFile`, `buildOSRelease`.
- **Dependencies:** `encoding/xml`, macOS plist file paths.
- **Integration role:** Feeds `platformOSDescription()` on Darwin.
- **Risks:** Assumes aligned `<key>`/`<string>` arrays; malformed plist yields empty string fallback.
- **Study notes:** Requires `ProductName`, `ProductVersion`, and `ProductBuildVersion`.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/os_release_unix.go`
- **Purpose:** Parse `os-release` files and produce normalized OS release text.
- **Important symbols/config:** candidate files `/etc/os-release`, `/usr/lib/os-release`; `parse`, `unquote`, `unescape`, `buildOSRelease`.
- **Dependencies:** `bufio`, `strings`, `fmt`.
- **Integration role:** Supplements uname output on Unix in `platformOSDescription`.
- **Risks:** Silent ignore of malformed lines; scanner errors not surfaced.
- **Study notes:** Prefers `NAME + VERSION` (or `VERSION_ID`) over `PRETTY_NAME`.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/os_unix.go`
- **Purpose:** Unix OS description assembly via uname plus optional os-release text.
- **Important symbols/config:** `platformOSDescription`, `uname`, `getFirstAvailableFile`, injectable `unameProvider`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`.
- **Integration role:** Core Unix backend for `osDescriptionDetector`.
- **Risks:** Uname call failure propagates error; file probing may hide specific file errors.
- **Study notes:** Output modeled after `uname -snrvm`, with os-release prefix when available.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/os_unsupported.go`
- **Purpose:** Unsupported-OS fallback for OS description.
- **Important symbols/config:** `platformOSDescription() -> "<unknown>"`.
- **Dependencies:** None.
- **Integration role:** Ensures detector availability on unknown targets.
- **Risks:** Low-fidelity telemetry metadata on unsupported platforms.
- **Study notes:** Mirrors host-id unsupported strategy.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/os_windows.go`
- **Purpose:** Build Windows OS description from registry version keys.
- **Important symbols/config:** Reads `ProductName`, `DisplayVersion`, `ReleaseID`, version/build/UBR from `CurrentVersion` key.
- **Dependencies:** `golang.org/x/sys/windows/registry`, `strconv`, `fmt`.
- **Integration role:** Windows backend for `osDescriptionDetector`.
- **Risks:** Helper readers ignore registry read errors (defaulting empty/zero), potentially producing degraded but non-failing strings.
- **Study notes:** Format mimics `winver`-style output.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/process.go`
- **Purpose:** Process and runtime attribute detectors with injectable providers.
- **Important symbols/config:** detectors for PID, executable name/path, args, owner, runtime name/version/description.
- **Dependencies:** `os`, `os/user`, `runtime`, `filepath`, semconv process keys.
- **Integration role:** Powers `WithProcess*` options.
- **Risks:** `commandArgs()[0]` assumes non-empty args; command args may leak secrets; owner lookup can fail in container/minimal environments.
- **Study notes:** Runtime name normalizes Go gc compiler to `"go"`.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/resource/resource.go`
- **Purpose:** Main `Resource` type, creation, merge rules, defaults, equality/serialization helpers.
- **Important symbols/config:** `Resource{attrs,schemaURL}`, `New`, `NewWithAttributes`, `NewSchemaless`, `Merge`, `DefaultWithContext`, `ErrSchemaURLConflict`.
- **Dependencies:** `otel`, `attribute`, internal `sdk/internal/x` feature gate.
- **Integration role:** Backbone for all detectors/options; consumed by exporters/sdk pipeline.
- **Risks:** Schema URL conflicts return merged attrs with empty schema and error; callers may ignore error and use inconsistent semantics; global default cached once (`sync.Once`) so context only affects first call.
- **Study notes:** `nil` resource is treated as empty throughout; `Equal`/`Equivalent` should be used instead of `==` for semantic comparison.

