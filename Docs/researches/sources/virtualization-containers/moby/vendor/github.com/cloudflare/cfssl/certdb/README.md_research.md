# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/certdb/README.md

Source group: `group-033072-63e3c440d904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/certdb/README.md`

**Purpose**
Describes how CFSSL’s `certdb` backend augments certificate lifecycle commands and how to initialize DB schemas for supported backends.

**Important symbols/configuration**
- Command behavior with DB config:
  - `sign`, `gencert`: persist newly signed certs.
  - `serve`: enables DB-backed behavior for sign/revoke endpoints.
- Commands requiring DB:
  - `revoke`, `ocsprefresh`, `ocspdump`.
- Migration tooling:
  - Uses `goose` migrations under backend-specific dirs: `mysql/`, `pg/`, `sqlite/`.
- DB config JSON (`-db-config`):
  - Keys: `driver`, `data_source`.
  - Examples for `sqlite3`, `postgres`, `mysql`.

**Dependencies**
- External migration tool: `bitbucket.org/liamstask/goose/cmd/goose`.
- Runtime DB drivers implied by config (`sqlite3`, `postgres`, `mysql`).

**Integration role**
Acts as operator-facing contract for enabling persistent cert/OCSP workflows in CFSSL and for bootstrapping schema state before certdb-dependent commands are used.

**Risks / caveats**
- DB provisioning/access control is explicitly out of scope; misconfigured DB/user permissions will break certdb workflows.
- Backend-specific DSN correctness is critical (notably MySQL params like `parseTime=true`).
- Migration execution is manual; schema drift can cause runtime mismatches.

**Study notes**
- Trace how `-db-config` is parsed and injected into command paths (`sign`, `serve`, `revoke`, OCSP tools).
- Check migration versions (especially references to migrate `002`) against struct fields in code.

---

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/certdb/certdb.go`

**Purpose**
Defines core data models and the storage access interface for certificate and OCSP persistence in CFSSL certdb.

**Important symbols/configuration**
- `CertificateRecord`:
  - Core identity/status fields: `Serial`, `AKI`, `CALabel`, `Status`, `Reason`, `Expiry`, `RevokedAt`, `PEM`.
  - Extended fields (nullable/backward-compatible): `IssuedAt`, `NotBefore`, `MetadataJSON`, `SANsJSON`, `CommonName`.
  - DB column mapping via `db` struct tags.
- JSON helpers:
  - `SetMetadata` / `GetMetadata` for `map[string]interface{}`.
  - `SetSANs` / `GetSANs` for SAN string arrays.
- `OCSPRecord`:
  - `Serial`, `AKI`, `Body`, `Expiry`.
- `Accessor` interface:
  - Certificate insert/query/revoke operations.
  - OCSP insert/query/update/upsert operations.
  - Label-filtered query variants and a select-columns variant.

**Dependencies**
- Standard library: `database/sql`, `encoding/json`, `time`.
- External: `github.com/jmoiron/sqlx/types` (`JSONText` marshalling/unmarshalling).

**Integration role**
Serves as the stable abstraction boundary between CFSSL command logic and concrete DB backend implementations (MySQL/Postgres/SQLite), enabling interchangeable storage backends behind one interface.

**Risks / caveats**
- Backward-compat note: fields may be empty for rows before migration `002`; callers must handle nil/empty safely.
- `GetMetadata`/`GetSANs` rely on valid JSON in DB; malformed JSON causes unmarshal errors.
- `CommonName` uses `sql.NullString`; incorrect handling can misinterpret null vs empty string.
- Interface evolution risk: implementations must stay synchronized with `Accessor` methods.

**Study notes**
- Locate concrete `Accessor` implementations to compare SQL behavior across backends.
- Verify how status/reason enums are defined and validated outside this file.
- Audit query methods with “Unexpired”/label filters for index needs and performance in large cert stores.

