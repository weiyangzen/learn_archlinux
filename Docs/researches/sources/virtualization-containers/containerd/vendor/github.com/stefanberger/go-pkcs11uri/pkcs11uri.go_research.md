# Research: sources/virtualization-containers/containerd/vendor/github.com/stefanberger/go-pkcs11uri/pkcs11uri.go

Source group: `group-028977-98ccafcfb190`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/stefanberger/go-pkcs11uri/.gitignore`
- **Purpose:** Ignores editor backup files (`*~`) and a built binary named `pkcs11uri`.
- **Important config:** Minimal ignore scope; assumes local binary build artifact name.
- **Dependencies:** None.
- **Integration role:** Keeps vendored subtree clean when developing or running local builds/tests.
- **Risks:** If build outputs use other names/paths, they may still pollute working tree.
- **Study notes:** Low-priority file; no runtime impact.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/stefanberger/go-pkcs11uri/.travis.yml`
- **Purpose:** Legacy CI pipeline for lint/build/test on Linux with Go 1.19 and `softhsm2`.
- **Important config/symbols:**  
  - `dist: bionic`, `go: 1.19.x`  
  - installs `golangci-lint v1.53.2`  
  - runs `make`, `make check`, `make test`
- **Dependencies:** Travis CI environment, `softhsm2`, Go toolchain, golangci-lint.
- **Integration role:** Documents intended quality gates for this vendored library.
- **Risks:** Travis config may be stale (Bionic/Travis usage), so it may not reflect currently enforced CI in parent projects.
- **Study notes:** Treat as historical intent unless upstream CI is confirmed elsewhere (e.g., GitHub Actions).

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/stefanberger/go-pkcs11uri/LICENSE`
- **Purpose:** Apache License 2.0 terms for redistribution/modification.
- **Important config:** Standard Apache-2.0 grant + patent clause + NOTICE handling requirements.
- **Dependencies:** Legal/compliance process.
- **Integration role:** Enables containerd vendoring under Apache-2.0-compatible terms.
- **Risks:** Downstream redistribution must preserve required notices and license text.
- **Study notes:** Check whether a `NOTICE` file exists upstream when auditing full compliance.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/stefanberger/go-pkcs11uri/Makefile`
- **Purpose:** Local developer entrypoints for lint/build/test.
- **Important symbols/config:**  
  - Targets: `build`, `check`, `test`, `all: build`  
  - `check` => `golangci-lint run`  
  - `test` => `go test ./... -test.v`
- **Dependencies:** Go toolchain, golangci-lint.
- **Integration role:** Encodes same workflow used by CI config.
- **Risks:** No pinned Go version here; behavior depends on caller environment.
- **Study notes:** Useful for reproducing upstream validation in vendored subtree.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/stefanberger/go-pkcs11uri/README.md`
- **Purpose:** High-level usage guide for parsing PKCS#11 URIs and using module/PIN data with `miekg/pkcs11`.
- **Important symbols/config:** Demonstrates `New()`, `Parse()`, `GetModule()`, `GetPathAttribute("slot-id")`, `GetPIN()`.
- **Dependencies:** External example dependency on `github.com/miekg/pkcs11`; runtime example uses `softhsm2`.
- **Integration role:** Clarifies intended consumer flow and URI shape (`pkcs11:...?...`).
- **Risks:** README has minor typos (“Exampe”); example includes `pin-value` on CLI (sensitive in shell history/process list).
- **Study notes:** Good behavioral reference, but security posture should prefer `pin-source`/secure secret handling over inline `pin-value`.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/stefanberger/go-pkcs11uri/pkcs11uri.go`
- **Purpose:** Core library implementing PKCS#11 URI parse/validate/format plus module-resolution and PIN retrieval helpers.
- **Important symbols/config:**
  - Type: `Pkcs11URI` with `pathAttributes`, `queryAttributes`, `moduleDirectories`, `allowedModulePaths`, `allowAnyModule`, `env`.
  - Construction: `New()`.
  - Attribute APIs: `Get/Set/Add/RemovePathAttribute`, `Get/Set/Add/RemoveQueryAttribute`, `Set...Unencoded`.
  - Validation/parsing/formatting: `Validate()`, `Parse()`, `Format()`, helpers `escape`, `escapeAll`, `formatAttributes`.
  - Secret/module resolution: `HasPIN()`, `GetPIN()`, `SetModuleDirectories()`, `SetAllowedModulePaths()`, `SetAllowAnyModule()`, `GetModule()`.
- **Dependencies:** Go stdlib only (`errors`, `fmt`, `net/url`, `os`, `path/filepath`, `regexp`, `strconv`, `strings`).
- **Integration role:** Provides reusable URI handling abstraction likely consumed by PKCS#11-enabled components in vendored dependency graph.
- **Key risks/edge cases:**
  - `Validate()` type regex appears malformed: `^(public|private|cert|secret-key}data)?$` (likely intended separator typo), potentially rejecting valid values or allowing wrong ones.
  - `formatAttributes()` iterates Go maps; output attribute order is nondeterministic, so `Format()` string stability is not guaranteed.
  - `isAllowedPath()` indexes `allowedPath[len(allowedPath)-1]`; empty string entries in policy can panic.
  - `GetPIN()` reads full file verbatim; trailing newline remains and may break consumers expecting trimmed PIN.
  - Path policy checks are string-based and do not canonicalize (`EvalSymlinks`/cleaning), which can create policy-bypass ambiguity depending on caller path handling.
- **Study notes:**
  - Verify behavior against RFC 7512 edge cases (encoding, `id`, allowed characters).
  - Inspect upstream tests for regex correctness, ordering assumptions, and path-policy hardening.
  - If deterministic URI output matters for hashing/signing/log comparison, sorting attributes before format is needed.

