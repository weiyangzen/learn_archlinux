# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/credsfile/credsfile.go

Source group: `group-032822-2b58d6d6de6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/credsfile/credsfile.go`
- **Purpose**: Resolves credential file locations for Google Application Default Credentials (ADC), including env override and “well-known” per-OS default paths.
- **Important symbols/config**:
  - `GoogleAppCredsEnvVar = "GOOGLE_APPLICATION_CREDENTIALS"`
  - `GetFileNameFromEnv(override string)` prefers explicit override, then env var.
  - `GetWellKnownFileName()`:
    - Windows: `%APPDATA%\gcloud\application_default_credentials.json`
    - Unix-like: `$HOME/.config/gcloud/application_default_credentials.json` (or `user.Current().HomeDir` fallback).
  - `guessUnixHomeDir()` fallback chain: `HOME` -> `user.Current()` -> `""`.
- **Dependencies**: `os`, `os/user`, `path/filepath`, `runtime` only (kept minimal by design).
- **Integration role**: Low-level path/env discovery helper for higher-level auth detection logic; intentionally isolated from broader module internals.
- **Risks**:
  - Returns path strings only; existence/readability not checked here.
  - Empty path possible if home cannot be resolved.
  - Environment-driven behavior can be misconfigured silently.
- **Study notes**: This file is discovery-only, not validation/loading; actual file parsing and type discrimination happen elsewhere.

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/credsfile/filetype.go`
- **Purpose**: Defines JSON schema structs for supported Google credential file variants.
- **Important symbols/config**:
  - Core file structs: `ServiceAccountFile`, `UserCredentialsFile`, `ClientCredentialsFile`, `ExternalAccountFile`, `ExternalAccountAuthorizedUserFile`, `ImpersonatedServiceAccountFile`, `GDCHServiceAccountFile`.
  - Nested/auxiliary structs:
    - `Config3LO` (`web`/`installed` OAuth client config)
    - `CredentialSource` (file/url/headers/executable/certificate/AWS metadata fields)
    - `Format` (`text` or `json`, with `subject_token_field_name`)
    - `ExecutableConfig`, `CertificateConfig`, `ServiceAccountImpersonationInfo`.
  - Uses JSON tags to map exact credential-file field names; includes `UniverseDomain` broadly.
- **Dependencies**: `encoding/json` only (for `json.RawMessage` in impersonated source creds).
- **Integration role**: Shared internal data model consumed by parser/detector and downstream token acquisition flows.
- **Risks**:
  - Structs are shape-only; no semantic validation (required fields, mutually exclusive options, URI correctness, etc.).
  - Sensitive fields (`private_key`, `refresh_token`, `client_secret`) are held as plain strings.
  - `CredentialSource` allows multiple source modes simultaneously; enforcement must occur in later logic.
- **Study notes**: Treat as canonical schema layer; correctness depends on subsequent validation/business logic not shown here.

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/credsfile/parse.go`
- **Purpose**: Provides thin JSON-to-struct parse helpers and file-type extraction.
- **Important symbols/config**:
  - Parse helpers per schema: `ParseServiceAccount`, `ParseClientCredentials`, `ParseUserCredentials`, `ParseExternalAccount`, `ParseExternalAccountAuthorizedUser`, `ParseImpersonatedServiceAccount`, `ParseGDCHServiceAccount`.
  - `ParseFileType(b []byte)` unmarshals only `type` via `fileTypeChecker`.
- **Dependencies**: `encoding/json` only.
- **Integration role**: Entry-point decode utilities likely called by credential detection/routing code before selecting auth flow.
- **Risks**:
  - No post-unmarshal validation/sanitization.
  - Unknown JSON fields are ignored by default (`json.Unmarshal` behavior), which may hide config mistakes.
  - Parsing into `*Struct` pointers means JSON `null` can yield `nil` without parse error; callers must nil-check.
- **Study notes**: This layer is intentionally minimal and reusable; robust behavior depends on strict caller-side checks after parse.

