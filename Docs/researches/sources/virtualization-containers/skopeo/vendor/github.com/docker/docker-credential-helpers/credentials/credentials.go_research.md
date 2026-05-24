# Research: sources/virtualization-containers/skopeo/vendor/github.com/docker/docker-credential-helpers/credentials/credentials.go

Source group: `group-037294-eb7399c96940`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/docker/docker-credential-helpers/credentials/credentials.go`

- **Purpose**: CLI-facing command dispatcher and I/O glue for credential helper actions (`store/get/erase/list/version`), plus shared credential data model and minimal validation.
- **Important symbols/configuration**:
  - `type Action = string` with constants `ActionStore`, `ActionGet`, `ActionErase`, `ActionList`, `ActionVersion`.
  - `type Credentials { ServerURL, Username, Secret }`.
  - `(*Credentials).isValid()` enforces non-empty `ServerURL` and `Username` (not `Secret`).
  - Global `CredsLabel` default `"Docker Credentials"` and `SetCredsLabel()` setter.
  - `Serve(helper)` uses `os.Args`, `os.Stdin`, `os.Stdout`, exits process on error/success paths.
  - `HandleCommand(...)` is the non-exiting command router.
- **Dependencies**:
  - Standard library only (`bufio`, `bytes`, `encoding/json`, `fmt`, `io`, `os`, `strings`).
  - Depends on package-local `Helper` interface and custom errors from `error.go`.
  - Uses link-time metadata (`Name`, `Package`, `Version`) from `version.go`.
- **Integration role**:
  - Core boundary between Docker/helper subprocess protocol and backend credential-store implementation (`helper.Add/Get/Delete/List`).
  - Encodes/decodes wire format (JSON for `store` input and `get/list` output).
- **Risks / edge cases**:
  - Uses `bufio.Scanner` for stdin; scanner token size limit can fail on very large inputs.
  - Reads scanner lines and concatenates without reinserting newlines; fine for expected single-line URL / compact JSON but could alter unusual multiline payloads.
  - `Serve` prints errors to `stdout` (not `stderr`), which may complicate strict stream handling.
  - `isValid()` does not require `Secret`; empty secret accepted by contract.
  - Global mutable `CredsLabel` is process-wide state (potential race if mutated concurrently).
- **Study notes**:
  - `Serve` is CLI entrypoint convenience; `HandleCommand` is better for testing/integration.
  - Error semantics are intentionally standardized via constructors/checkers in `error.go`.
  - `PrintVersion` includes `Name`, `Package`, `Version`; values may be empty/default if linker flags are not set.

### `sources/virtualization-containers/skopeo/vendor/github.com/docker/docker-credential-helpers/credentials/error.go`

- **Purpose**: Defines canonical credential-helper error types/messages and helper predicates for both typed errors and string-matched external process output.
- **Important symbols/configuration**:
  - Canonical messages:
    - `"credentials not found in native keychain"`
    - `"no credentials server URL"`
    - `"no credentials username"`
  - Typed errors: `errCredentialsNotFound`, `errCredentialsMissingServerURL`, `errCredentialsMissingUsername`.
  - Marker methods for Docker-style semantic interfaces:
    - `NotFound()` on `errCredentialsNotFound`
    - `InvalidParameter()` on missing-URL/username errors
  - Constructors: `NewErrCredentialsNotFound`, `NewErrCredentialsMissingServerURL`, `NewErrCredentialsMissingUsername`.
  - Predicates:
    - Typed checks via `errors.As(...)`
    - Message checks via exact `strings.TrimSpace(...) == constant`.
- **Dependencies**:
  - Standard library `errors`, `strings`.
  - No compile-time import of `errdefs`; relies on interface-by-method-name compatibility.
- **Integration role**:
  - Normalizes behavior across different helper backends and subprocess boundaries, so callers (Docker or wrappers) can classify failures consistently.
- **Risks / edge cases**:
  - Message-based checks are brittle if wording changes or localization occurs.
  - Typed checks only work when errors are preserved/wrapped; subprocess text path must fall back to message checks.
- **Study notes**:
  - This file is the contract backbone for “not found” vs “invalid input” semantics.
  - Marker-method pattern is Go duck typing for cross-package error classification.

### `sources/virtualization-containers/skopeo/vendor/github.com/docker/docker-credential-helpers/credentials/helper.go`

- **Purpose**: Declares the storage backend interface helpers must implement.
- **Important symbols/configuration**:
  - `type Helper interface` with:
    - `Add(*Credentials) error`
    - `Delete(serverURL string) error`
    - `Get(serverURL string) (username, secret string, err error)`
    - `List() (map[string]string, error)` (`serverURL -> username`)
- **Dependencies**:
  - Depends on local `Credentials` type only.
- **Integration role**:
  - Abstraction layer that decouples protocol/CLI handling (`credentials.go`) from OS-specific secret storage implementations.
- **Risks / edge cases**:
  - Interface does not define concurrency guarantees; backend implementations must document/thread-safe behavior themselves.
  - `List` map key/value semantics are implicit; misuse possible without convention awareness.
- **Study notes**:
  - Minimal interface keeps platform adapters small and test doubles straightforward.

### `sources/virtualization-containers/skopeo/vendor/github.com/docker/docker-credential-helpers/credentials/version.go`

- **Purpose**: Holds build/link-time metadata variables for helper identity and version reporting.
- **Important symbols/configuration**:
  - `Name` default `""` (set via linker).
  - `Package` default `"github.com/docker/docker-credential-helpers"`.
  - `Version` default `"v0.0.0+unknown"` (set via linker).
  - `Revision` default `""` (set via linker).
- **Dependencies**:
  - No imports; consumed by `PrintVersion()` and usage text.
- **Integration role**:
  - Enables reproducible version output in CLI (`version` action, `--version` flag) and packaging diagnostics.
- **Risks / edge cases**:
  - If linker flags are omitted, metadata may be blank/default, reducing observability/troubleshooting quality.
- **Study notes**:
  - `Revision` exists but is not printed in `PrintVersion()` here; downstream tooling may still read it directly.

