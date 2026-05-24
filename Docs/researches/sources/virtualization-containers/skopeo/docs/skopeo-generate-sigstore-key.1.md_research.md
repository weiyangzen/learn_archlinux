# Research: sources/virtualization-containers/skopeo/docs/skopeo-generate-sigstore-key.1.md

Source group: `group-037209-fa76284d03e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/docs/skopeo-copy.1.md`
- **Purpose:** Documents `skopeo copy`, the core data-plane command for copying image manifests/layers/signatures between transports.
- **Important symbols/config:** High-impact flags include `--all` / `--multi-arch`, `--format`, `--preserve-digests`, signing options (`--sign-by*`), encryption/decryption options (`--encryption-key`, `--decryption-key`, `--encrypt-layer`), compression controls (`--dest-compress-format`, `--dest-force-compress-format`), auth split (`--src-authfile`, `--dest-authfile`, creds/tokens), retry and parallelism (`--retry-*`, `--image-parallel-copies`).
- **Dependencies:** Relies on global trust policy (`containers-policy.json` via `skopeo(1)`), credential resolution (`containers-auth.json`), transport semantics (`containers-transports(5)`), signature subsystems including sigstore/simple signing.
- **Integration role:** Central primitive used by higher workflows (`sync`, mirror, signing pipelines, air-gapped transfer, format conversion).
- **Risks:** Sparse index copy modes can fail on destination; signature removal may weaken supply-chain guarantees; passphrase file and inline creds are sensitive; digest-preservation/compression/encryption combinations can produce failures.
- **Study notes:** Distinction between `--all` and `--multi-arch` behavior is critical; source and destination refs are fully independent; examples cover registry, archive, encryption, and selective layer encryption patterns.

### `sources/virtualization-containers/skopeo/docs/skopeo-delete.1.md`
- **Purpose:** Documents `skopeo delete`, which marks registry content for deletion (registry-dependent effect).
- **Important symbols/config:** `--authfile`, creds/token/username/password, TLS and cert controls, retry flags, optional `--shared-blob-dir`, daemon host for daemon transport.
- **Dependencies:** Registry must support delete and may require runtime config (`REGISTRY_STORAGE_DELETE_ENABLED=true` for distribution); actual space reclamation needs registry garbage collection.
- **Integration role:** Lifecycle cleanup operation after migration/retention workflows.
- **Risks:** Tag deletion currently resolves to digest delete, which may remove all tags referencing that manifest; behavior is explicitly warned and may change.
- **Study notes:** Operationally two-step on distribution: API delete then server-side garbage-collect command.

### `sources/virtualization-containers/skopeo/docs/skopeo-generate-sigstore-key.1.md`
- **Purpose:** Documents creation of sigstore keypair for image signing.
- **Important symbols/config:** Mandatory `--output-prefix`; optional `--passphrase-file`; writes `<prefix>.private` and `<prefix>.pub`.
- **Dependencies:** Used with signing flows in `skopeo copy` (`--sign-by-sigstore*`) and policy/signature verification stack.
- **Integration role:** Bootstrap step for sigstore-based signing in CI/CD or release pipelines.
- **Risks:** Passphrase file handling is insecure if readable by others; typo “passphare” in doc text may signal minor doc quality issues, not behavior.
- **Study notes:** Command prompts interactively when passphrase file is absent, so non-interactive automation must provide secure input strategy.

### `sources/virtualization-containers/skopeo/docs/skopeo-inspect.1.md`
- **Purpose:** Documents `skopeo inspect` for metadata retrieval without pulling full image.
- **Important symbols/config:** Output controls (`--format`, `--raw`, `--config`, `--no-tags`), auth/TLS/retry controls, experimental `--manifest-digest` algorithm selector.
- **Dependencies:** Pulls data from manifest/config/registry APIs; uses Go template functions from containers/common report package.
- **Integration role:** Read-only introspection primitive for audit, policy checks, tag discovery, platform metadata checks.
- **Risks:** Default output mixes repository-level and selected platform-level fields; platform resolution depends on runtime or global overrides; `--raw` incompatible with `--format`.
- **Study notes:** Strong for scripting via templates; `--no-tags` can reduce expensive tag enumeration on large repos.

### `sources/virtualization-containers/skopeo/docs/skopeo-list-tags.1.md`
- **Purpose:** Documents listing tags in a repository (or docker-archive file).
- **Important symbols/config:** Registry auth/TLS/retry options; transport-specific repository grammar; supports `docker://` and `docker-archive:`.
- **Dependencies:** Registry tag listing APIs and auth config (`containers-auth.json`); transport parser from containers/image stack.
- **Integration role:** Discovery/input stage for sync, vulnerability scan coverage, retention tooling.
- **Risks:** Invalid repo reference format (tag/digest included) causes misuse; large repos may be heavy to list.
- **Study notes:** `docker-archive` mode emits synthetic `@index` entries for untagged images, useful when reconciling archives.

### `sources/virtualization-containers/skopeo/docs/skopeo-login.1.md`
- **Purpose:** Documents registry login and credential storage management.
- **Important symbols/config:** `--username`, `--password`, safer `--password-stdin`, `--authfile`, Docker-compatible `--compat-auth-file`, `--get-login`, TLS/cert controls.
- **Dependencies:** Credential file format and search behavior from `containers-auth.json`; registry TLS behavior from `registry.conf`.
- **Integration role:** Auth bootstrap for all registry-reading/writing subcommands.
- **Risks:** CLI password flag leaks via process history/ps; `--password-stdin` is safer; insecure TLS options reduce transport security.
- **Study notes:** `REGISTRY_AUTH_FILE` env var can centrally redirect credential location in automation.

### `sources/virtualization-containers/skopeo/docs/skopeo-logout.1.md`
- **Purpose:** Documents removal of cached registry credentials.
- **Important symbols/config:** `--authfile`, `--compat-auth-file`, `--all`, `--tls-verify`.
- **Dependencies:** Same credential file subsystem as login.
- **Integration role:** Credential hygiene and teardown in ephemeral CI agents/shared hosts.
- **Risks:** `--all` clears all saved credentials, potentially breaking unrelated jobs on shared auth files.
- **Study notes:** Useful paired with temporary authfile paths to avoid mutating user-global credentials.

### `sources/virtualization-containers/skopeo/docs/skopeo-manifest-digest.1.md`
- **Purpose:** Documents computing digest from a local manifest file.
- **Important symbols/config:** Single positional input (`manifest-file`) plus `--help`.
- **Dependencies:** Manifest canonicalization/digest logic in containers/image internals.
- **Integration role:** Offline verification helper for signing/debugging pipelines.
- **Risks:** Digest is only as correct as input manifest bytes; no remote validation.
- **Study notes:** Minimal command surface makes it easy to embed in scripts for deterministic checks.

### `sources/virtualization-containers/skopeo/docs/skopeo-standalone-sign.1.md`
- **Purpose:** Debugging-oriented local signature generation without upload.
- **Important symbols/config:** Positional args: `manifest`, `docker-reference`, `key-fingerprint`; required output via `--output`; optional `--passphrase-file`.
- **Dependencies:** Local signature format and policy ecosystem (`containers-signature(5)`); GPG/crypto key material.
- **Integration role:** Specialist/offline signing workflow; not the recommended default path compared with `copy --sign-by`.
- **Risks:** Easy to misuse outside policy-controlled workflows; passphrase-file security caveat; does not integrate with Docker Content Trust artifacts.
- **Study notes:** Best treated as low-level tooling for debugging signature pipelines.

### `sources/virtualization-containers/skopeo/docs/skopeo-standalone-verify.1.md`
- **Purpose:** Debugging-oriented local signature verification for manifest/signature files.
- **Important symbols/config:** Positional args include trusted key fingerprints or `any`; optional `--public-key-file`; prints digest on success.
- **Dependencies:** Signature verification policy concepts (`containers-policy.json`), keyring/public key files, local signature format (`containers-signature`).
- **Integration role:** Offline verification and troubleshooting for signature material.
- **Risks:** TOCTOU warning is explicit: verified image could change before use if source is mutable; `any` trust mode can weaken assurance.
- **Study notes:** Prefer policy-driven enforcement in real workflows; use this for targeted debugging.

### `sources/virtualization-containers/skopeo/docs/skopeo-sync.1.md`
- **Purpose:** Documents bulk synchronization between registries and/or local dirs, including YAML-defined image sets.
- **Important symbols/config:** Required transport split `--src`/`--dest`; behavior flags `--all`, `--scoped`, `--append-suffix`, `--dry-run`, `--keep-going`; auth split per side; signing and digest-preservation flags; digest report output (`--digestfile`).
- **Dependencies:** Built on copy mechanics and transport backends; YAML mode depends on tag selection logic, regex, and semver constraints (Masterminds/semver semantics).
- **Integration role:** Primary mirror/air-gap replication command and multi-image migration driver.
- **Risks:** Large syncs can partially fail; `--keep-going` delays failure reporting; credentials in YAML are sensitive; scoped naming affects destination layout expectations.
- **Study notes:** YAML source supports mixed selectors: explicit tags/digests, regex, semver; this is the richest declarative interface in these docs.

### `sources/virtualization-containers/skopeo/docs/skopeo.1.md`
- **Purpose:** Top-level man page defining global behavior, transports, command catalog, exit codes, and default config file locations.
- **Important symbols/config:** Global flags for trust/policy (`--policy`, `--insecure-policy`, `--require-signed`), platform override (`--override-*`), registry/signature config dirs (`--registries.d`), TLS details file, tmpdir, timeout.
- **Dependencies:** Core integration with `containers/image`/`containers/storage` ecosystems, registry APIs, policy and registries.d files under `/etc/containers`.
- **Integration role:** Canonical reference connecting all subcommands and shared semantics.
- **Risks:** `--insecure-policy` and broad TLS overrides can bypass security controls; platform overrides can produce misleading inspect/copy results if misunderstood.
- **Study notes:** Exit status `2` is best-effort for “not found,” especially unreliable for some remote registries.

### `sources/virtualization-containers/skopeo/docs/skopeo.svg`
- **Purpose:** SVG asset for Skopeo branding/logo (Inkscape-authored vector).
- **Important symbols/config:** Inkscape metadata (`inkscape:*`, `sodipodi:*`), grouped artwork (`g81584`, `g81554`, etc.), branded text node spelling “skopeo,” color palette encoded directly in fill/stroke hex values.
- **Dependencies:** Rendered by SVG-capable tooling; edits are easiest in Inkscape due to path-effect metadata and layered group structure.
- **Integration role:** Documentation/branding collateral, not runtime command behavior.
- **Risks:** Large editor-specific metadata can create noisy diffs; manual edits risk breaking transforms or typography consistency.
- **Study notes:** Contains export hints (`export-filename`, DPI) indicating it is a source-of-truth design file for generated PNG variants.

