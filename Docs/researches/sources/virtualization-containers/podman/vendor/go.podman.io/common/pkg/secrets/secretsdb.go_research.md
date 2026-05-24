# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/secretsdb.go

Source group: `group-035641-7cf8ae3b9bd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/secrets.go`

- **Purpose**
  - Defines the public secret-management API (`SecretsManager`) for creating, listing, resolving, reading, and deleting secrets.
  - Separates metadata handling (DB file) from payload handling (pluggable `SecretsDriver` backends).

- **Important symbols / configuration**
  - `maxSecretSize = 512000` and `secretIDLength = 25` enforce payload and ID constraints.
  - `SecretsManager` fields: `secretsDBPath`, `lockfile`, in-memory `db` cache.
  - `Secret` metadata model includes `Driver` and `DriverOptions`, enabling backend-specific retrieval.
  - `StoreOptions` controls replace semantics and conflict handling (`Replace`, `IgnoreIfExists`).
  - `getDriver()` dispatches to `file`, `pass`, `shell`; `file` requires `opts["path"]`.
  - Name validation: `validateSecretName()` rejects empty, >253 chars, and `,/=\0`.

- **Dependencies**
  - Internal packages: `define`, `filedriver`, `passdriver`, `shelldriver`.
  - Storage utils: `lockfile` (process coordination), `stringid` (ID generation).
  - Go stdlib for maps/slices/time/filesystem.

- **Integration role**
  - This is the orchestration layer: applies policy/validation/locking, then calls:
    - driver methods for payload bytes,
    - `secretsdb.go` methods for metadata persistence.
  - Supports lookup by name/full ID/partial ID, which higher Podman layers can use as CLI/API UX.

- **Risks / edge cases**
  - `Store(... Replace=true)` is not atomic: old secret can be deleted before new payload/metadata are fully written.
  - IDs come from `GenerateNonCryptoID()` then truncated; collisions are checked, but entropy and predictability are non-cryptographic.
  - Locking is local to this manager path; cross-process correctness depends on all writers using the same lock file.
  - Driver option validation is minimal beyond backend constructor behavior.

- **Study notes**
  - Trace call flow: `Store()` → `getDriver()` / `driver.Store()` → `s.store()`.
  - Check backend-specific expectations in `filedriver`, `passdriver`, `shelldriver` (path safety, command execution, key storage semantics).


### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/secretsdb.go`

- **Purpose**
  - Implements JSON-backed metadata persistence and in-memory caching for secrets (`db`).
  - Resolves secret identifiers (name, full ID, partial ID), and performs CRUD on metadata maps.

- **Important symbols / configuration**
  - `db` maps:
    - `Secrets[id] -> Secret`,
    - `NameToID[name] -> id`,
    - `IDToName[id] -> name`.
  - `lastModified` cache stamp avoids re-reading unchanged DB file.
  - `loadDB()` reads `secrets.json`, unmarshals into cache, updates `lastModified`.
  - `getNameAndID()` supports partial-ID matching with ambiguity detection (`errAmbiguous`).
  - `store()` / `delete()` rewrite the full JSON file with mode `0600`.

- **Dependencies**
  - Stdlib: `encoding/json`, `os`, `io`, `strings`, `time`.
  - Error contract from `define.ErrNoSuchSecret`.

- **Integration role**
  - Acts as the metadata engine underneath `SecretsManager` methods in `secrets.go`.
  - Provides canonical lookup semantics used by store/delete/read operations across drivers.

- **Risks / edge cases**
  - `loadDB()` uses `os.IsExist(err)` on `os.Stat` errors; this can incorrectly treat many non-ENOENT errors as “missing file” and return `nil` instead of failing.
  - Cache invalidation relies on file modtime equality; coarse timestamp resolution can miss rapid successive writes.
  - `lookupSecret()` returns pointer to a map value copy (not in-place mutable DB record), so caller mutations do not auto-persist.
  - Partial-ID lookup is O(n) over all IDs; acceptable for small sets, but linear scaling.

- **Study notes**
  - Verify intended missing-file/error behavior in `loadDB()` (likely should use `os.IsNotExist`).
  - Review concurrent writer assumptions: lock discipline lives in caller (`secrets.go`), not in DB methods themselves.

