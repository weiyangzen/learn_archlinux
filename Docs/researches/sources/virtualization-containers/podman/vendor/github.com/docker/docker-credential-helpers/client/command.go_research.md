# Research: sources/virtualization-containers/podman/vendor/github.com/docker/docker-credential-helpers/client/command.go

Source group: `group-035227-c271cd0d0e15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/docker/docker-credential-helpers/client/client.go`

- **Purpose**: High-level client wrapper around external Docker credential-helper binaries (`store/get/erase/list`) with protocol-specific stdin/stdout handling and error normalization.
- **Important symbols/config**
  - `isValidCredsMessage(msg string) error`: maps known helper text errors to typed `credentials` errors (`missing server URL`, `missing username`).
  - `Store(program, creds)`: JSON-encodes `credentials.Credentials` to stdin of helper action `store`.
  - `Get(program, serverURL)`: sends raw `serverURL` to helper action `get`, decodes returned JSON into `Credentials`, and forces `ServerURL` from request.
  - `Erase(program, serverURL)`: sends raw `serverURL` to action `erase`.
  - `List(program)`: action `list`, decodes JSON `map[string]string` (server => username); writes `"unused"` to stdin per helper protocol expectations.
- **Dependencies**
  - Standard lib: `bytes`, `encoding/json`, `fmt`, `strings`.
  - External: `github.com/docker/docker-credential-helpers/credentials` for action constants, message classifiers, and typed errors.
  - Runtime dependency on `ProgramFunc` abstraction from `command.go`.
- **Integration role**
  - Core adapter layer between Podman-vendored Docker helper protocol and calling code.
  - Converts protocol I/O into Go return values and provides consistent error messages for upstream auth flows.
- **Risks / edge cases**
  - Error strings include helper `out`; if helpers emit sensitive data, logs could leak it.
  - Message-to-error mapping depends on exact helper output text; upstream wording changes can break classification.
  - JSON decoding is permissive; malformed/partial helper output surfaces as decode errors without additional context.
  - `Get` only special-cases “not found”; other semantic helper errors rely on text matching.
- **Study notes**
  - This file defines protocol semantics more than business logic; good place to understand helper contract quickly.
  - For behavior validation, test with fake `Program` implementations returning controlled stdout/stderr/error combinations.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/docker/docker-credential-helpers/client/command.go`

- **Purpose**: Process-execution adapter implementing `Program` so client code can run credential-helper binaries uniformly.
- **Important symbols/config**
  - `Program` interface: `Output() ([]byte,error)` and `Input(io.Reader)`.
  - `ProgramFunc`: factory signature `func(args ...string) Program`.
  - `NewShellProgramFunc(command)`: creates helper runner with default env.
  - `NewShellProgramFuncWithEnv(command, env)`: creates helper runner with extra env injection.
  - `createProgramCmdRedirectErr(...)`: builds `exec.Cmd`, sets `ec.Stderr = os.Stderr`, applies env overrides, returns `*Shell`.
  - `Shell`: concrete `Program` over `*exec.Cmd`.
- **Dependencies**
  - Standard lib: `io`, `os`, `os/exec`.
  - Consumed by `client.go` methods (`Store/Get/Erase/List`).
- **Integration role**
  - Isolates OS process details from protocol logic; enables testing/mocking by swapping `ProgramFunc`.
  - Bridges vendored credential client to actual helper executables (`docker-credential-*` style tools).
- **Risks / edge cases**
  - stderr is not captured in returned output (goes directly to parent stderr), so upstream errors may be split across channels and hard to correlate.
  - Env map iteration is unordered; harmless for most vars but can matter if duplicate keys or order-sensitive debugging.
  - Command path validity and executable permissions are deferred to runtime; failures surface only when `Output()` executes.
- **Study notes**
  - `Program` abstraction is the key seam for unit tests and alternative execution strategies.
  - If extending diagnostics, this file is where to add stderr capture or structured process error metadata.

