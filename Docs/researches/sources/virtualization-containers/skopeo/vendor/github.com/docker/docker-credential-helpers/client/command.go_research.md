# Research: sources/virtualization-containers/skopeo/vendor/github.com/docker/docker-credential-helpers/client/command.go

Source group: `group-037293-b34288b3265e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/docker-credential-helpers/client/client.go`

**Purpose**
Thin client wrapper around Docker credential-helper subprocesses (`store/get/erase/list`) with standardized I/O encoding and error normalization.

**Important symbols / behavior**
- `isValidCredsMessage(msg string) error`
  - Maps helper output text to structured credential errors:
  - `ErrCredentialsMissingServerURL`
  - `ErrCredentialsMissingUsername`
- `Store(program, creds)`
  - JSON-encodes `credentials.Credentials` to stdin of helper action `store`.
  - On command failure, rewrites error if helper output matches known missing-field messages.
- `Get(program, serverURL)`
  - Sends raw `serverURL` on stdin to action `get`.
  - Special-cases “not found” output to `ErrCredentialsNotFound`.
  - Decodes helper JSON output into `Credentials`, force-setting `ServerURL` from input.
- `Erase(program, serverURL)`
  - Sends `serverURL` to `erase`; same error normalization path.
- `List(program)`
  - Sends `"unused"` to `list` (protocol quirk of helper interface).
  - Decodes JSON map (`server -> username` style payload expected).

**Dependencies**
- Stdlib: `bytes`, `encoding/json`, `fmt`, `strings`.
- External: `github.com/docker/docker-credential-helpers/credentials` for action constants and typed error detection/constructors.
- Indirectly depends on `ProgramFunc`/`Program` abstraction from `command.go`.

**Integration role**
- Sits between Skopeo/vendor caller logic and OS-specific credential helper binaries.
- Provides protocol compliance (stdin/out formats) and converts text stderr/stdout helper failures into semantic Go errors for upstream handling.

**Risks / edge cases**
- Error detection is string-message based; brittle to helper message wording changes/localization.
- Wrapped errors include helper output; could leak sensitive context if helper prints secrets (usually unlikely but possible).
- `createProgramCmdRedirectErr` redirects stderr to process stderr, while these functions inspect stdout on failure; helpers that emit errors only on stderr may reduce diagnosability.
- `List`’s `"unused"` input is implicit contract knowledge; easy to miss in reimplementations/tests.

**Study notes**
- Review `credentials` package message matchers to understand exact error taxonomy.
- Verify helper protocol docs: expected stdin payload per action and JSON response schemas.
- Check upstream callers for reliance on typed errors (`ErrCredentialsNotFound` vs generic wrapped errors).

---

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/docker-credential-helpers/client/command.go`

**Purpose**
Defines process-execution abstraction (`Program`) and shell-backed implementation used by client operations to call credential-helper binaries.

**Important symbols / configuration**
- `type Program interface { Output() ([]byte,error); Input(io.Reader) }`
  - Minimal contract enabling mocking/testing and alternate executors.
- `type ProgramFunc func(args ...string) Program`
  - Factory for action-scoped subprocess objects.
- `NewShellProgramFunc(command string)`
  - Builds `ProgramFunc` with no extra env.
- `NewShellProgramFuncWithEnv(command string, env *map[string]string)`
  - Adds environment overrides/injections.
- `createProgramCmdRedirectErr(...)`
  - `exec.Command(command, args...)`
  - If env provided, appends `k=v` entries using `ec.Environ()`.
  - Redirects child `stderr` to parent `os.Stderr`.
  - Returns `*Shell`.
- `type Shell struct { cmd *exec.Cmd }`
  - `Output()` delegates to `cmd.Output()`.
  - `Input()` assigns `cmd.Stdin`.

**Dependencies**
- Stdlib only: `io`, `os`, `os/exec`.
- Consumed by `client.go` as the execution backend.

**Integration role**
- Provides concrete command runner for vendored Docker credential-helper protocol.
- Enables dependency injection: production uses shell runner; tests can supply fake `ProgramFunc`.

**Risks / edge cases**
- Env handling calls `ec.Environ()` inside loop; may duplicate/reset base env repeatedly and is inefficient.
- `env` typed as `*map[string]string` adds nil/pointer complexity without strong benefit.
- Stderr is not captured in returned `Output()` bytes; upstream error parsing is mostly stdout-based.
- No context/timeouts; helper hangs can block callers.

**Study notes**
- Compare with modern `exec.Cmd` patterns using context (`exec.CommandContext`) for cancellation.
- Validate whether helper binaries emit machine-readable errors on stdout or stderr in practice; this affects robustness of `client.go` parsing.


