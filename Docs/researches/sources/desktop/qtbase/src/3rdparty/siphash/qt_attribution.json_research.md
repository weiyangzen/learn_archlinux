# Research: sources/desktop/qtbase/src/3rdparty/siphash/qt_attribution.json

Source group: `group-014041-8c88b62aeda9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/siphash/qt_attribution.json`

**Purpose**
- Qt attribution manifest for the vendored SipHash implementation used by Qt Core (`QHash` path per `QtUsage`).

**Important Symbols / Configuration**
- Identifiers: `Id: "siphash"`, `Name: "SipHash Algorithm"`, `QDocModule: "qtcore"`.
- Source mapping: `Files: "siphash.cpp"`.
- Provenance pinning: `PURL` points to GitHub commit `adcbf09b...`.
- License metadata: `CC0-1.0`, plus explicit copyright list.
- Supply-chain note: `Comment: "no relevant CPE found"`.

**Dependencies / Integration Role**
- Integrates with Qt’s third-party compliance and documentation pipeline (license/provenance reporting).
- Links this vendored code to Qt Core usage (hashing in `QHash`).

**Risks**
- If `DownloadLocation`/`PURL` drift from actual vendored content, provenance audits can become inconsistent.
- “No relevant CPE” can reduce automated vulnerability matching coverage.

**Study Notes**
- Treat this file as compliance metadata, not runtime logic.
- When auditing updates, verify commit pin, license ID, and copyright block stay aligned with `siphash.cpp`.


## FILE: `sources/desktop/qtbase/src/3rdparty/siphash/siphash.cpp`

**Purpose**
- Inlined SipHash implementation adapted for Qt hashing internals, with separate 64-bit and 32-bit variants and a common `siphash(...)` entry point.
- Explicit performance-oriented choice: SipHash-1-2 default (`cROUNDS=1`, `dROUNDS=2`) instead of standard 2-4.

**Important Symbols / Configuration**
- Macro core:
- `ROTL(x,b)` rotation primitive.
- `SIPROUND` mixing round macro (defined twice: 64-bit and 32-bit tuned constants).
- 64-bit engine: `template <int cROUNDS=2, int dROUNDS=4> struct SipHash64`.
- 32-bit engine: `template <int cROUNDS=2, int dROUNDS=4> struct SipHash32`.
- Platform selection:
- `using SipHash = std::conditional_t<sizeof(void *) == 8, SipHash64<...>, SipHash32<...>>;`
- Exported internal routine in this TU:
- `static size_t siphash(const uint8_t *in, size_t inlen, size_t seed, size_t seed2)`.
- Compiler/perf annotations:
- `DECL_HOT_FUNCTION` (`__attribute__((hot))` on GNU),
- `Q_NEVER_INLINE`,
- `Q_ASSERT`, `Q_FALLTHROUGH`.

**Dependencies**
- QtCore headers: `qassert.h`, `qcompilerdetection.h`, `qendian.h`.
- Standard: `<cstdint>`, `std::conditional_t`.
- Uses `qFromUnaligned<T>` for unaligned block reads.

**Integration Role**
- Third-party algorithm implementation embedded into Qt base for hash computation paths (attribution states `QHash` usage).
- File-local implementation (unnamed namespace + `static` function) indicates internal linkage, intended as a private utility.

**Risks**
- Security/performance tradeoff: default SipHash-1-2 is faster but weaker than SipHash-2-4 against advanced collision attacks.
- Portability/determinism considerations: behavior depends on pointer size (32/64-bit path split), affecting cross-arch hash reproducibility.
- Macro-heavy implementation (`SIPROUND`) can hinder debugging and static analysis clarity.
- `SipHash32` constructor shadows member names (`uint k0 = seed; uint k1 = seed2;`), which is harmless here but maintainability-confusing.

**Study Notes**
- Data flow is: init state with seeds + length marker (`b`) -> process aligned blocks (`addBlock`) -> fold tail bytes (`finalize`) -> final XOR output.
- Tail handling is branch-based (`switch`) with `Q_FALLTHROUGH`, mirroring reference-style SipHash packing.
- Useful audit targets: round-count defaults, seed origin/entropy at call sites, and any assumptions about hash stability across architectures.

