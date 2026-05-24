# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/CONTRIBUTING.md

Source group: `group-033989-2b7ed02e4c65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/.gitattributes`
- **Purpose:** Normalize text line endings for cross-platform contributor consistency.
- **Important config:** `* text=auto eol=lf` forces LF in repo content.
- **Dependencies:** Git attributes mechanism.
- **Integration role:** Supports reproducible formatting checks (`make format`, CI diffs) on Windows and non-Windows.
- **Risks:** If local tooling forces CRLF, contributors may see noisy diffs unless Git settings honor attributes.
- **Study notes:** This is repo hygiene, not runtime behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/.gitignore`
- **Purpose:** Exclude build outputs, test artifacts, local IDE files, generated wasm testdata, and tool caches.
- **Important config:** Ignores Go binaries/tests, `build/`, `dist/`, coverage output, Node and Zig caches, integration test generated dirs.
- **Dependencies:** Git ignore patterns only.
- **Integration role:** Keeps vendor tree clean for deterministic vendoring and CI.
- **Risks:** Over-broad ignores can hide accidentally generated-but-needed files; under-broad ignores cause dirty tree noise.
- **Study notes:** Includes explicit exclusions for stdlib/libsodium integration test generated assets.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/.gitmodules`
- **Purpose:** Defines Hugo theme submodule for the website.
- **Important config:** Submodule `site/themes/hello-friend` from `panr/hugo-theme-hello-friend`.
- **Dependencies:** Git submodule support, external GitHub repo.
- **Integration role:** Required by `make site` / Netlify site build steps.
- **Risks:** Submodule pin drift or fetch failures can break docs site build.
- **Study notes:** Operationally tied to docs pipeline, not runtime code.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/CONTRIBUTING.md`
- **Purpose:** Contributor workflow and policy guide.
- **Important symbols/config:** `make check`, `make format`, `make test`; mandatory DCO signoff (`git commit -s`); PR review conventions.
- **Dependencies:** Git/DCO process, project Make targets.
- **Integration role:** Defines contribution quality bar and merge expectations.
- **Risks:** Process friction (DCO, no-squash-during-review) for new contributors; typo in doc (“tite”) is minor.
- **Study notes:** Emphasizes incremental reviewability and pre-merge squashing by maintainers.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/LICENSE`
- **Purpose:** Apache-2.0 license grant and conditions.
- **Important config:** Standard Apache 2.0 sections (copyright, patent grant, redistribution conditions, NOTICE handling).
- **Dependencies:** Legal framework only.
- **Integration role:** Governs reuse/modification rights of vendored wazero code in Moby.
- **Risks:** Redistribution must preserve license + notices; patent termination clause applies if litigation initiated.
- **Study notes:** Copyright notice indicates “2020-2023 wazero authors”.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/Makefile`
- **Purpose:** Central build/test/lint/release automation for wazero.
- **Important symbols/config:**
  - Tool versions: `gofumpt`, `gosimports`, `golangci-lint`, `asmfmt`, `hugo`.
  - Targets for examples across AssemblyScript/TinyGo/Zig/Rust/Emscripten.
  - Spectest pipelines (`v1`, `v2`, `threads`, `tail_call`) with pinned spec refs.
  - `check` cross-build matrix (plan9/js/wasip1/aix/s390x/ppc64le/arm/386/freebsd).
  - Release packaging (`dist/wazero_<version>_<platform>.{tar.gz,zip}` + checksums).
- **Dependencies:** Go toolchain, Zig, TinyGo, Cargo, emscripten, wabt (`wast2json`), curl/jq/perl, git.
- **Integration role:** Encodes CI contract and reproducible release mechanics.
- **Risks:** Heavy external toolchain assumptions; flaky network-bound spectest fetches; variable typo risk (`tinygo_reactor_sources_reactor` vs `$(tinygo_sources_reactor)` looks inconsistent).
- **Study notes:** Strong signal that portability and conformance are first-class maintenance concerns.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/NOTICE`
- **Purpose:** Minimal attribution notice for Apache-2.0 redistribution.
- **Important config:** Project name + copyright.
- **Dependencies:** Apache NOTICE compliance.
- **Integration role:** Must accompany redistributions where required.
- **Risks:** Missing NOTICE propagation can create license compliance issues.
- **Study notes:** Very short, informational only.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/RATIONALE.md`
- **Purpose:** Deep design rationale for architecture, APIs, security, portability, and WASI behavior.
- **Important symbols/config/themes:**
  - “Zero dependencies” philosophy with narrow `x/sys` exception.
  - Internal-package-heavy architecture and immutability patterns.
  - Config API decisions (interfaces, chaining, no per-setter errors).
  - WASI/FS semantics choices (`ModuleConfig`, `FSConfig`, preopens, dirents, inode handling).
  - Runtime/engine/store model, cancellation strategy, limits (`2^27` caps), clock/time abstractions.
- **Dependencies:** References Go runtime behavior, WASI evolution, wasmtime/wasi-libc ecosystem, POSIX semantics.
- **Integration role:** Explains non-obvious behavior in `config.go`, `fsconfig.go`, `runtime.go`, and internal sysfs/sys.
- **Risks:** Some rationale is time-stamped (“as of 2023”), so assumptions may age; behavior intentionally diverges from some standards/library expectations.
- **Study notes:** Treat this as authoritative intent when code/docs appear surprising; many tradeoffs prefer sandboxing + practical compatibility over strict theoretical purity.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/README.md`
- **Purpose:** Public project overview, quick-start direction, support policy.
- **Important symbols/config:** Runtime modes (`Compiler` vs `Interpreter`), conformance table, support matrix, zero-dependency positioning.
- **Dependencies:** External docs/spec links, Go modules (`go get ...`).
- **Integration role:** User-facing contract and expectation-setting for embedders.
- **Risks:** Version/platform claims may drift if README not synced with code/CI.
- **Study notes:** Confirms semantic-version API stability promise and “two Go versions” policy.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/builder.go`
- **Purpose:** Public builder APIs for defining host modules/functions and compiling/instantiating them.
- **Important symbols/config:**
  - Interfaces: `HostFunctionBuilder`, `HostModuleBuilder`.
  - Implementations: `hostModuleBuilder`, `hostFunctionBuilder`.
  - Key methods: `WithFunc`, `WithGoFunction`, `WithGoModuleFunction`, `Export`, `Compile`, `Instantiate`.
  - Guard type: `hostModuleInstance` panics on `ExportedFunction` to prevent meaningless direct host-function invocation.
- **Dependencies:** `api`, `internal/wasm`, runtime store/engine compile path.
- **Integration role:** Entry point for host ABI construction (WASI-like or custom imports).
- **Risks:** Deferred validation means builder chains can fail late at compile/instantiate time; `Export` overwrite behavior by name can replace prior definitions.
- **Study notes:** Ordering of exports is preserved intentionally for ABIs requiring stable function index order.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/cache.go`
- **Purpose:** Compilation cache abstraction and implementation (memory + optional filesystem).
- **Important symbols/config:**
  - `CompilationCache` (`api.Closer`).
  - Constructors: `NewCompilationCache`, `NewCompilationCacheWithDir`.
  - `cache` fields: per-engine shared engines, `fileCache`, `sync.Once` init gates.
  - Versioned cache dir format: `wazero-<version>-<GOARCH>-<GOOS>`.
- **Dependencies:** `internal/filecache`, `internal/version`, wasm engine lifecycle.
- **Integration role:** Shared across runtimes via `RuntimeConfig.WithCompilationCache` to reduce compile time.
- **Risks:** Concurrent compile of same module can duplicate work (lock scope is check/save, not compile); directory tampering can corrupt assumptions.
- **Study notes:** File cache is version/arch/os scoped to avoid incompatible artifact reuse.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/codecov.yml`
- **Purpose:** Codecov UI-only configuration.
- **Important config:** disables PR comments and status checks (`project: off`, `patch: off`).
- **Dependencies:** Codecov service.
- **Integration role:** Coverage visualization without merge gating.
- **Risks:** No CI enforcement from Codecov; regressions must be caught elsewhere.
- **Study notes:** Signals coverage policy is informational, not blocking.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/config.go`
- **Purpose:** Core public configuration and compiled-module abstractions.
- **Important symbols/config:**
  - `RuntimeConfig` (engine/features/memory/debug/cache/custom-sections/context-close behavior).
  - `ModuleConfig` (args/env/fs/name/start fns/stdin/out/err/clocks/sleep/yield/rand).
  - Concrete types: `runtimeConfig`, `moduleConfig`, `compiledModule`.
  - Defaults: core features v2, `_start` start function, sandbox-safe IO/time defaults.
  - Internal bridge: `moduleConfig.toSysContext()` builds `internalsys.Context`.
- **Dependencies:** `api`, `sys`, `internal/wasm`, `internal/platform`, `internal/sys`, `internal/sock`, `internal/filecache`.
- **Integration role:** Central policy surface consumed by `runtime.go` instantiation/execution paths.
- **Risks:** Type assertions from interface to internal concrete types assume only wazero-created configs; setter docs note deferred errors that appear at instantiate time; mutating shared `moduleConfig` fields via context injection in runtime path needs care.
- **Study notes:** Immutability is implemented by cloning; some methods (`WithNanosleep`, `WithOsyield`) use shallow copy but are safe for current field shapes.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/fsconfig.go`
- **Purpose:** Filesystem mount configuration for guest modules.
- **Important symbols/config:**
  - `FSConfig` interface with `WithDirMount`, `WithReadOnlyDirMount`, `WithFSMount`.
  - `fsConfig` internals: mounted FS list, guest-path list, normalized-path dedupe map.
  - `WithSysFSMount` normalizes guest paths via `StripPrefixesAndTrailingSlash`; same path overrides existing mount.
- **Dependencies:** `experimental/sys`, `internal/sys`, `internal/sysfs`, standard `fs`.
- **Integration role:** Feed preopens into module system context (`config.go` -> `toSysContext`).
- **Risks:** Explicitly warns mounts are not jailed/chrooted; relative traversal can escape host dir mount semantics; behavior diverges from pure `os.DirFS` in favor of WASI expectations.
- **Study notes:** Longest-path matching behavior is documented in interface comments, with precedence retained on override.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/netlify.toml`
- **Purpose:** Netlify build/deploy config for the project site.
- **Important config:** base `site`, publish `public`, `HUGO_VERSION=0.115.2`; production/preview/branch commands include submodule init.
- **Dependencies:** Netlify environment, Hugo binary matching pinned version, git submodule availability.
- **Integration role:** Mirrors Makefile Hugo version; drives docs publication pipeline.
- **Risks:** Version skew with Makefile comment warns to keep synchronized; missing submodule init breaks theme.
- **Study notes:** Preview and branch deploys set base URL from `$DEPLOY_PRIME_URL`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/runtime.go`
- **Purpose:** Runtime lifecycle and module compile/instantiate/close orchestration.
- **Important symbols/config:**
  - `Runtime` interface: instantiate, compile, host builder, close, module lookup.
  - Constructor path chooses engine (`compiler`/`interpreter`/auto) and optional shared cache engine.
  - `runtime` struct tracks store, config flags, atomic `closed` state.
  - `CompileModule`: decode/validate/build memory defs/listeners/module ID/engine compile.
  - `InstantiateModule`: build sys context, name resolution, store instantiate, start-function execution and `sys.ExitError` handling.
- **Dependencies:** internal engines (`wazevo`, interpreter), wasm store/engine, context experimental hooks, sys/package error model.
- **Integration role:** Execution core tying together `config.go`, `builder.go`, `cache.go`, and internal wasm engine.
- **Risks:** Runtime close state is atomic but callers still need external coordination for higher-level lifecycle; start function side effects/errors can close modules early; type assertions on `CompiledModule`/`ModuleConfig` assume wazero-native objects.
- **Study notes:** Close semantics differ based on cache usage: engine is closed with runtime only when not cache-shared.

