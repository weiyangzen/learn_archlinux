# Research: sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/CHANGELOG.md

Source group: `group-035257-80ed1696e729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/.editorconfig`
- **Purpose:** Editor behavior policy for contributors to `slim-sprig`.
- **Important config:** `root=true`; default tabs (`indent_style=tab`, `indent_size=8`); UTF-8; trim trailing whitespace; enforce final newline.
- **Format overrides:** `*.md,*.yml,*.yaml,*.json` use 2-space indentation.
- **Integration role:** Dev-only hygiene; does not affect runtime behavior.
- **Risks:** Mixed tab/space rules can still produce diffs if editors ignore EditorConfig.
- **Study notes:** Confirms project expects Go-style tabs but docs/config files in spaces.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/.gitattributes`
- **Purpose:** Git text normalization.
- **Important config:** `* text=auto`.
- **Dependencies:** Git attributes handling.
- **Integration role:** Helps cross-platform line-ending consistency in vendored code.
- **Risks:** Minimal; only line-ending normalization behavior differences.
- **Study notes:** No binary/file-type exceptions defined.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/.gitignore`
- **Purpose:** Ignore local dependency artifacts.
- **Important config:** ignores `vendor/` and `.glide`.
- **Integration role:** Legacy repo-maintenance only.
- **Risks:** None for Podman runtime; relevant only if developing this vendored library directly.
- **Study notes:** Presence of `.glide` shows historical pre-modules tooling.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/CHANGELOG.md`
- **Purpose:** Historical release record for `sprig/slim-sprig` behavior and dependency shifts.
- **Important symbols/topics:** function additions (`dig`, `chunk`, regex/date/math/json helpers), hermetic/non-hermetic evolution, semver handling changes, crypto behavior changes.
- **Dependencies highlighted:** `goutils`, `semver`, `mergo`, `xstrings`, `x/crypto`; includes security advisory reference for `goutils`.
- **Integration role:** Key source for version-risk assessment in vendored dependency audits.
- **Risks:** Mentions known dependency breakage windows (notably `mergo` behavior change) and semantic differences across major versions.
- **Study notes:** Useful for mapping template-function behavior regressions to version bumps.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/LICENSE.txt`
- **Purpose:** License terms.
- **Important config:** MIT license grant with warranty disclaimer.
- **Integration role:** Legal basis for vendoring/distribution inside Podman tree.
- **Risks:** Compliance risk only if attribution text is removed.
- **Study notes:** Standard permissive license, low legal friction.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/README.md`
- **Purpose:** Project positioning and usage entrypoint.
- **Important symbols/config:** `sprig.FuncMap()` must be attached before parsing templates; emphasizes >100 template functions.
- **Dependencies:** Go `html/template`; hosted docs pages.
- **Integration role:** Defines intended API surface and design principles (formatting/layout helpers, avoid data fetching, avoid overriding core template funcs).
- **Risks:** Principle-level doc may diverge from actual vendored implementation over time.
- **Study notes:** Confirms this fork is “lighter” than upstream Sprig by trimming non-stdlib/heavy features.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/Taskfile.yml`
- **Purpose:** Minimal task runner config.
- **Important config:** `task test` runs `go test -v .`; default task delegates to `test`.
- **Dependencies:** `task` CLI and Go toolchain.
- **Integration role:** Local validation workflow for this module.
- **Risks:** Only tests package root (`.`), not recursive module-wide suite.
- **Study notes:** Good quick sanity check, not comprehensive CI matrix.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/crypto.go`
- **Purpose:** Hash helpers exposed to templates.
- **Important symbols:** `sha256sum`, `sha1sum`, `adler32sum`.
- **Dependencies:** stdlib `crypto/sha1`, `crypto/sha256`, `hash/adler32`, `encoding/hex`.
- **Integration role:** Wired into `genericMap` as string transform functions.
- **Risks:** `sha1` is cryptographically weak; acceptable for non-security template formatting but dangerous if misused for security decisions.
- **Study notes:** All outputs are deterministic string encodings.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/date.go`
- **Purpose:** Date/time formatting, parsing, arithmetic, and relative-duration helpers.
- **Important symbols:** `date`, `dateInZone`, `htmlDate*`, `dateModify`, `mustDateModify`, `dateAgo`, `duration`, `durationRound`, `toDate`, `mustToDate`, `unixEpoch`.
- **Dependencies:** stdlib `time`, `strconv`.
- **Integration role:** Registered under multiple template aliases (`date_in_zone`, `must_date_modify`, etc.) in `genericMap`.
- **Risks:** silent fallback behaviors (`date` defaults to `time.Now`; invalid zone falls back to UTC; parse failures often zero-value or unchanged date) can hide data issues.
- **Study notes:** `durationRound` uses rough month/year constants (30d/365d), suitable for display not precision calendrical logic.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/defaults.go`
- **Purpose:** Defaulting, emptiness semantics, JSON encode/decode helpers, ternary.
- **Important symbols:** `dfault`, `empty`, `coalesce`, `all`, `any`, `fromJson`/`mustFromJson`, `toJson`/`toPrettyJson`/`toRawJson` plus `must*`, `ternary`.
- **Dependencies:** `reflect`, `encoding/json`, `bytes`, `strings`, `math/rand`, `time`.
- **Integration role:** Core template control/serialization helpers; also seeds global RNG in `init()`.
- **Risks:** many non-`must` helpers swallow errors; `toRawJson` panics on marshal failure; global `rand.Seed` affects process-wide PRNG determinism.
- **Study notes:** `empty` behavior defines semantics across many other functions (`default`, `coalesce`, `compact`, etc.).

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/dict.go`
- **Purpose:** Map/dictionary construction and manipulation utilities.
- **Important symbols:** `dict`, `get`, `set`, `unset`, `hasKey`, `pluck`, `keys`, `pick`, `omit`, `values`, `dig`.
- **Dependencies:** Internal helper `strval`; Go map operations.
- **Integration role:** Provides template-friendly mutable map API and nested lookup (`dig`).
- **Risks:** heavy type assertions in `dig`/`digFromDict` can panic on malformed paths or non-map intermediate values.
- **Study notes:** `dict` tolerates odd arg counts by assigning `""` for missing value.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/doc.go`
- **Purpose:** Package-level documentation for GoDoc.
- **Important symbols/config:** usage pattern `templates.New(...).Funcs(sprig.FuncMap())` before parsing.
- **Integration role:** Public API orientation and argument-order rationale for pipelining.
- **Risks:** points to upstream Sprig docs URL, which may not match slim fork exactly.
- **Study notes:** Confirms intentional argument-order reversal in several helpers.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/functions.go`
- **Purpose:** Central function registry and exported `FuncMap` APIs.
- **Important symbols:** `FuncMap`, `TxtFuncMap`, `HtmlFuncMap`, `GenericFuncMap`, `Hermetic*FuncMap`, `nonhermeticFunctions`, `genericMap`.
- **Dependencies:** stdlib template packages, `os`, `path/filepath`, `reflect`, `time`, plus all local helper files.
- **Integration role:** Main integration boundary used by consumers; every template function is exposed here.
- **Risks:** includes panic-prone wrappers; `strings.Title` is deprecated upstream in Go style guidance; hermetic filtering depends on manual `nonhermeticFunctions` list completeness.
- **Study notes:** `GenericFuncMap()` returns a copy, avoiding accidental mutation of global `genericMap`.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/list.go`
- **Purpose:** List/slice/array transforms for templates.
- **Important symbols:** `list`, `push/prepend`, `chunk`, `first/last/rest/initial`, `sortAlpha`, `reverse`, `compact`, `uniq`, `without`, `has`, `slice`, `concat`, plus `must*` variants.
- **Dependencies:** `reflect`, `sort`, `math`, `fmt`; `empty`, `toInt`.
- **Integration role:** Rich collection-processing layer used heavily in templating pipelines.
- **Risks:** many wrappers panic on wrong types; `reflect.TypeOf(x).Kind()` will panic for untyped `nil`; `slice` may panic for out-of-range indexes.
- **Study notes:** `must*` variants expose errors; non-`must` variants prioritize template convenience over strict safety.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/network.go`
- **Purpose:** DNS lookup helper.
- **Important symbol:** `getHostByName`.
- **Dependencies:** `net.LookupHost`, `math/rand`.
- **Integration role:** Exposed in function map; also marked non-hermetic.
- **Risks:** ignores lookup errors and can panic on empty result (`rand.Intn(len(addrs))` when `len==0`).
- **Study notes:** Random address selection makes outputs non-deterministic and environment-dependent.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/numeric.go`
- **Purpose:** Numeric conversion, arithmetic helpers, ranges/sequences, rounding.
- **Important symbols:** `toFloat64`, `toInt64`, `max/min`, `maxf/minf`, `until`, `untilStep`, `floor`, `ceil`, `round`, `toDecimal`, `seq`.
- **Dependencies:** `reflect`, `strconv`, `math`, `fmt`, `strings`.
- **Integration role:** Backs math/range template functions (`add`, `sub`, `seq`, `round`, etc.) registered in `functions.go`.
- **Risks:** conversion failures silently become `0`; float-to-int truncation; unsigned overflow clamps to `math.MaxInt64`; `seq` behavior can be non-obvious with step direction mismatches.
- **Study notes:** design favors permissive template rendering over strict type/error handling.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/reflect.go`
- **Purpose:** Introspection helpers for type/kind checks in templates.
- **Important symbols:** `typeIs`, `typeIsLike`, `typeOf`, `kindIs`, `kindOf`.
- **Dependencies:** stdlib `reflect`, `fmt`.
- **Integration role:** Enables conditional template logic based on runtime types.
- **Risks:** `kindOf` on nil interfaces may be fragile depending on call site values; string-based type matching is brittle across aliases/pointers.
- **Study notes:** `typeIsLike` explicitly handles pointer-to-target matching.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/regex.go`
- **Purpose:** Regex matching/find/replace/split helpers with panic and error-return variants.
- **Important symbols:** `regexMatch`, `mustRegexMatch`, `regexFind(All)`, `regexReplaceAll`, `regexReplaceAllLiteral`, `regexSplit`, `regexQuoteMeta`.
- **Dependencies:** stdlib `regexp`.
- **Integration role:** Template-level regex toolkit.
- **Risks:** non-`must` functions often use `regexp.MustCompile` and panic on invalid patterns; repeated compile per call may be expensive in hot templates.
- **Study notes:** `must*` variants are safer when template engine can handle returned errors.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/strings.go`
- **Purpose:** String encoding, formatting, quoting, splitting/joining, substring helpers.
- **Important symbols:** base64/base32 encode-decode, `quote/squote`, `cat`, `indent/nindent`, `replace`, `plural`, `strslice`, `strval`, `trunc`, `split/splitn`, `substring`.
- **Dependencies:** `encoding/base32/base64`, `strings`, `reflect`, `strconv`, `fmt`.
- **Integration role:** Core text manipulation layer for many template pipelines.
- **Risks:** `substring`/`trunc` index by bytes (not rune-safe for UTF-8 multibyte chars); decode failures return error text as normal string, which can mask failures.
- **Study notes:** `split`/`splitn` return maps with `_0`, `_1` keys for template access patterns.

## `sources/virtualization-containers/podman/vendor/github.com/go-task/slim-sprig/v3/url.go`
- **Purpose:** Convert URL string <-> dict representation for template manipulation.
- **Important symbols:** `urlParse`, `urlJoin`, helper `dictGetOrEmpty`.
- **Dependencies:** `net/url`, `reflect`, `fmt`.
- **Integration role:** Exposed as `urlParse`/`urlJoin` in function map to support URL decomposition/recomposition in templates.
- **Risks:** panics on parse errors and on non-string dict field types; strict key-type expectations can fail with loosely typed template data.
- **Study notes:** `userinfo` is round-tripped via parsing synthetic URL (`proto://...@host`) to rebuild `url.Userinfo`.

