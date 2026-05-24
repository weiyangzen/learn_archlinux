# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/git_cli_helpers.go

Source group: `group-033665-11978ed810cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/git_cli.go`

- **Purpose**
  - Core Git command runner wrapper (`GitCLI`) that centralizes process setup, environment isolation, SSH behavior, streaming, and retry/fallback logic for problematic remote fetch scenarios.

- **Important symbols / configuration**
  - `GitCLI` fields: binary override (`git`), executor injection (`exec`), base args (`args`), working context (`dir`, `workTree`, `gitDir`), SSH options (`sshAuthSock`, `sshKnownHosts`), host config toggle (`hostGitConfig`), per-command stream hook (`streams`).
  - Option pattern: `WithGitBinary`, `WithExec`, `WithArgs`, `WithDir`, `WithWorkTree`, `WithGitDir`, `WithSSHAuthSock`, `WithSSHKnownHosts`, `WithHostGitConfig`, `WithStreams`.
  - `Run(ctx, args...)`:
    - Forces `-c protocol.file.allow=user` to restrict filesystem-submodule abuse.
    - Sets deterministic env (`LC_ALL=C`, `GIT_TERMINAL_PROMPT=0`), SSH command hardening (`-F /dev/null`, optional known_hosts).
    - Default isolation from host git config (`GIT_CONFIG_NOSYSTEM=1`, `HOME=/dev/null`, `GIT_CONFIG_GLOBAL=/dev/null`), with opt-in host config passthrough.
    - Preserves proxy env vars and optional `SSH_AUTH_SOCK`.
    - Retries by stripping unsupported fetch options on specific stderr signatures:
      - `argsNoDepth` for shallow/depth failures.
      - `argsNoCommitRefspec` for “not our ref” / “unadvertised object”.

- **Dependencies**
  - Stdlib: `os/exec`, `context`, `bytes`, `io`, `os`, `strings`, `slices`.
  - External: `github.com/pkg/errors`.
  - Internal coupling: `IsCommitSHA` from `git_commit.go`.

- **Integration role**
  - Acts as the execution boundary between BuildKit git-source logic and the system git CLI; enables consistent behavior across daemon/client contexts and remote transports.

- **Risks**
  - Retry logic is string-match based on stderr text; brittle across git versions/localization (partially mitigated by `LC_ALL=C`).
  - `argsNoDepth` only removes exact `"--depth=1"` (not `--depth 1` or other depths).
  - `argsNoCommitRefspec` assumes `fetch` and commit refspec is last arg.
  - Stream callback close/flush semantics rely on caller-provided writers being safe to close.

- **Study notes**
  - Pay attention to the security posture: protocol restriction + config isolation are deliberate defaults.
  - Executor injection path (`cli.exec`) avoids `CommandContext` cancellation pitfalls with git helper subprocesses.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/git_cli_helpers.go`

- **Purpose**
  - Small helpers around `GitCLI` path resolution and output normalization.

- **Important symbols / configuration**
  - `Dir()`: effective working dir (`dir` first, else `workTree`).
  - `WorkTree(ctx)`: returns configured `workTree` or resolves via `git rev-parse --show-toplevel`.
  - `GitDir(ctx)`: returns configured `gitDir` or infers `<worktree>/.git`.
  - `clean(dt, err)`: trims output to first line, strips single quotes, normalizes error newline.

- **Dependencies**
  - Stdlib: `context`, `filepath`, `strings`.
  - External: `github.com/pkg/errors`.
  - Internal: uses `cli.Run`.

- **Integration role**
  - Convenience layer so callers can operate with partial configuration and still resolve canonical repo paths.

- **Risks**
  - `GitDir` inference to `<worktree>/.git` may be wrong for worktrees/submodules/bare or redirected gitdir layouts.
  - `clean` dropping everything after first newline can hide multi-line outputs/errors.

- **Study notes**
  - This helper assumes “standard repo layout” unless explicit `WithGitDir`/`WithWorkTree` overrides are used.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/git_commit.go`

- **Purpose**
  - Lightweight validator for commit-hash-like strings.

- **Important symbols / configuration**
  - `IsCommitSHA(str string) bool`:
    - Accepts length `40` (SHA-1) or `64` (SHA-256).
    - Accepts only lowercase hex (`0-9`, `a-f`).

- **Dependencies**
  - None beyond language primitives.

- **Integration role**
  - Used by fetch-arg fallback logic to detect commit refspecs (`argsNoCommitRefspec`).

- **Risks**
  - Rejects uppercase hex; accepts any hex of valid length regardless of actual object existence/type.
  - Tied to current hash-length expectations (only 40/64).

- **Study notes**
  - This is syntactic validation, not repository object validation.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/git_url.go`

- **Purpose**
  - Parse and normalize git remotes across standard URL and SCP-style SSH syntaxes, while extracting BuildKit-specific ref/subdir metadata.

- **Important symbols / configuration**
  - Protocol constants: `http`, `https`, `ssh`, `git`.
  - Errors: `ErrUnknownProtocol`, `ErrInvalidProtocol`.
  - `GitURL` model: `Scheme`, `Host`, `Path`, `User`, `Query`, `Opts`, `Remote`.
  - `GitURLOpts`: `Ref`, `Subdir` from fragment (`ref:subdir`).
  - `parseOpts(fragment)`:
    - Splits on first `:`.
    - Normalizes subdir via `path.Join("/", subdir)` then trims leading `/`.
  - `ParseURL(remote)`:
    - Validates explicit protocol via regex + allowlist.
    - Falls back to `sshutil.ParseSCPStyleURL`.
  - `IsGitTransport(remote)` checks whether input is supported git transport (explicit or implicit SSH).
  - `FromURL` / `fromSCPStyleURL` strip fragment/query from `Remote` while preserving parsed metadata in fields.

- **Dependencies**
  - Stdlib: `net/url`, `path`, `regexp`, `strings`.
  - External/internal: `github.com/moby/buildkit/util/sshutil`, `github.com/pkg/errors`.

- **Integration role**
  - Canonical URL parsing front-end for git source resolution; separates transport remote from BuildKit metadata (`ref`, `subdir`) for downstream clone/fetch logic.

- **Risks**
  - Protocol regex accepts alnum-only schemes; nonstandard scheme chars are excluded.
  - `Subdir` normalization may silently reshape odd path fragments.
  - Unsupported protocols hard-fail even if git itself might handle them via helpers.

- **Study notes**
  - Key distinction: `Remote` is intentionally metadata-free, while `Opts`/`Query` carry BuildKit-specific selection details.

