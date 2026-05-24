# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/reflect_go1_19.go

Source group: `group-034955-c39afcaba7d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/.editorconfig`
- **Purpose:** Editor normalization for vendored `mapstructure` sources.
- **Important config:** UTF-8, LF, final newline, trim trailing whitespace; default 4-space indent; tabs for `*.go` and Makefiles; 2-space for Nix/YAML lint/devenv files.
- **Dependencies:** EditorConfig-compatible tooling.
- **Integration role:** Keeps formatting consistent for upstream-style development and local patching.
- **Risks:** Mixed indent rules (tabs in Go, spaces elsewhere) can cause noisy diffs if editor misconfigured.
- **Study notes:** Confirms Go formatting expectations align with `gofmt` + tab indentation.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/.envrc`
- **Purpose:** Direnv bootstrap for reproducible dev shell.
- **Important config/symbols:** `DIRENV_WARN_TIMEOUT=20s`; `eval "$(devenv direnvrc)"`; `use devenv`.
- **Dependencies:** `direnv`, `devenv`.
- **Integration role:** Auto-loads Nix-based toolchain when entering repo.
- **Risks:** Environment setup silently depends on external tools being installed.
- **Study notes:** Useful only for upstream development, not runtime library behavior.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/.gitignore`
- **Purpose:** Ignore build artifacts and local devenv state.
- **Important config:** Ignores `/bin`, `/build`, `/var`, `.devenv*`, `.direnv`, local devenv overrides.
- **Dependencies:** Git ignore semantics.
- **Integration role:** Prevents committing local/generated files in vendored subtree.
- **Risks:** Minimal; standard hygiene.
- **Study notes:** Confirms this subtree carries upstream development metadata.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/.golangci.yaml`
- **Purpose:** Lint/format policy for upstream project.
- **Important config:** Enables `govet`, `ineffassign`, `nolintlint`; disables `errcheck`, `staticcheck`, `unused`; formatters include `gofmt/gofumpt/goimports/gci`; rewrites `interface{}` -> `any`; excludes `internal/`.
- **Dependencies:** `golangci-lint` formatter/linter ecosystem.
- **Integration role:** Defines contributor-quality gates.
- **Risks:** Disabled `staticcheck`/`unused` may allow subtle issues; excluding `internal/` reduces coverage.
- **Study notes:** Style decision to modernize types (`any`) is explicit.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/CHANGELOG.md`
- **Purpose:** Historical release notes (v1.x); warns v2 updates moved to GitHub Releases.
- **Important items:** Additions like `ErrorUnset`, `IgnoreUntaggedFields`, `OrComposeDecodeHookFunc`; multiple decode correctness fixes.
- **Dependencies:** None (documentation).
- **Integration role:** Useful to track behavioral shifts that may impact downstream decode semantics.
- **Risks:** Not authoritative for v2+ changes per warning banner.
- **Study notes:** Many fixes are around hooks, squash/remain behavior, pointer/time handling.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/LICENSE`
- **Purpose:** MIT license grant/disclaimer.
- **Important config/symbols:** Standard MIT terms, attribution to Mitchell Hashimoto.
- **Dependencies:** None.
- **Integration role:** Governs redistribution in vendored Podman test tooling.
- **Risks:** Compliance requires preserving copyright/license text.
- **Study notes:** Permissive license, low legal friction.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/README.md`
- **Purpose:** Project overview, migration guidance from `mitchellh/mapstructure`, usage rationale.
- **Important symbols/config:** Import path `github.com/go-viper/mapstructure/v2`; migration `sed` snippet; optional temporary `replace` for v1.
- **Dependencies:** Go modules, pkg.go.dev docs.
- **Integration role:** Explains why this fork exists and compatibility expectations.
- **Risks:** Mentions API compatibility broadly; edge behaviors still changed across versions.
- **Study notes:** Core use case is dynamic map-to-struct decoding where schema is discovered incrementally.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/decode_hooks.go`
- **Purpose:** Decode hook framework + built-in hook library for common string/type conversions.
- **Important symbols/config:**
  - Hook typing/execution: `typedDecodeHook`, `cachedDecodeHook`, `DecodeHookExec`.
  - Composition: `ComposeDecodeHookFunc`, `OrComposeDecodeHookFunc`.
  - Built-ins: string->duration/time/location/URL/IP/CIDR/netip/basic numerics/bool/complex; `TextUnmarshallerHookFunc`; `WeaklyTypedHook`; `RecursiveStructToMapHookFunc`.
- **Dependencies:** `reflect`, `strconv`, `time`, `net`, `netip`, `url`, `encoding`; error wrappers from `errors.go`.
- **Integration role:** Plugs into `DecoderConfig.DecodeHook` in `mapstructure.go` to transform input before assignment.
- **Risks:**
  - Invalid hook signatures fail at runtime (`invalid decode hook signature`).
  - `OrComposeDecodeHookFunc` concatenates raw error strings; with no hooks can return empty-message error.
  - Hook ordering materially changes output.
- **Study notes:** `StringToWeakSliceHookFunc` preserves pre-v2 permissive behavior; strictness moved into default v2 hooks.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/devenv.lock`
- **Purpose:** Pin Nix/devenv dependency graph.
- **Important config:** Locked revisions for `cachix/devenv`, `devenv-nixpkgs`, `git-hooks.nix`, `gitignore.nix`, `flake-compat`; `version: 7`.
- **Dependencies:** Nix flakes ecosystem / GitHub sources.
- **Integration role:** Reproducible developer environment for upstream maintenance.
- **Risks:** Lock drift vs tooling versions; timestamps/revs may age quickly.
- **Study notes:** Not used by runtime library consumers.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/devenv.nix`
- **Purpose:** Minimal dev environment declaration.
- **Important config:** Enables Go language tooling; adds `golangci-lint`.
- **Dependencies:** `pkgs` from Nix/devenv.
- **Integration role:** Supports lint/test workflows for contributors.
- **Risks:** Sparse package list may require ad-hoc tooling outside devenv.
- **Study notes:** Confirms linter-first maintenance posture.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/devenv.yaml`
- **Purpose:** Devenv input wiring.
- **Important config:** `nixpkgs` points to `github:cachix/devenv-nixpkgs/rolling`.
- **Dependencies:** Devenv schema + remote nixpkgs channel.
- **Integration role:** Feeds lock/update process and shell environment.
- **Risks:** Rolling channel implies potential churn when lock is refreshed.
- **Study notes:** Lockfile is the real reproducibility anchor; YAML is intent.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/errors.go`
- **Purpose:** Public and internal error taxonomy + normalization wrappers.
- **Important symbols/config:**
  - Public interfaces/types: `Error`, `DecodeError`, `ParseError`, `UnconvertibleTypeError`.
  - Wrapper helpers: `wrapStrconvNumError`, `wrapUrlError`, `wrapNetParseError`, `wrapTimeParseError`, `wrapNetIP*`, `wrapTimeParseDurationError`, `wrapTimeParseLocationError`.
- **Dependencies:** `reflect`, `strconv`, `time`, `net`, `url`, string-based error adaptation.
- **Integration role:** Used across decode/hook flows to produce stable, `errors.As`/`errors.Unwrap`-friendly messages.
- **Risks:** Some wrappers rely on string-prefix matching of upstream error text, which is brittle across Go versions.
- **Study notes:** `DecodeError` carries field path context; critical for debugging nested decode failures.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/mapstructure.go`
- **Purpose:** Core decoder implementation (map/struct/slice/array/pointer/primitives), config model, metadata tracking, tag handling, weak typing.
- **Important symbols/config:**
  - API: `Decode`, `WeakDecode`, `DecodeMetadata`, `WeakDecodeMetadata`, `NewDecoder`, `Decoder.Decode`.
  - Config: `DecoderConfig` (hooks, weak typing, squash/deep/remain, tag options, map key matching, unmarshaler controls, error modes).
  - Extension points: `DecodeHookFunc*`, `Unmarshaler`, `MatchName`, `MapFieldName`.
  - Metadata: `Metadata{Keys, Unused, Unset}`.
  - Internals: `decode*` family and tag parsing helpers.
- **Dependencies:** heavy `reflect`; `encoding/json.Number`; internal `github.com/go-viper/mapstructure/v2/internal/errors` for joined-error behavior; hook cache from `decode_hooks.go`.
- **Integration role:** Main engine likely used transitively by config stacks (e.g., Viper-like flows) inside vendored tooling.
- **Risks:**
  - Reflection complexity increases edge-case risk (typed nils, pointer/addressability, embedded squash semantics).
  - Weak conversion modes may hide data-quality issues.
  - Multi-tag behavior (`TagName` comma list) and name matching can produce surprising field resolution if misconfigured.
- **Study notes:** Field-path-rich errors and metadata are key for diagnostics; `DisableUnmarshaler` can force generic decode path when custom unmarshal logic is undesired.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/reflect_go1_19.go`
- **Purpose:** Backport helper for comparability checks on Go <1.20.
- **Important symbols/config:** `isComparable(v reflect.Value) bool` under build tag `!go1.20`.
- **Dependencies:** `reflect`.
- **Integration role:** Used by array decode logic to decide when zero-value comparability checks are safe.
- **Risks:** Struct branch currently returns `false` immediately inside loop, making subsequent per-field checks unreachable; this can force conservative behavior for structs on pre-1.20 builds.
- **Study notes:** Compare with Go 1.20 variant for intended semantics.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-viper/mapstructure/v2/reflect_go1_20.go`
- **Purpose:** Go 1.20+ comparability helper.
- **Important symbols/config:** `isComparable` delegates to `v.Comparable()`; build tag `go1.20`.
- **Dependencies:** `reflect` with Go 1.20 API.
- **Integration role:** Simplifies/modernizes comparability check used in decode paths.
- **Risks:** None significant; relies on standard library contract.
- **Study notes:** Indicates transitional compatibility layer; TODO suggests removing legacy split when old Go support is dropped.

