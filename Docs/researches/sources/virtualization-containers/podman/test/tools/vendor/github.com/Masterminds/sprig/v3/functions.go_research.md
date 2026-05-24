# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/functions.go

Source group: `group-034886-672f802fb477`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/.gitignore`
- **Purpose:** Ignores local dependency artifacts for Sprig development (`vendor/`, `.glide`).
- **Important symbols/configuration:** Legacy Glide-era ignore (`.glide`) plus vendored module dir.
- **Dependencies:** Tied to repository tooling history (Glide and vendoring).
- **Integration role:** Irrelevant at runtime; only affects source control hygiene.
- **Risks:** Minimal; may hide local vendor edits during standalone Sprig development.
- **Study notes:** Signals migration history from pre-modules tooling.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/CHANGELOG.md`
- **Purpose:** Version history for Sprig v1→v3, feature additions, dependency updates, and breaking behavior notes.
- **Important symbols/configuration:** Repeated warnings around `mergo` behavior changes; v3.3.0 adds `sha512sum`.
- **Dependencies:** Tracks `mergo`, `xstrings`, `semver`, `x/crypto`, `goutils` update impacts.
- **Integration role:** Critical for understanding template behavior differences across vendored versions.
- **Risks:** Upgrading Sprig without reading this can break merge behavior, casing behavior, crypto/date semantics.
- **Study notes:** Treat `mergo` compatibility as a primary regression checkpoint.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/LICENSE.txt`
- **Purpose:** MIT license text for Sprig.
- **Important symbols/configuration:** Standard permissive grant + warranty disclaimer.
- **Dependencies:** None.
- **Integration role:** Enables legal redistribution in Podman’s vendored tree.
- **Risks:** Must preserve notice in redistributions.
- **Study notes:** No code behavior implications.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/Makefile`
- **Purpose:** Minimal local test helpers.
- **Important symbols/configuration:** `GO111MODULE=on`; targets `test` and `test-cover`.
- **Dependencies:** Go toolchain; package-level tests.
- **Integration role:** Contributor convenience, not used by Podman runtime.
- **Risks:** Coverage target only runs `go test -cover .` (current package), not recursive.
- **Study notes:** Useful if validating local vendored modifications.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/README.md`
- **Purpose:** High-level usage and design principles for template functions.
- **Important symbols/configuration:** Must call `Funcs(...)` before template parse; notes on hermetic-style philosophy and `mergo` warning.
- **Dependencies:** Go `text/template`/`html/template`, `mergo`.
- **Integration role:** Consumer-facing contract for function behavior and intended scope.
- **Risks:** Principles say “no data retrieval,” but library includes DNS/env/time/random helpers (non-hermetic behavior exists).
- **Study notes:** Good source for intended API ergonomics and function-selection philosophy.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/crypto.go`
- **Purpose:** Crypto/hash/password/certificate/template helpers.
- **Important symbols/configuration:** `sha{1,256,512}sum`, `bcrypt`, `htpasswd`, `derivePassword`, key/cert generators (`genCA`, `genSelfSignedCert`, etc.), `encryptAES`/`decryptAES`.
- **Dependencies:** Go crypto stdlib, `golang.org/x/crypto/{bcrypt,scrypt}`, `github.com/google/uuid`.
- **Integration role:** Exposed through function map for templates that need hashing, keygen, cert generation, encryption.
- **Risks:** Error-to-string patterns hide failures; many helpers panic elsewhere via wrapper usage; AES-CBC lacks authentication; password key is zero-padded/truncated; `decryptAES` has no ciphertext length sanity checks.
- **Study notes:** Distinguish “must*” error-returning variants vs permissive string-returning behavior in template contexts.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/date.go`
- **Purpose:** Date/time formatting, parsing, duration formatting, unix epoch helpers.
- **Important symbols/configuration:** `date`, `dateInZone`, `dateModify`/`mustDateModify`, `toDate`/`mustToDate`, `durationRound`.
- **Dependencies:** Go `time`, `strconv`.
- **Integration role:** Enables inline temporal formatting/transforms in templates.
- **Risks:** Invalid inputs often silently fall back (`time.Now`, zero values, UTC fallback); pointer/time type handling varies by function.
- **Study notes:** Non-deterministic functions are later excluded by hermetic function maps.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/defaults.go`
- **Purpose:** Defaulting, emptiness semantics, JSON encode/decode, ternary utility.
- **Important symbols/configuration:** `dfault`, `empty`, `coalesce`, `all`, `any`, `fromJson`/`mustFromJson`, `toRawJson`.
- **Dependencies:** `reflect`, `encoding/json`, `math/rand` seed in `init`.
- **Integration role:** Core template resilience helpers for optional/unknown data.
- **Risks:** `empty` treats `false` and numeric `0` as empty (can surprise); non-`must` JSON helpers swallow errors.
- **Study notes:** Understanding `empty` semantics is key to interpreting many higher-level template expressions.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/dict.go`
- **Purpose:** Map/dictionary construction and manipulation helpers, deep copy, merge, deep key traversal.
- **Important symbols/configuration:** `dict`, `get/set/unset/hasKey`, `merge` vs `mergeOverwrite`, `dig`.
- **Dependencies:** `dario.cat/mergo`, `github.com/mitchellh/copystructure`.
- **Integration role:** Main structured-data manipulation layer for templates.
- **Risks:** `dig` uses unchecked type assertions and may panic on wrong shapes; non-`must` merge returns empty string on error (error masking).
- **Study notes:** `mergo` behavior/version compatibility is historically sensitive (see changelog/readme).

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/doc.go`
- **Purpose:** Package-level GoDoc.
- **Important symbols/configuration:** Documents `FuncMap()` usage and argument-order reversals for pipe ergonomics.
- **Dependencies:** None directly.
- **Integration role:** Developer orientation for API expectations.
- **Risks:** Documentation can lag implementation details.
- **Study notes:** Confirms intended template-first API design.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/functions.go`
- **Purpose:** Central registry wiring all helpers into template function maps.
- **Important symbols/configuration:** `FuncMap`, `TxtFuncMap`, `HtmlFuncMap`, `Hermetic*FuncMap`, `genericMap`, `nonhermeticFunctions`.
- **Dependencies:** Internal files plus external libs (`goutils`, `xstrings`, `decimal`, stdlib).
- **Integration role:** Primary integration surface; consumers use this map, not individual files directly.
- **Risks:** Backward-compat aliases and duplicate names increase behavioral surface; hermetic filtering is name-based and must stay synced with map additions.
- **Study notes:** This is the best index to locate function name → implementation mapping.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/list.go`
- **Purpose:** Generic list/slice utilities using reflection.
- **Important symbols/configuration:** `push/prepend`, `first/last/rest/initial`, `uniq`, `without`, `has`, `slice`, `concat`, `chunk`.
- **Dependencies:** `reflect`, `sort`, `math`.
- **Integration role:** Enables templated manipulation across typed slices/arrays without pre-conversion.
- **Risks:** Many functions panic via wrappers on wrong types; reflection-heavy operations copy data and may be costly for large lists; unchecked indices in `slice`.
- **Study notes:** Prefer `must*` variants when template error handling should be explicit.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/network.go`
- **Purpose:** DNS lookup helper.
- **Important symbols/configuration:** `getHostByName` returns random entry from `net.LookupHost`.
- **Dependencies:** `net`, `math/rand`.
- **Integration role:** Non-hermetic template helper for runtime resolution.
- **Risks:** Ignores lookup errors; can panic on empty results (`rand.Intn(0)`); nondeterministic output.
- **Study notes:** Explicit TODO acknowledges missing error handling.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/numeric.go`
- **Purpose:** Numeric conversion, arithmetic, ranges/sequences, rounding, decimal math helpers.
- **Important symbols/configuration:** `toInt*`, `max/min`, `until/untilStep`, `round`, `toDecimal`, `seq`, `execDecimalOp`.
- **Dependencies:** `spf13/cast`, `shopspring/decimal`, `math`.
- **Integration role:** Supplies template-safe arithmetic and formatting conversions.
- **Risks:** Conversion fallbacks may hide bad input; `seq` behavior changes by argument count and sign can be non-obvious.
- **Study notes:** Decimal-backed float ops mitigate some binary float drift versus plain float math.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/reflect.go`
- **Purpose:** Runtime type/kind inspection helpers for template logic.
- **Important symbols/configuration:** `typeOf/typeIs/typeIsLike`, `kindOf/kindIs`.
- **Dependencies:** `reflect`, `fmt`.
- **Integration role:** Enables conditional template behavior based on dynamic value shapes.
- **Risks:** `kindOf` calls `reflect.ValueOf(src).Kind()` and can panic on `nil`.
- **Study notes:** Use with nil guards in templates where possible.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/regex.go`
- **Purpose:** Regex match/find/replace/split helpers and `must*` variants.
- **Important symbols/configuration:** Non-`must` variants use `MustCompile` and may panic; `must*` compile safely and return errors.
- **Dependencies:** Go `regexp`.
- **Integration role:** String pattern processing within templates.
- **Risks:** Panic risk for invalid patterns in non-`must` functions; potential expensive regex on untrusted input.
- **Study notes:** Choose `mustRegex*` in strict rendering paths.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/semver.go`
- **Purpose:** Semantic version parsing and constraint checking wrappers.
- **Important symbols/configuration:** `semverCompare`, `semver`.
- **Dependencies:** `github.com/Masterminds/semver/v3`.
- **Integration role:** Enables template gating by version constraints.
- **Risks:** Input parse failures return errors; caller behavior depends on function variant used from map.
- **Study notes:** Good for declarative feature gates in generated configs.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/strings.go`
- **Purpose:** String encoding, casing, formatting, tokenization, joining, substring helpers.
- **Important symbols/configuration:** `b64/b32` encode/decode, random string funcs, `quote/squote`, `indent/nindent`, `split/splitn`, `substring`.
- **Dependencies:** `goutils`, stdlib `strings/base64/base32/reflect`.
- **Integration role:** Largest template text-processing toolkit.
- **Risks:** Decode helpers return error text as normal string (error ambiguity); substring/slicing is byte-based, not rune-safe for multibyte UTF-8.
- **Study notes:** Several functions intentionally reverse parameter order for pipeline ergonomics.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/Masterminds/sprig/v3/url.go`
- **Purpose:** URL parse/join helpers via dict representation.
- **Important symbols/configuration:** `urlParse`, `urlJoin`, internal `dictGetOrEmpty`.
- **Dependencies:** `net/url`, `reflect`.
- **Integration role:** Allows template-driven decomposition/recomposition of URLs.
- **Risks:** Panics on wrong dict value types; `urlJoin` ignores `hostname` field (uses `host`); userinfo parsing may fail and panic.
- **Study notes:** Expected dict schema is strict string-typed keys (`scheme`, `host`, `path`, `query`, `opaque`, `fragment`, `userinfo`).

