# Research: sources/virtualization-containers/podman/pkg/domain/utils/secrets_filters.go

Source group: `group-034711-2ecd402546e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/domain/utils/scp.go`
- **Purpose:** Implements image transfer plumbing for `podman image scp` across local, remote, and remote-to-remote paths, including argument parsing, connection resolution, save/load execution, and optional tagging.
- **Important symbols/config:** `ExecuteTransfer`, `ExecPodman`, `LoadToRemote`, `SaveToRemote`, `ParseImageSCPArg`, `ValidateSCPArgs`, `GetServiceInformation`, `GetUserInfo`; uses `entities.*Scp*Options/Report`, `config.Default()` and `cfg.GetConnection(...)`, plus `opts.SSHMode`, `opts.SaveFormat`, `opts.ParentFlags`.
- **Dependencies:** OS/process APIs (`os`, `os/exec`, `os/user`), URL handling, Podman/common SSH helpers (`go.podman.io/common/pkg/ssh`), connection config (`go.podman.io/common/pkg/config`), Podman error constants (`define.ErrInvalidArg`), and image transport parser (`alltransports`).
- **Integration role:** Core domain utility layer between CLI-style SCP args and actual transfer execution; returns `ScpExecuteTransferReport` used by higher-level domain/ABI flows (notably local user-to-user path returns early for ABI handling).
- **Key risks/quirks:** `If source+dest local users` path is deferred upstream and not executed here; `allLocal` detection is string-based (`"@localhost::"`) and brittle; parsing load/save output by splitting spaces is fragile; `ExecPodman` detects `load` via substring over full command string; `ValidateImageName` returns `ref.Transport().Name()` on parse success (can be semantically surprising vs preserving image reference); remote cleanup failures are logged but non-fatal.
- **Study notes:** This file is orchestration-heavy with several execution branches; read `ExecuteTransfer` top-down as a state machine (parse -> resolve SSH info -> branch by `source.Remote`/`dest.Remote`/local-only).

## `sources/virtualization-containers/podman/pkg/domain/utils/scp_test.go`
- **Purpose:** Unit tests focused on `ValidateSCPArgs`.
- **Important symbols/config:** `TestValidateSCPArgs` table tests with `assert.Error`/`assert.NoError`.
- **Dependencies:** `testify/assert`, `entities.ScpTransferImageOptions`.
- **Integration role:** Guards basic argument-shape validation behavior for SCP transfer setup.
- **Key risks/quirks:** Coverage is narrow; does not assert side effects (`dest.Tag` reassignment), no checks for “both images empty” error path, and test names/descriptions are somewhat inconsistent with inputs.
- **Study notes:** Useful as a quick contract sketch for current validation leniency, but insufficient for behavioral confidence of transfer workflow.

## `sources/virtualization-containers/podman/pkg/domain/utils/secrets_filters.go`
- **Purpose:** Applies CLI/API filter map to secret objects by `name` or `id`.
- **Important symbols/config:** `IfPassesSecretsFilter(s secrets.Secret, filters map[string][]string)`.
- **Dependencies:** `go.podman.io/common/pkg/secrets`, regex matching helper `util.StringMatchRegexSlice`.
- **Integration role:** Shared filter predicate likely used by secret list/query paths in domain layer.
- **Key risks/quirks:** Filter aggregation is logically unsafe: `result` is overwritten each loop instead of AND-composed, and map iteration order is random, so multi-key filters can produce inconsistent/incorrect outcomes.
- **Study notes:** Candidate for fix: `result = result && ...` with early break on false; keep invalid filter key as hard error.

## `sources/virtualization-containers/podman/pkg/domain/utils/utils.go`
- **Purpose:** Small generic helpers for deep copy, filter encoding conversion, and annotation parsing.
- **Important symbols/config:** `DeepCopy` (json round-trip), `ToLibpodFilters(url.Values)->[]string`, `ToURLValues([]string)->url.Values`, `ParseAnnotations([]string)->map[string]string`.
- **Dependencies:** `json-iterator/go` compatibility config, `net/url`, `strings`.
- **Integration role:** Utility glue between URL-style filters and libpod string filter format; generic map parsing helper for annotation flags.
- **Key risks/quirks:** `ToLibpodFilters` only keeps first value per key (`v[0]`) and drops additional values; key iteration order is nondeterministic; `ToURLValues` silently accepts missing `=` and inserts empty value; `ParseAnnotations` overwrites duplicate keys without warning.
- **Study notes:** `DeepCopy` is simple and practical but type fidelity follows JSON semantics (not a structural clone for all Go types).

## `sources/virtualization-containers/podman/pkg/domain/utils/utils_test.go`
- **Purpose:** Tests filter conversion helpers and SCP arg parsing.
- **Important symbols/config:** `TestToLibpodFilters`, `TestToURLValues`, `TestParseSCPArgs`.
- **Dependencies:** `testify/assert`, `entities.ScpTransferImageOptions`, `net/url`.
- **Integration role:** Validates baseline contract of utility serialization/parsing functions used by domain operations.
- **Key risks/quirks:** Tests mostly happy-path; no assertions for malformed filter strings, multi-value URL params, duplicate annotation keys, or parse edge-cases beyond a few SCP patterns.
- **Study notes:** `TestParseSCPArgs` is useful for understanding expected local-vs-remote argument shapes (`user@localhost::`, `user@host::image`, plain image).

