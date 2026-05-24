# Research: sources/virtualization-containers/buildah/vendor/github.com/docker/docker-credential-helpers/credentials/credentials.go

Source group: `group-027683-5784f8cb3368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/docker-credential-helpers/credentials/credentials.go`

- **Purpose**: Core command/IO layer for Docker credential helpers: parses action (`store/get/erase/list/version`), reads stdin protocol payloads, calls a `Helper` backend, and writes stdout responses.
- **Important symbols/configuration**:
  - `type Action` + constants: protocol subcommands.
  - `type Credentials {ServerURL, Username, Secret}`: exchange object for store/get.
  - `(*Credentials).isValid()`: requires non-empty `ServerURL` and `Username`.
  - `CredsLabel` / `SetCredsLabel`: global label string for backends that support tagged entries.
  - `Serve(helper)`: CLI entrypoint using `os.Args`, stdin/stdout, and process exit codes.
  - `HandleCommand(...)`: dispatch function used by CLI or tests/integration code.
  - `Store/Get/Erase/List`: protocol handlers.
  - `PrintVersion`: prints `Name (Package) Version`.
- **Dependencies**: only Go stdlib (`bufio`, `bytes`, `encoding/json`, `fmt`, `io`, `os`, `strings`) plus package-local `Helper`, errors, and version vars.
- **Integration role**: Acts as stable shim between Docker/Buildah credential-helper protocol and platform-specific helper implementations (keychain/libsecret/wincred/etc.) behind the `Helper` interface.
- **Risks / caveats**:
  - Uses `bufio.Scanner` with default token size; very large stdin payloads can fail (`token too long`).
  - Input assembly strips line boundaries (concatenates scanned lines); fine for expected protocol, but implicit behavior.
  - `CredsLabel` is mutable global state (possible test interference / race if changed concurrently).
  - `Serve` exits process directly, so embedding requires `HandleCommand` instead.
- **Study notes**:
  - Protocol expectations: `store` consumes JSON `Credentials`; `get/erase` consume plain server URL; `get/list` emit JSON.
  - Error text is printed to stdout (not stderr) here, matching helper ecosystem conventions.

---

### `sources/virtualization-containers/buildah/vendor/github.com/docker/docker-credential-helpers/credentials/error.go`

- **Purpose**: Defines canonical error types/messages so credential helpers and callers (Docker/clients) can reliably classify failures.
- **Important symbols/configuration**:
  - Canonical messages:
    - `"credentials not found in native keychain"`
    - `"no credentials server URL"`
    - `"no credentials username"`
  - Typed errors: `errCredentialsNotFound`, `errCredentialsMissingServerURL`, `errCredentialsMissingUsername`.
  - Constructors: `NewErrCredentialsNotFound`, `NewErrCredentialsMissingServerURL`, `NewErrCredentialsMissingUsername`.
  - Classifiers:
    - typed: `IsErrCredentialsNotFound`, `IsCredentialsMissingServerURL`, `IsCredentialsMissingUsername`
    - message-based: `IsErrCredentialsNotFoundMessage`, etc.
  - Marker methods `NotFound()` / `InvalidParameter()` align with Docker `errdefs` interfaces.
- **Dependencies**: Go stdlib `errors`, `strings`; comments reference Docker `errdefs` contracts.
- **Integration role**: Provides both in-process (`errors.As`) and cross-process (string message) compatibility for helper failures returned over stdout/stderr boundaries.
- **Risks / caveats**:
  - Message-based checks are brittle if downstream tools alter wording/localization.
  - Distinct typed errors are unexported; callers must use helper predicates, not type assertions.
- **Study notes**:
  - This package intentionally standardizes exact text to preserve compatibility with external credential-helper invocations.

---

### `sources/virtualization-containers/buildah/vendor/github.com/docker/docker-credential-helpers/credentials/helper.go`

- **Purpose**: Defines backend contract for credential stores.
- **Important symbols/configuration**:
  - `type Helper interface` with `Add`, `Delete`, `Get`, `List`.
  - `Get` returns `(username, secret, error)`.
  - `List` returns `map[serverURL]username`.
- **Dependencies**: package-local `Credentials` type only.
- **Integration role**: Abstraction boundary that lets command layer (`credentials.go`) stay backend-agnostic while concrete helpers implement OS-specific persistence.
- **Risks / caveats**:
  - Interface has no context/cancellation support (`context.Context` absent).
  - `List` map schema is implicit contract; mismatched expectations in implementers can break consumers.
- **Study notes**:
  - This is the key seam for testing: mock `Helper` to unit-test command parsing/validation behavior.

---

### `sources/virtualization-containers/buildah/vendor/github.com/docker/docker-credential-helpers/credentials/version.go`

- **Purpose**: Build metadata variables used for version reporting.
- **Important symbols/configuration**:
  - `Name`, `Package`, `Version`, `Revision` with defaults.
  - Comments indicate linker-time injection (typically `-ldflags -X`).
- **Dependencies**: none.
- **Integration role**: Supplies `PrintVersion` output in CLI protocol (`version` action and `--version`/`-v` in `Serve`).
- **Risks / caveats**:
  - If ldflags are not set, output may be generic/empty (`Name=""`, `Version=v0.0.0+unknown`), reducing traceability.
- **Study notes**:
  - Check build scripts/packaging pipeline to confirm these vars are populated for reproducible provenance.

