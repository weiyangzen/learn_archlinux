# Research: sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/fox-check-none.xz

Source group: `group-037423-1370b60f5bb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/.gitignore`
- **Purpose:** Excludes generated docs, build artifacts, test binaries, profiling output, editor swap files, Windows executables, sample corpus files, and example output.
- **Important entries:** `README.html`, `TODO.html`, `cmd/gxz/gxz`, `cmd/xb/xb`, `*.test`, `*.out`, `*.exe`, `enwik8*`, `example.xz`.
- **Integration role:** Keeps vendored tree clean/reproducible by avoiding accidental commits of local build/test artifacts.
- **Risks:** Ignoring `enwik8*` and `example.xz` can hide useful benchmark/regression artifacts unless explicitly archived elsewhere.
- **Study notes:** Confirms repo has local tooling/docs workflows (`pandoc`, command binaries) not intended for source control.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/LICENSE`
- **Purpose:** BSD-style 3-clause license text for the `ulikunitz/xz` project.
- **Important terms:** Redistribution allowed in source/binary with notice retention; no endorsement using author name; standard “AS IS” warranty/liability disclaimer.
- **Integration role:** Governs legal use of this vendored dependency in `skopeo`.
- **Risks:** Distribution packaging must preserve copyright + conditions in docs/materials.
- **Study notes:** License is permissive and typical for Go ecosystem vendored libs.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/README.md`
- **Purpose:** High-level package overview, API usage, CLI usage (`gxz`), and security positioning.
- **Important symbols/config:** `xz.NewWriter`, `xz.NewReader`; example uses stream compression/decompression via `io.Copy`.
- **Dependencies:** Pure Go implementation, no C dependency; links to pkg docs and advisories.
- **Integration role:** Primary developer-facing entrypoint for expected behavior and limitations.
- **Risks:** States API/perf maturity caveats; historical note that it may lag native `xz` tool in ratio/speed.
- **Study notes:** Explicitly distinguishes this codebase from upstream `xz` supply-chain incident (CVE-2024-3094).

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/SECURITY.md`
- **Purpose:** Security support and disclosure policy.
- **Important config/policy:** Supported line is `v0.5.x`; private reporting path via GitHub advisories workflow; issue tracker fallback; response target “at least 7 days.”
- **Integration role:** Defines how consumers should report vulnerabilities in the vendored component.
- **Risks:** Long response SLA may be slow for critical downstream response expectations.
- **Study notes:** Advisories are centralized on GitHub security advisories page.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/TODO.md`
- **Purpose:** Roadmap, release procedure checklist, and long-running engineering log.
- **Important symbols/config:** Planned milestones `v0.6`..`v1.0`; release process includes tests, version generation, tagging, and merge flow.
- **Dependencies/integration clues:** Mentions `gxz`, `xio`, fuzzing, `sync.Pool`, compatibility goals with `xz`, and multi-platform testing expectations.
- **Risks:** TODO shows unfinished optimization/security hardening trajectory; downstreams should not assume feature completeness from roadmap promises.
- **Study notes:** Log records security fix `v0.5.14` (CVE-2025-58058) and historical parser robustness issues, useful for threat-model context.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/bits.go`
- **Purpose:** Low-level binary helpers for little-endian integer encoding and uvarint read/write.
- **Important symbols:** `putUint32LE`, `putUint64LE`, `uint32LE`, `putUvarint`, `readUvarint`, `errOverflowU64`.
- **Dependencies:** Uses `io.ByteReader` for streaming varint decode.
- **Integration role:** Foundational utilities used by header/footer/index/block parsing and checksum serialization.
- **Risks:** Functions assume caller passes sufficiently sized slices; no bounds checks here.
- **Study notes:** `readUvarint` has explicit 10-byte overflow guards, critical to avoid malformed-stream integer overflow issues.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/crc.go`
- **Purpose:** Provides CRC hash wrappers with little-endian `Sum` output matching XZ wire format.
- **Important symbols:** `crc32Hash`, `crc64Hash`, `newCRC32`, `newCRC64`, `crc64Table`.
- **Dependencies:** Standard `hash`, `hash/crc32`, `hash/crc64`.
- **Integration role:** Used as pluggable checksum engines selected by stream flags.
- **Risks:** Nonstandard `Sum` byte-order behavior differs from default hash expectations; misuse outside format code could surprise callers.
- **Study notes:** CRC-64 uses ECMA polynomial per xz conventions.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/format.go`
- **Purpose:** Core XZ container format encode/decode logic for stream header/footer, block headers, filters, index records, and checksum/padding validation.
- **Important symbols/config:** `HeaderLen`, checksum flags (`None`, `CRC32`, `CRC64`, `SHA256`), `verifyFlags`, `newHashFunc`, `blockHeader`, `filter` interface, `readIndexBody`, `writeIndex`.
- **Dependencies:** `crc32`, `sha256`, `bytes`, `io`, plus local `lzma` package for filter handling.
- **Integration role:** Shared protocol layer consumed by reader/writer pipelines.
- **Risks:** Limited filter support (effectively LZMA2 only, count==1); malformed inputs still depend on callers for some size sanity; `MarshalBinary` contains panic paths for invariant violations (unsafe if invariants are externally influenced).
- **Study notes:** Includes interoperability tolerance for non-spec block-header padding lengths found “in the wild,” while still requiring zero bytes.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/fox-check-none.xz`
- **Purpose:** Binary sample fixture of compressed “quick brown fox” text with `None` check mode.
- **Important config clue:** Encodes stream behavior when checksum is disabled.
- **Dependencies/integration:** Likely used by tests/examples validating read paths for no-checksum streams.
- **Risks:** Binary fixture can go stale if format behavior changes; corruption may be hard to review in diffs.
- **Study notes:** Useful for regression tests across checksum-flag handling.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/fox.xz`
- **Purpose:** Binary sample fixture of the same text with normal checksum-enabled stream.
- **Important config clue:** Companion to `fox-check-none.xz` for comparing checksum modes.
- **Integration role:** Test vector for reader compatibility and writer output sanity.
- **Risks:** Same fixture drift risk; opaque binary content complicates code review.
- **Study notes:** Pairing with no-check fixture is valuable for differential tests.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/lzmafilter.go`
- **Purpose:** Implements XZ LZMA2 block filter metadata parsing and reader/writer construction.
- **Important symbols/config:** `lzmaFilterID=0x21`, `lzmaFilterLen=3`, `lzmaFilter{dictCap}`, `MarshalBinary`, `UnmarshalBinary`, `reader`, `writeCloser`, `last`.
- **Dependencies:** Local `lzma` package (`EncodeDictCap`, `DecodeDictCap`, `Reader2Config`, `Writer2Config`).
- **Integration role:** Concrete implementation of `filter` interface used by block header processing and filter pipelines.
- **Risks:** Dict capacity conversion `int64 -> int` can overflow on constrained platforms; guarded with `dc < 1` checks but still architecture-sensitive.
- **Study notes:** Enforces LZMA2-as-last-filter invariant through `last()` and higher-level validation.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/make-docs`
- **Purpose:** Shell helper to generate HTML docs from Markdown via `pandoc`.
- **Important commands:** Produces `README.html` and `TODO.html` with `doc/md.css`.
- **Dependencies:** Requires `pandoc` and stylesheet path.
- **Integration role:** Documentation build convenience, not runtime path.
- **Risks:** Script uses `set -x` only (no `set -e`), so failures may not stop subsequent commands.
- **Study notes:** Matches `.gitignore` entries for generated HTML.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/none-check.go`
- **Purpose:** Implements a no-op checksum hash for XZ `None` check type.
- **Important symbols:** `noneHash`, `newNoneHash`, `Size()==0`, `Sum` passthrough.
- **Dependencies:** `hash.Hash` interface.
- **Integration role:** Plugged via `newHashFunc(flags)` so block reader/writer can unify checksum handling without branch-heavy code.
- **Risks:** `BlockSize()==0`/`Size()==0` is intentional but can break generic hash assumptions if reused outside this context.
- **Study notes:** Simplifies pipelines by making “no checksum” behave like a valid hash object.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/reader.go`
- **Purpose:** Streaming XZ decompressor supporting multi-stream input and padding handling.
- **Important symbols/config:** `ReaderConfig{DictCap, SingleStream}`, `Reader`, `streamReader`, `blockReader`, `newStreamReader`, `readTail`, `errPadding`, `errUnexpectedData`.
- **Dependencies:** `format.go` primitives, `lzma` reader config, `xlog` debug hooks.
- **Integration role:** Public read API (`NewReader`, `Read`) consumed by downstream tools/libs requiring XZ decompression.
- **Risks:** Strict footer/index consistency checks can reject malformed but partially recoverable data; single-stream mode treats trailing bytes as hard error; padding/index parsing is security-critical.
- **Study notes:** Tracks block records then validates against index/footer, providing strong integrity checks beyond raw decompression.

## `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/writer.go`
- **Purpose:** Streaming XZ compressor with configurable LZMA2 parameters, checksum type, and block splitting.
- **Important symbols/config:** `WriterConfig` (`Properties`, `DictCap`, `BufSize`, `BlockSize`, `CheckSum`, `NoCheckSum`, `Matcher`), `fill`, `Verify`, `Writer`, `blockWriter`, `errNoSpace`.
- **Dependencies:** `lzma.Writer2Config`, format helpers for header/index/footer/block metadata.
- **Integration role:** Public write API (`NewWriter`, `Write`, `Close`) used to produce spec-compliant XZ streams.
- **Risks:** `Close` is mandatory to flush index/footer; missing close yields invalid stream. Large block/dictionary settings can increase memory pressure. Some invariants rely on panics/implicit assumptions in lower layers.
- **Study notes:** Implements block rollover on `errNoSpace`, records per-block sizes for index correctness, and supports checksum disable via `NoCheckSum` override.

