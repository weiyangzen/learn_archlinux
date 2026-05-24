# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/punycode.go

Source group: `group-035830-0d33dca28d6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [`sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/idna.go`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/idna.go)
- **Purpose:** Main IDNA2008/UTS#46 processing engine: profile configuration, mapping/validation pipeline, label iteration, bidi/joiner/hyphen/STD3 checks, and ASCII/Unicode conversion orchestration.
- **Important symbols/config:** `Option` + `Profile`; presets `Punycode`, `Lookup`, `Display`, `Registration`; `transitionalLookup = false`; `unicode16` gate (`unicode.Version >= "16.0.0"`) and `code16` for version-specific error codes; `process` as central algorithm; `validateAndMap`, `validateRegistration`, `validateLabel`, `validateFromPunycode`; `labelIter`; joiner FSM (`joinState`, `joinStates`).
- **Dependencies:** Stdlib `fmt`, `strings`, `unicode`, `utf8`; `golang.org/x/text/secure/bidirule`, `unicode/bidi`, `unicode/norm`; internal punycode (`encode`/`decode`) and trie metadata (`trie`, `info`, categories).
- **Integration role:** Public entrypoint for callers (`ToASCII`, `ToUnicode`, `New(...)`), with policy profiles for lookup/display/registration; bridges raw punycode and generated Unicode classification tables.
- **Risks:** Returns partially processed output even on error (caller must check `error`); behavior changes across Unicode versions (`unicode16`); security-sensitive checks are option-dependent (weak profiles may accept problematic labels); generated vendor code can drift from upstream security/spec updates.
- **Study notes:** Trace `process`: map → strip leading dots → split labels → decode `xn--` → per-label validation → bidi pass → punycode encode (if needed) → DNS length checks.

### FILE 2: [`sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/punycode.go`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/punycode.go)
- **Purpose:** RFC 3492 punycode codec implementation used by IDNA labels.
- **Important symbols/config:** Constants `base`, `damp`, `initialBias`, `initialN`, `skew`, `tmin`, `tmax`; `decode`, `encode`; overflow-safe `madd`; bias adaptation `adapt`; digit conversion helpers; `punyError` mapping to IDNA error codes.
- **Dependencies:** `math`, `strings`, `utf8`; shared package symbols `labelError`, `code16`, `unicode16`.
- **Integration role:** Called by `idna.go` when decoding A-labels (`xn--...`) and emitting ASCII labels from Unicode.
- **Risks:** Integer-overflow and malformed-input paths are carefully guarded, but correctness depends on these guards; Unicode-16-specific replacement-character rejection in `encode` affects behavior compatibility.
- **Study notes:** Compare loops in `decode`/`encode` directly to RFC sections 6.2/6.3; verify how bias evolution (`adapt`) controls emitted digits.

### FILE 3: [`sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/trie.go`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/trie.go)
- **Purpose:** Sparse trie block lookup helper for rune classification/mapping tables.
- **Important symbols/config:** `valueRange`, `sparseBlocks`, global `idnaSparse`; `trie = &idnaTrie{}` initialized without forcing full table linkage; `lookup` uses binary search over per-block ranges and stride encoding in header.
- **Dependencies:** Generated arrays `idnaSparseValues`, `idnaSparseOffset`; `idnaTrie` type from companion generated files.
- **Integration role:** Low-level data access layer backing `trie.lookupString(...)`, which higher-level validators/mappers call heavily.
- **Risks:** Entirely table-driven; generator/data mismatch would produce silent misclassification; compact encoding reduces readability and auditability.
- **Study notes:** Understand header packing (`value` as stride, `lo` as range count) before debugging any classification anomalies.

### FILE 4: [`sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/trieval.go`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/idna/trieval.go)
- **Purpose:** Bitfield schema for interpreting trie lookup values (`info`) and mapping them to IDNA categories/attributes.
- **Important symbols/config:** `info` masks/shifts (`catSmallMask`, `catBigMask`, `indexShift`, `xorBit`, `inlineXOR`, `joinShift`, `attributesMask`, `mayNeedNorm`); `category` enums (`mapped`, `deviation`, `valid*`, `disallowed*`, `ignored`); join types (`joiningL/D/T/R`, derived join markers); helpers `isMapped`, `category`, `joinType`, `isModifier`, `isViramaModifier`.
- **Dependencies:** No external imports; tightly coupled to generated trie/table generator output and runtime logic in `idna.go`.
- **Integration role:** Core contract layer translating compact trie values into semantic decisions for mapping, normalization triggers, bidi/joiner checks, and error paths.
- **Risks:** Magic-bit protocol is brittle: any generator/runtime mismatch can break behavior in subtle ways; constants like `validNV8/validXV8` imply version nuance that must stay aligned with Unicode data updates.
- **Study notes:** Keep a quick reference of bit layout; most runtime behavior in `idna.go` is driven by `info.category()` + `Profile.simplify()`.

