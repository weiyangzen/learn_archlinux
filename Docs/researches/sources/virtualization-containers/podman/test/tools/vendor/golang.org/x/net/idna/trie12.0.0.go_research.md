# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/trie12.0.0.go

Source group: `group-035018-b200a3ba4c90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/go118.go`
- **Purpose:** Go 1.18+ build switch for IDNA lookup behavior.
- **Important symbols/configuration:** `const transitionalLookup = false` under `//go:build go1.18`.
- **Dependencies:** Consumed by profile initialization in `idna10.0.0.go` (`lookup.transitional`).
- **Integration role:** Changes default lookup from transitional to non-transitional on Go 1.18+.
- **Risks:** Behavioral drift across Go toolchains if consumers expect older transitional mapping (`ß -> ss`).
- **Study notes:** Tiny but high-impact compatibility toggle; compare with `pre_go118.go`.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/idna10.0.0.go`
- **Purpose:** Main IDNA/UTS#46 engine for `go1.10+` with profile-based mapping, validation, punycode conversion, and label checks.
- **Important symbols/configuration:**
  - API: `ToASCII`, `ToUnicode`, `New`, `Option` setters.
  - Preset profiles: `Punycode`, `Lookup`, `Display`, `Registration`.
  - Core pipeline: `(*Profile).process`.
  - Validation/mapping: `validateAndMap`, `validateRegistration`, `validateFromPunycode`, `validateLabel`.
  - Joiner FSM: `joinState`, `joinStates`.
- **Dependencies:**
  - Internal: generated trie/mapping data (`trie`, `info`, `appendMapping`, `decode/encode`).
  - External: `golang.org/x/text/secure/bidirule`, `golang.org/x/text/unicode/bidi`, `golang.org/x/text/unicode/norm`.
- **Integration role:** Central normalization/validation path used by vendored tools when handling internationalized domain names.
- **Risks:**
  - Returns partially processed strings on error by design (caller must not assume atomic failure).
  - Many defaults are profile/version-sensitive (`transitionalLookup`, DNS length checks, joiner checks).
  - Complex Unicode edge cases rely on generated tables; bad regeneration/version mismatch can silently alter behavior.
- **Study notes:** Key delta vs older file is bidi handling strategy and mapping signatures carrying `isBidi`.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/idna9.0.0.go`
- **Purpose:** Pre-Go1.10 variant of the same IDNA engine (`//go:build !go1.10`).
- **Important symbols/configuration:**
  - Same profile/options surface, but older internals.
  - `mapping` signature is simpler: `func(*Profile, string) (string, error)`.
  - `Lookup` defaults include `transitional: true` and `removeLeadingDots: true`.
  - `MapForLookup()` explicitly enables `RemoveLeadingDots(true)`.
- **Dependencies:** `bidirule` + `norm`; no direct dependency on `unicode/bidi` package.
- **Integration role:** Back-compat implementation for older compilers/runtimes.
- **Risks:**
  - Behavior differs from `idna10.0.0.go` (notably bidi processing and default lookup knobs).
  - Version-conditional behavior can produce different outputs for same input across builds.
- **Study notes:** Useful for understanding historical compatibility decisions and why modern file split exists.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/pre_go118.go`
- **Purpose:** Pre-Go1.18 counterpart of the transition toggle.
- **Important symbols/configuration:** `const transitionalLookup = true` with `//go:build !go1.18`.
- **Dependencies:** Read during `lookup` profile construction in `idna10.0.0.go`.
- **Integration role:** Keeps legacy transitional lookup default for older Go versions.
- **Risks:** Same domain input may resolve differently before/after Go 1.18 due to this single constant.
- **Study notes:** Together with `go118.go`, this is a clean compile-time behavior fork.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/punycode.go`
- **Purpose:** RFC 3492 Punycode encoder/decoder implementation.
- **Important symbols/configuration:**
  - Constants: `base`, `damp`, `initialBias`, `initialN`, `skew`, `tmin`, `tmax`.
  - Core funcs: `decode`, `encode`, `adapt`, `madd`, digit encode/decode helpers.
  - Error mapping: `punyError` returns `labelError` code `"A3"`.
- **Dependencies:** Uses `labelError` type from idna core; standard `math`, `strings`, `utf8`.
- **Integration role:** Called from IDNA profile processing when converting labels to/from `xn--` ACE form.
- **Risks:**
  - Overflow-sensitive arithmetic guarded via `madd`; mistakes here break correctness/security.
  - Hard limits (e.g., output length checks in decode) reject malformed/extreme labels.
- **Study notes:** Arithmetic intentionally uses `int32` semantics for deterministic behavior across 32/64-bit platforms.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/trie.go`
- **Purpose:** Sparse trie block lookup support for IDNA table data.
- **Important symbols/configuration:**
  - Types: `valueRange`, `sparseBlocks`.
  - Globals: `idnaSparse`, shared `trie = &idnaTrie{}`.
  - Method: `(*sparseBlocks).lookup` binary-searches range blocks.
- **Dependencies:** Generated arrays `idnaSparseValues`, `idnaSparseOffset` (elsewhere).
- **Integration role:** Low-level lookup primitive backing rune categorization/mapping in validation functions.
- **Risks:** Table/index corruption would produce wrong categories or zero values (misvalidation).
- **Study notes:** Designed to avoid unconditional linking of full tables unless used.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/trie12.0.0.go`
- **Purpose:** Pre-Go1.16 mapping expansion path for trie `info`.
- **Important symbols/configuration:** `func (c info) appendMapping(b []byte, s string) []byte` using legacy packed `mappings` slice layout (`length-prefixed` access).
- **Dependencies:** `info` bit fields, `mappings`, `xorData`, constants like `indexShift`, `xorBit`, `inlineXOR`.
- **Integration role:** Converts mapped/deviation runes into replacement bytes during `validateAndMap`.
- **Risks:** XOR/index logic is compact and error-prone; table format must match this decoder exactly.
- **Study notes:** Compare with Go1.16+ version to see table format evolution.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/trie13.0.0.go`
- **Purpose:** Go1.16+ `appendMapping` implementation using indexed mapping boundaries.
- **Important symbols/configuration:** Uses `mappingIndex[p]:mappingIndex[p+1]` instead of length-prefixed slice.
- **Dependencies:** Same core data model (`info`, `xorData`), plus `mappingIndex`.
- **Integration role:** Same functional role as `trie12.0.0.go`, selected by build tags.
- **Risks:** Build-tag split means generated table artifacts must remain consistent with selected decoder variant.
- **Study notes:** New layout likely improves lookup simplicity and/or table encoding efficiency.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/trieval.go`
- **Purpose:** Defines how trie `uint16` values are decoded into semantic IDNA properties.
- **Important symbols/configuration:**
  - Core type: `type info uint16`.
  - Bitfield constants: category bits, join bits, modifiers, `mayNeedNorm`, XOR/mapping markers.
  - Category enum (`valid`, `mapped`, `deviation`, `disallowed`, etc.) and join-type enum.
  - Helpers: `isMapped`, `category`, `joinType`, `isModifier`, `isViramaModifier`.
- **Dependencies:** Consumed across mapping/validation logic and `appendMapping` implementations.
- **Integration role:** Contract layer between generated trie tables and runtime IDNA algorithms.
- **Risks:** Any mismatch between generator and runtime interpretation breaks correctness globally.
- **Study notes:** This file is the key to reading all trie-driven decisions in `idna*.go`; treat as schema for encoded Unicode policy.

