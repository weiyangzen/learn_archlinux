# Research: sources/virtualization-containers/skopeo/vendor/github.com/stefanberger/go-pkcs11uri/pkcs11uri.go

Source group: `group-037413-b461f1cac9bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.gitignore`
- **Purpose:** Excludes editor backup files (`*~`) and the built example/binary name (`pkcs11uri`) from version control.
- **Important config:** Minimal ignore policy; only local build artifact + temp files.
- **Integration role:** Keeps vendored library tree clean when built inside larger repos (like `skopeo` vendor workspace).
- **Risks / study notes:** If build outputs use different names/paths, they will still appear as untracked files.

### `.travis.yml`
- **Purpose:** Legacy CI definition for lint/build/test on Linux with Go 1.19 and `softhsm2`.
- **Important config/symbols:**  
  - `dist: bionic`, `go: 1.19.x`  
  - Installs `softhsm2` via apt  
  - Installs `golangci-lint` `v1.53.2`  
  - Runs `make`, `make check`, `make test`
- **Dependencies:** Travis CI environment, Go toolchain, `golangci-lint`, SoftHSM2.
- **Integration role:** Documents intended validation workflow and external runtime dependency for PKCS#11-related tests/examples.
- **Risks / study notes:** Travis config may be stale (older distro/CI platform); useful as behavior reference even if not actively executed.

### `LICENSE`
- **Purpose:** Apache License 2.0 for `go-pkcs11uri`.
- **Important terms:** Redistribution allowed with notice retention; patent grant included; “AS IS” warranty disclaimer; contribution defaults to Apache-2.0 terms.
- **Integration role:** Enables permissive vendoring in projects like `skopeo`, with attribution/compliance obligations.
- **Risks / study notes:** Downstream must preserve license text and any required notices when redistributing modified copies.

### `Makefile`
- **Purpose:** Standard local developer entry points for lint/build/test.
- **Important targets:**  
  - `all -> build`  
  - `check`: `golangci-lint run`  
  - `build`: `go build ./...`  
  - `test`: `go test ./... -test.v`
- **Dependencies:** Go toolchain and `golangci-lint` installed in environment.
- **Integration role:** Aligns with `.travis.yml` scripts; canonical command set for validating vendored code behavior.
- **Risks / study notes:** No pinned Go version in Makefile itself; reproducibility depends on external environment/tool versions.

### `README.md`
- **Purpose:** Introduces library goals (RFC 7512 + errata) and shows end-to-end usage for parsing PKCS#11 URI, selecting module/slot/PIN, and using `miekg/pkcs11`.
- **Important symbols/examples:** `New()`, `Parse()`, `GetModule()`, `GetPathAttribute("slot-id")`, `GetPIN()`.
- **Dependencies:** `github.com/miekg/pkcs11`, SoftHSM2 token setup (`softhsm2-util`), local PKCS#11 module path.
- **Integration role:** Practical usage reference for consumers embedding URI parsing into PKCS#11 session workflows.
- **Risks / study notes:** Example is useful but contains typos and hardcoded platform-specific module path (`/usr/lib64/...`), so consumers must adapt per distro/system.

### `pkcs11uri.go`
- **Purpose:** Core implementation of PKCS#11 URI parsing/validation/formatting plus module resolution and PIN retrieval.
- **Important symbols/configuration:**  
  - `type Pkcs11URI` with `pathAttributes`, `queryAttributes`, module policy fields, and `env` map.  
  - Parsing/formatting: `Parse`, `Format`, `escape`, `escapeAll`, `formatAttributes`.  
  - Validation: `Validate` (`slot-id`, `library-version`, pin-source vs pin-value mutual exclusion, absolute `module-path`).  
  - Module resolution/policy: `SetModuleDirectories`, `SetAllowedModulePaths`, `SetAllowAnyModule`, `GetModule`, `isAllowedPath`.  
  - PIN handling: `HasPIN`, `GetPIN` (supports direct `pin-value` and `file:`/path `pin-source`).
- **Dependencies:** Go stdlib (`errors`, `fmt`, `net/url`, `os`, `path/filepath`, `regexp`, `strconv`, `strings`); no external runtime deps in this file.
- **Integration role:** Provides the vendored URI abstraction used by higher-level container/signing/auth flows to safely locate PKCS#11 modules and credentials.
- **Risks / study notes:**  
  - `Validate` regex for `type` appears malformed (`secret-key}data`), likely validation bug.  
  - `Format` iterates maps, so output attribute order is nondeterministic.  
  - `isAllowedPath` can panic if an allowed path entry is empty (`allowedPath[len-1]`).  
  - `GetPIN` reads file contents raw (possible trailing newline handling left to caller).  
  - Default policy behavior can deny module loading unless allowlist/`allowAnyModule` is set explicitly.

