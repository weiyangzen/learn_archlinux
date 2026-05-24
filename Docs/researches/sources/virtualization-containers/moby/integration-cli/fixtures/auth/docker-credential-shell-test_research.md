# Research: sources/virtualization-containers/moby/integration-cli/fixtures/auth/docker-credential-shell-test

Source group: `group-032702-c437f01c4522`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration-cli/fixtures/auth/docker-credential-shell-test`

**Purpose**
- Bash fixture implementing a minimal Docker credential helper protocol for integration tests.
- Supports subcommands `store`, `get`, `erase`, `list` via `$1`, with request data from `stdin`.
- Persists mock credentials in temp files under `$TEMP`, keyed by SHA-1 of server URL/input.

**Important symbols / configuration**
- `set -e`: exits on command failure, making test behavior strict.
- `listFile=shell_test_list.json`: tracks server→username mapping for `list`.
- Environment dependency: `$TEMP` must be set and writable.
- Storage format:
  - Per-server credential file: `$TEMP/$serverHash` containing JSON `{"Username":"...","Secret":"..."}`.
  - Global list file: `$TEMP/shell_test_list.json`.

**Dependencies**
- External tools: `jq`, `sha1sum`, `awk`, standard POSIX utilities (`rm`, shell redirection/cat).
- Input/output contract aligns with Docker credential helper semantics:
  - `store` reads JSON object with `ServerURL`, `Username`, `Secret`.
  - `get`/`erase` read raw server string from stdin.
  - `list` outputs JSON object map.

**Integration role**
- Acts as a deterministic fake native keychain helper in Moby integration CLI auth tests.
- Enables testing Docker credential-store interactions without OS keychain dependencies.
- Exercises helper lifecycle paths: create, retrieve, delete, enumerate.

**Risks / edge cases**
- Assumes `$TEMP` exists; missing/unset variable can break or write to unexpected paths.
- No file locking; concurrent test runs could race on list/credential files.
- Uses SHA-1 for filename hashing (fine for fixture use, not security-sensitive storage).
- `jq` command interpolation includes raw server/user strings; unusual characters may cause JSON filter parsing issues in extreme cases.
- `erase` assumes list file exists (`list=$(< $TEMP/$listFile)`); can fail if called before `store`.

**Study notes**
- Good reference for the wire contract expected by Docker credential helpers.
- Behavior on missing credential in `get` is explicit: prints `"credentials not found in native keychain"` and exits `1`.
- `list` returns `{}` when no state exists, matching helper expectations for empty stores.

