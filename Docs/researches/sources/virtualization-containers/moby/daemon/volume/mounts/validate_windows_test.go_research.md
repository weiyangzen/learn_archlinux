# Research: sources/virtualization-containers/moby/daemon/volume/mounts/validate_windows_test.go

Source group: `group-032668-de8e09596769`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/volume/mounts/fuzz_test.go`
- **Purpose:** Fuzzes Linux raw mount parsing for panic/crash resistance on arbitrary byte input.
- **Important symbols/config:** `FuzzParseLinux`, `NewLinuxParser`, injected `mockFiProvider` to avoid host-FS dependence.
- **Dependencies:** Go fuzzing (`testing.F`), `linuxParser.ParseMountRaw`.
- **Integration role:** Safety net for parser hardening; complements deterministic unit tests with malformed inputs.
- **Risks/study notes:** No semantic assertions (only “must not panic”); good for robustness, not correctness.

### `sources/virtualization-containers/moby/daemon/volume/mounts/lcow_parser.go`
- **Purpose:** Implements Linux-Containers-on-Windows parsing/validation by reusing Windows parser mechanics with Linux-like destination semantics.
- **Important symbols/config:** `NewLCOWParser`, `rxLCOWDestination`, `lcowSplitRawSpec`, `lcowValidators`, `ParseMountRaw`, `ParseMountSpec`.
- **Dependencies:** Embeds `windowsParser`; uses `mount` API types and `lazyregexp`.
- **Integration role:** Specialized parser path for LCOW, enforcing `/...` container targets and disallowing unsupported mount kinds.
- **Risks/study notes:** Explicitly blocks named pipes; root target (`/`) rejected; target regex lowercasing may hide case-sensitive intent in diagnostics.

### `sources/virtualization-containers/moby/daemon/volume/mounts/lcow_parser_test.go`
- **Purpose:** Validates LCOW raw/spec parsing success and failure behavior.
- **Important symbols/config:** `TestLCOWParseMountRaw`, `TestLCOWParseMountRawSplit`, large valid/invalid fixture sets, `mockFiProvider`.
- **Dependencies:** `gotest.tools` assertions, `cmpopts.IgnoreUnexported`.
- **Integration role:** Regression coverage for LCOW-specific path rules, reserved names, named-pipe rejection, mode handling.
- **Risks/study notes:** Captures a known inconsistency (`Mode == ""` vs explicit `rw`) via `FIXME`; error checks are substring-based and can tolerate message drift.

### `sources/virtualization-containers/moby/daemon/volume/mounts/linux_parser.go`
- **Purpose:** Core Linux mount parser/validator converting raw CLI-style specs and API `mount.Mount` into internal `MountPoint`.
- **Important symbols/config:** `validateMountConfigImpl`, `linuxValidMountMode`, propagation/label/consistency maps, `ParseMountRaw`, `parseMountSpec`, `ParseVolumesFrom`, `ConvertTmpfsOptions`.
- **Dependencies:** `mount` types, `volume.DefaultDriverName`, filesystem/path helpers (`path`, `filepath`), shared validation helpers.
- **Integration role:** Primary non-Windows implementation behind `NewParser()`; feeds runtime mount setup via normalized `MountPoint.Spec`.
- **Risks/study notes:**  
  - Validation toggle (`validateBindSourceExists`) differs by entrypoint (`ParseMountRaw` skips existence, `ParseMountSpec` enforces).  
  - Mode parser allows one token per class only; invalid combos fail early.  
  - `ValidateVolumeName` is currently no-op on Linux.  
  - Tmpfs option validation is intentionally narrow (`exec`/`noexec` only in this layer).

### `sources/virtualization-containers/moby/daemon/volume/mounts/linux_parser_test.go`
- **Purpose:** Broad Linux parser test suite for raw parsing, split behavior, config validation, fileinfo error passthrough, tmpfs option conversion.
- **Important symbols/config:** `TestLinuxParseMountRaw`, `TestLinuxParseMountRawSplit`, `TestLinuxValidateMounts`, `TestLinuxParseMountSpecBindWithFileinfoError`, `TestConvertTmpfsOptions`.
- **Dependencies:** temp dirs, runtime OS gating, `gotest.tools`, mock fileinfo error provider.
- **Integration role:** Guards behavior for bind/volume/image/tmpfs semantics and error quality.
- **Risks/study notes:** Explicitly documents historical bug where fileinfo errors were masked as “not found”; test protects that contract.

### `sources/virtualization-containers/moby/daemon/volume/mounts/mounts.go`
- **Purpose:** Runtime mountpoint lifecycle: state model (`MountPoint`) plus `Setup`, `Cleanup`, `LiveRestore`, `Path`.
- **Important symbols/config:** `MountPoint` fields (`Source`, `Destination`, `RW`, `Type`, `Spec`, `ID`, `active`, `safePaths`), `RWLayer` interface, `noCleanup`.
- **Dependencies:** volume driver interfaces, `safepath`, SELinux relabel (`label`), ID generation, ownership/chown helper, logging.
- **Integration role:** Bridges parsed mount configuration to actual filesystem mount/unmount and cleanup during container lifecycle.
- **Risks/study notes:**  
  - Active mount counter mismatch has explicit defensive logging (`m.active == 0` bug workaround).  
  - SafePath cleanup warnings indicate potential caller cleanup omissions.  
  - Bind source auto-creation is best-effort and intentionally tolerant of ENOTDIR edge case.

### `sources/virtualization-containers/moby/daemon/volume/mounts/parser.go`
- **Purpose:** Defines parser contract and OS-based parser selection.
- **Important symbols/config:** `Parser` interface; shared errors (`ErrVolumeTargetIsRoot`, `errAnonymousVolumeWithSubpath`, `errInvalidSubpath`); `rwModes`; `NewParser`.
- **Dependencies:** runtime GOOS, `mount` types.
- **Integration role:** Central abstraction point so callers can parse/validate mounts without OS-conditional logic.
- **Risks/study notes:** Interface breadth is high; parser implementations must stay behaviorally aligned across platforms where expected.

### `sources/virtualization-containers/moby/daemon/volume/mounts/parser_test.go`
- **Purpose:** Cross-parser sanity checks for `ParseMountSpec` normalization and expected `MountPoint` fields.
- **Important symbols/config:** `mockFiProvider`, `mockFiProviderWithError`, `TestParseMountSpec`.
- **Dependencies:** `NewParser()` (host-dependent), temp dir, `gotest.tools`.
- **Integration role:** Ensures base parser behavior and path cleanup are stable independent of caller-facing API.
- **Risks/study notes:** Since `NewParser()` is host-OS selected, coverage is partially environment-dependent.

### `sources/virtualization-containers/moby/daemon/volume/mounts/validate.go`
- **Purpose:** Shared validation error helpers and mount-option exclusivity checks.
- **Important symbols/config:** `errMountConfig`, `validateExclusiveOptions`, `errMissingField`, `errExtraField`, `errBindSourceDoesNotExist`.
- **Dependencies:** `mount` type schema, `pkg/errors`.
- **Integration role:** Common gate used by Linux/Windows validators for consistent error framing.
- **Risks/study notes:** Any mount API field additions require updating exclusivity checks to avoid silent acceptance.

### `sources/virtualization-containers/moby/daemon/volume/mounts/validate_test.go`
- **Purpose:** Verifies `ValidateMountConfig` behavior for common and OS-specific mount types/options.
- **Important symbols/config:** `TestValidateMount`, `TestValidateLCOWMount`, OS-gated image/LCOW cases.
- **Dependencies:** `NewParser`, `NewLCOWParser`, temp dir, runtime GOOS.
- **Integration role:** Contract tests for option exclusivity, required fields, unknown types, subpath handling.
- **Risks/study notes:** Assertion style checks `ErrorContains`, so exact phrasing can evolve while retaining semantics.

### `sources/virtualization-containers/moby/daemon/volume/mounts/validate_unix_test.go`
- **Purpose:** Unix test constants for shared validation tests.
- **Important symbols/config:** `testDestinationPath="/foo"`, `testSourcePath="/foo"`, `!windows` build tag.
- **Dependencies:** Build tags only.
- **Integration role:** Keeps platform-specific path literals out of shared test logic.
- **Risks/study notes:** Minimal; correctness depends on paired Windows variant staying synchronized conceptually.

### `sources/virtualization-containers/moby/daemon/volume/mounts/validate_windows_test.go`
- **Purpose:** Windows test constants for shared validation tests.
- **Important symbols/config:** `testDestinationPath`/`testSourcePath` as `c:\foo`.
- **Dependencies:** Windows build context.
- **Integration role:** Enables the same validation test body to run with Windows-compatible absolute paths.
- **Risks/study notes:** Tiny but important for avoiding false negatives from path-format mismatch.

### `sources/virtualization-containers/moby/daemon/volume/mounts/volume_copy.go`
- **Purpose:** Encodes volume copy-mode tokens and extraction from mode strings.
- **Important symbols/config:** `copyModes` currently only `"nocopy": false`, `getCopyMode`.
- **Dependencies:** `strings.SplitSeq`.
- **Integration role:** Used by Linux/Windows parsers to set `VolumeOptions.NoCopy`.
- **Risks/study notes:** Current surface is intentionally small; adding modes requires parser-mode validation alignment.

### `sources/virtualization-containers/moby/daemon/volume/mounts/volume_unix.go`
- **Purpose:** Unix implementation of resource containment check for mount destinations.
- **Important symbols/config:** `linuxParser.HasResource`, `filepath.Rel` + prefix guard against `..`.
- **Dependencies:** path/filepath utilities.
- **Integration role:** Security/authorization helper to determine whether an absolute path falls under a mount destination.
- **Risks/study notes:** Lexical path checks can miss symlink traversal semantics unless caller already resolved paths.

### `sources/virtualization-containers/moby/daemon/volume/mounts/volume_windows.go`
- **Purpose:** Windows build stub for `linuxParser.HasResource`.
- **Important symbols/config:** Always returns `false`.
- **Dependencies:** None.
- **Integration role:** Satisfies build/interface needs where Linux-specific containment logic is not applied.
- **Risks/study notes:** Any code relying on `HasResource` behavior must account for this hard-false on Windows builds.

### `sources/virtualization-containers/moby/daemon/volume/mounts/windows_parser.go`
- **Purpose:** Full Windows mount parser/validator for bind/volume/named-pipe forms.
- **Important symbols/config:** Regex grammar (`rxHostDir`, `rxName`, `rxPipe`, `rxDestination`, `rxMode`), `splitRawSpec`, `windowsDetectMountType`, `validateMountConfigReg`, `parseMount`.
- **Dependencies:** `lazyregexp`, `mount` API types, filesystem `os.Stat` via `fileInfoProvider`, shared validation/copy-mode helpers.
- **Integration role:** Primary parser on Windows; also base class reused by LCOW with altered target rules.
- **Risks/study notes:**  
  - `splitRawSpec` lowercases input for matching/capture normalization; fine for Windows paths but affects preserved casing.  
  - Named pipe validation is strict and rejects read-only flag.  
  - Bind source existence and directory checks are mandatory in config validation path.

### `sources/virtualization-containers/moby/daemon/volume/mounts/windows_parser_test.go`
- **Purpose:** Comprehensive Windows parser tests for valid specs, error cases, split-to-`MountPoint` mapping, and validation.
- **Important symbols/config:** `TestWindowsParseMountRaw`, `TestWindowsParseMountRawSplit`, `TestWindowsValidateMounts`, fileinfo-error passthrough test.
- **Dependencies:** `mockFiProvider`, `gotest.tools`, cmp options.
- **Integration role:** Regression coverage for reserved names, long paths (`\\?\`), named pipes, mode parsing, and field normalization.
- **Risks/study notes:** Includes many edge forms (mixed separators, casing) that document intended compatibility envelope.

