# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/auth/auth.go

Source group: `group-037461-d634ddba80b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/auth/auth.go`

**Purpose**
- Implements shared container-registry auth flows for CLI tools: login, logout, auth-file path resolution, credential-key parsing, and default-registry fallback.
- Bridges user CLI input and `containers/image` credential storage/auth validation APIs.

**Important symbols / configuration**
- `ErrNewCredentialsInvalid`: typed error wrapper for invalid new credentials (`docker.ErrUnauthorizedForCredentials`), enabling callers to distinguish auth failure vs other errors.
- `GetDefaultAuthFile()`: derives read-path from `REGISTRY_AUTH_FILE` or `DOCKER_CONFIG/config.json`; intentionally may return empty string.
- `systemContextWithOptions(...)`: central merge point for `authfile`, `compat-auth-file`, `cert-dir`, env vars, and `types.SystemContext` fields:
  - `AuthFilePath`
  - `DockerCompatAuthFilePath`
  - `DockerCertPath`
- `Login(...)`:
  - Validates target registry/key (including optional repository-scoped credentials).
  - Supports `--get-login`, `--password-stdin`, interactive prompts, optional no-write-back.
  - Validates credentials via `docker.CheckAuth`, writes via `config.SetCredentials`.
- `Logout(...)`:
  - Supports `--all` and per-registry removal.
  - Uses `config.RemoveAuthentication` / `RemoveAllAuthentication`.
  - Detects “docker-managed but not tool-managed” credential case and prints guidance.
- `parseCredentialsKey(...)` + `replaceURLByHostPort(...)`: normalize and validate keys; rejects tag/digest for repository mode.
- `defaultRegistryWhenUnspecified(...)`: first unqualified-search registry from `registries.conf`.

**Dependencies**
- Podman/common + containers/image stack:
  - `go.podman.io/image/v5/docker`, `.../docker/reference`, `.../pkg/docker/config`, `.../pkg/sysregistriesv2`, `.../types`
- Local/system helpers:
  - `go.podman.io/common/pkg/password`
  - `go.podman.io/storage/pkg/fileutils`, `.../homedir`
- CLI/logging/runtime:
  - `logrus`, `bufio`, `context`, `os`, `filepath`, `strings`, `net/url`

**Integration role**
- Acts as reusable auth business logic for multiple container tools (skopeo/buildah/podman-style CLIs), while `cli.go` exposes flag wiring.
- Encapsulates subtle compatibility behavior between containers-auth JSON and Docker-compatible config JSON.

**Risks / edge cases**
- Documented format mismatch risk: writing to `~/.docker/config.json` through non-Docker-compatible path can corrupt/lose unrelated Docker config semantics.
- Env-var precedence is intentionally inconsistent with default-path fallback behavior (`REGISTRY_AUTH_FILE` vs `DOCKER_CONFIG`), easy to misinterpret.
- Password prompt reads from `os.Stdin` FD (`passwd.Read`) even though username input uses `opts.Stdin`; nonstandard stdin wiring may behave unexpectedly.
- `--password-stdin` concatenates all scanned lines; no delimiter preservation.
- Mixed stdout usage: one path uses `fmt.Printf` directly instead of `opts.Stdout`.
- Shallow copy of `SystemContext` may still share referenced internals.

**Study notes**
- Keep `GetDefaultAuthFile()` and `systemContextWithOptions()` logic synchronized (explicitly required by comments).
- For repository-scoped auth behavior, focus on `AcceptRepositories` and `reference.ParseNormalizedNamed` validation choices.
- For test design, prioritize matrix of:
  - env var combinations
  - authfile vs compat-auth-file exclusivity
  - unspecified registry behavior
  - docker-vs-tool logout mismatch path

---

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/auth/cli.go`

**Purpose**
- Defines CLI option structs and standard `pflag` flag sets/completions for login/logout commands that call the logic in `auth.go`.

**Important symbols / configuration**
- `LoginOptions`:
  - User-facing flags: `AuthFile`, `DockerCompatAuthFile`, `CertDir`, `Password`, `Username`, `StdinPassword`, `GetLoginSet`, `Verbose`.
  - Behavioral toggles for caller/framework: `AcceptRepositories`, `AcceptUnspecifiedRegistry`, `NoWriteBack`, plus `Stdin`/`Stdout`.
- `LogoutOptions`:
  - Flags: `AuthFile`, `DockerCompatAuthFile`, `All`.
  - Behavioral toggles: `AcceptRepositories`, `AcceptUnspecifiedRegistry`, `Stdout`.
- `GetLoginFlags(...)`, `GetLogoutFlags(...)`: authoritative flag definitions and help text.
- `GetLoginFlagsCompletions()`, `GetLogoutFlagsCompletions()`: shell completion behavior (notably disables completion for password/username values).

**Dependencies**
- `github.com/spf13/pflag` for flag parsing.
- `go.podman.io/common/pkg/completion` for completion metadata.
- `io` for stdin/stdout abstraction.

**Integration role**
- Thin CLI adapter layer: isolates command-line plumbing from auth logic.
- Enables consistent UX and reusable flag contracts across tools embedding this package.

**Risks / edge cases**
- Comment typo (`*types.SystemContest`) may confuse readers; actual type in logic is `*types.SystemContext`.
- `--get-login` flag name is legacy/deprecated in some ecosystems; compatibility intent should be verified by callers.
- Security posture depends on caller handling for `Password` flag (visible in process args/history); package also supports safer `--password-stdin`.

**Study notes**
- Treat this file as schema/contract for command wrappers; behavior is implemented in `auth.go`.
- When adding options, update both flag definitions and completion maps to avoid drift.

