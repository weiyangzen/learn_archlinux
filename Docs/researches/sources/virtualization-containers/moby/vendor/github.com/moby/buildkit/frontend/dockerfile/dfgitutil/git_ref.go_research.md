# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dfgitutil/git_ref.go

Source group: `group-033579-d2a6ad52adc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dfgitutil/git_ref.go`

### Purpose
Parses and normalizes Dockerfile git context references into a structured `GitRef`, including legacy forms, fragment/query options, and safety validation. Also converts refs back into simplified fragment-style URLs.

### Important symbols and configuration
- `type GitRef`
  - Core fields: `Remote`, `ShortName`, `Ref`, `Checksum`, `SubDir`.
  - Behavior flags/options: `IndistinguishableFromLocal` (deprecated legacy `github.com/...`), `UnencryptedTCP` (`git://`/`http://`), `KeepGitDir`, `Submodules`, `MTime`, `FetchByCommit`.
- `ParseGitRef(ref string) (*GitRef, bool, error)`
  - Rejects relative local-like refs starting with `./` or `../`.
  - Special-cases `github.com/...` into HTTPS and marks deprecated ambiguity.
  - Uses `gitutil.ParseURL`/`FromURL`; enforces `.git` suffix for HTTP(S) URLs.
  - Extracts fragment-derived `Ref`/`SubDir` and query-derived options via `loadQuery`.
  - Returns parsed object, “is git-like” bool, and error.
- `(*GitRef).loadQuery(query url.Values) error`
  - Supports query keys: `ref`, `tag`, `branch`, `subdir`, `checksum|commit`, `keep-git-dir`, `submodules`, `mtime`, `fetch-by-commit`.
  - Enforces single-value semantics and conflict checks (`ref` vs `tag`/`branch`, `subdir` conflicts).
  - Normalizes `tag` to `refs/tags/...`, `branch` to `refs/heads/...`.
  - Boolean flags accept bare key as `true`.
- `FragmentFormat(remote string, withSubdir bool) (string, bool)`
  - Re-emits canonical fragment form: `remote#ref:subdir` (optional parts).

### Dependencies
- Standard lib: `net/url`, `path`, `strconv`, `strings`.
- External:
  - `github.com/moby/buildkit/util/gitutil` for protocol/URL parsing and options extraction.
  - `github.com/containerd/errdefs` for invalid argument classification.
  - `github.com/pkg/errors` for wrapped/conflict errors.

### Integration role
This is a frontend normalization layer for Dockerfile git sources in BuildKit. It translates user-facing git context syntax into validated internal fields consumed by later fetch/checkout logic and policy handling (submodules, `.git` retention, mtime mode, commit-based fetch).

### Risks and edge cases
- Legacy `github.com/...` handling is intentionally ambiguous vs local paths; accepted only for compatibility.
- HTTP(S) requires `.git` suffix; non-suffixed repo URLs are rejected even if otherwise resolvable.
- Query parsing is strict: unknown keys, empty non-boolean values, or multi-values fail hard.
- `fetch-by-commit` can alter trust/verification flow (skips ref-vs-remote comparison by design).
- `mtime` only allows `checkout` or `commit`; unexpected values break parsing.

### Study notes
- Distinguish three ref sources and precedence/conflict behavior:
  1. Fragment (`#ref:subdir`) from `gitutil` options,
  2. Query (`ref/tag/branch/subdir/...`),
  3. Post-processing normalization (`refs/tags/*`, `refs/heads/*`).
- The second return value from `ParseGitRef` indicates “git-ref parse path engaged” even when query validation fails (`true` with error after `loadQuery`).
- `ShortName` derives from trailing path segment after `.git` trim; useful for checkout directory naming conventions.

