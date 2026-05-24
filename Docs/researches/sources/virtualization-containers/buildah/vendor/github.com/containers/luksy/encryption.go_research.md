# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/encryption.go

Source group: `group-027641-1a89a9b88aab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/.cirrus.yml`
- Purpose: Cirrus CI pipeline for building and testing `luksy` with Go 1.23 on Debian.
- Important config: installs `bats`, `cryptsetup`, `golang-${GOVERSION}`; runs `make`; runs `go test -timeout 45m -v -cover`; reruns tests on a secondary arch (`386`, `arm`, `mips`, `mipsle`) when host arch matches.
- Dependencies: Debian apt packages, Go toolchain, Bats tests under `./tests`.
- Integration role: quality gate validating core Go tests plus Bats test subsets (`defaults`, `aes`).
- Risks: CI is distro/toolchain pinned (`go-1.23` path), so breakage likely if package naming/path changes; cross-arch rerun only covers specific host arches.
- Study notes: compare CI test subsets with `tests/` coverage to find untested ciphers/modes.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/.dockerignore`
- Purpose: excludes local build artifacts from Docker build context.
- Important symbols/config: `lukstool`, `lukstool.test`.
- Dependencies: Docker build context behavior.
- Integration role: prevents unnecessary binary/test artifacts from being copied into image build context.
- Risks: binary name in Makefile is `luksy`, not `lukstool`; ignore list may be stale.
- Study notes: reconcile artifact names with current build outputs.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/.gitignore`
- Purpose: standard Go-oriented ignore policy.
- Important config: ignores compiled binaries (`*.exe`, `*.so`, etc.), test binaries (`*.test`), coverage outputs (`*.out`), `go.work`.
- Dependencies: Go build/test conventions.
- Integration role: keeps generated artifacts out of VCS.
- Risks: does not explicitly ignore project-specific binary `luksy`; relies on pattern coverage elsewhere.
- Study notes: confirm whether repo policy prefers explicit binary ignores.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/LICENSE`
- Purpose: Apache License 2.0 legal terms for reuse/distribution.
- Important config: grants copyright/patent rights with notice/attribution obligations.
- Dependencies: downstream compliance processes.
- Integration role: governs vendoring and redistribution in `buildah` tree.
- Risks: missing NOTICE handling in downstream packaging can cause compliance issues.
- Study notes: check whether upstream `NOTICE` exists and how vendored license metadata is tracked.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/Makefile`
- Purpose: local build/test entrypoints.
- Important symbols/config: `all` builds `luksy`; `test` runs Go tests plus Bats; `clean` removes `luksy` and `luksy.test`.
- Dependencies: Go toolchain, `bats`, sources under `cmd/luksy` and package root.
- Integration role: same core steps CI uses (`make`, `go test`, `bats`).
- Risks: assumes `bats` installed; no separate lint/static-analysis targets.
- Study notes: map Make targets to CI scripts to detect drift.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/OWNERS`
- Purpose: ownership metadata for review/approval.
- Important config: single approver/reviewer `nalind`.
- Dependencies: org tooling that reads OWNERS files.
- Integration role: controls review routing and merge authority.
- Risks: single-maintainer bottleneck/availability risk.
- Study notes: check if vendor sync relies on upstream release process instead of direct PR flow.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/README.md`
- Purpose: project scope statement.
- Important points: implements offline LUKS v1/v2 encrypt/decrypt; explicitly says cryptsetup is preferred when available.
- Dependencies: LUKS format compatibility; no device-mapper requirement for intended operations.
- Integration role: clarifies why this library is useful in constrained/containerized environments.
- Risks: scope is intentionally narrower than `cryptsetup`, so behavioral gaps are expected.
- Study notes: identify unsupported cryptsetup features before relying on parity.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/decrypt.go`
- Purpose: password verification and payload decrypt-stream setup for LUKS1/LUKS2.
- Important symbols/config: `ReaderAtSeekCloser`; `V1Header.Decrypt`; `V2Header.Decrypt`; KDF paths (`pbkdf2`, `argon2i`, `argon2id`); AF merge and digest checks; returns `(streamFn, blockSize, payloadOffset, payloadSize)`.
- Dependencies: `golang.org/x/crypto/{pbkdf2,argon2}`, header/json model types, `v1decrypt/v2decrypt`, `afMerge`, `hasherByName`.
- Integration role: central runtime entrypoint that turns on-disk metadata + password into streaming decryption.
- Risks: writes internal decrypt errors to `stderr` while continuing (leaks operational detail); many branches silently `continue` on malformed JSON pieces; correctness tightly depends on metadata consistency.
- Study notes: verify all early-return errors against expected LUKS corruption cases; test multi-segment/multi-digest LUKS2 edge cases.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/encrypt.go`
- Purpose: constructs LUKS1/LUKS2 headers+keyslots and returns streaming encryptors.
- Important symbols/config: `EncryptV1`, `EncryptV2`; defaults to `aes-xts-plain64`; dynamic KDF tuning (`IterationsPBKDF2`, `MemoryCostArgon2`); rebuild loop for V2 JSON/header size/offset convergence.
- Dependencies: RNG (`crypto/rand`), UUID, JSON marshal, KDF/AF helpers, header/json types, `v1encrypt/v2encrypt`.
- Integration role: creation path for new encrypted payloads without device mapper.
- Risks: probable checksum bug in V2 header build (`d1.Write(zeropad)` used when computing second header checksum, not `d2.Write`); rebuild loop uses `goto` and many mutable fields, making invariants fragile.
- Study notes: add deterministic tests that validate produced V2 header checksums against independent parser/tools.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/encryption.go`
- Purpose: crypto primitives orchestration (block mode handling, IV/tweak logic, AF split/merge, stream wrappers).
- Important symbols/config: `v1encrypt/v1decrypt`, `v2encrypt/v2decrypt`, `hasherByName`, `afSplit/afMerge`, `EncryptWriter`, `DecryptReader`, `wrapper` buffering logic; supported ciphers (`aes`, `twofish`, `cast5`, `serpent`) and modes (`cbc-*`, `xts-*`, `ecb`).
- Dependencies: Go crypto stdlib + external cipher libs (`xts`, `twofish`, `cast5`, `serpent`, `ripemd160`).
- Integration role: low-level transform engine used by both header keyslot processing and payload stream encryption/decryption.
- Risks: probable AF randomness range bug in `afSplit` (`rand.Read(s[0:(keysize-1)*stripes])` likely not full `(stripes-1)*keysize` region); mode implementations assume block-aligned processing semantics from wrapper.
- Study notes: prioritize property tests `afSplit -> afMerge == original key` across key sizes/stripes and statistical randomness checks.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/luks.go`
- Purpose: format detection and header/JSON parsing entrypoint.
- Important symbols/config: `ReadHeaders`, `ReadHeaderOptions` (currently empty), returns either `V1Header` or `(V2Header primary, V2Header secondary, V2JSON)`.
- Dependencies: `io.ReaderAt`, JSON unmarshal, header constants/structures.
- Integration role: first-step parser feeding decrypt paths and metadata validation.
- Risks: strict magic/version expectations and size checks can reject partially compatible variants; limited checksum/consistency validation beyond basic structure.
- Study notes: compare parsed data validation level with cryptsetup behavior for corrupted headers.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/tune.go`
- Purpose: runtime tuning for KDF cost parameters.
- Important symbols/config: `IterationsPBKDF2`, `MemoryCostArgon2`, `MemoryCostArgon2i`, 1-second target timing loops.
- Dependencies: wall-clock timing (`time`), `pbkdf2`, `argon2`.
- Integration role: selects KDF effort during new volume creation (`EncryptV1`/`EncryptV2`).
- Risks: host-dependent tuning causes nondeterministic outputs across environments; can produce very different unlock costs.
- Study notes: consider minimum/maximum bounds and reproducibility strategy for CI or deterministic builds.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/v1header.go`
- Purpose: byte-level LUKS1 header/keyslot model with getters/setters and layout constants.
- Important symbols/config: `V1Header`, `V1KeySlot`, offsets/lengths, `V1Stripes=4000`, `V1AlignKeyslots=4096`, `V1SectorSize=512`, active key markers.
- Dependencies: big-endian encoding, shared helpers (`trimZeroPad`, `dupInt8`).
- Integration role: canonical serializer/deserializer used by both encrypt and decrypt flows.
- Risks: manual offset math is error-prone; `V1KeySlot.setInt8` padding loop uses `len(s)` (array length) rather than input length, suggesting brittle implementation even if current call sites pass fixed-size slices.
- Study notes: add structural round-trip tests for all fields and slot boundaries.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/v2header.go`
- Purpose: byte-level LUKS2 binary header model and constants.
- Important symbols/config: `V2Header` (4096 bytes), dual magics (`V2Magic1`, `V2Magic2`), header fields (size, seq ID, checksum algo, offsets, checksum region), `V2SectorSize=4096`.
- Dependencies: string trimming helper, hash selection via `hasherByName`.
- Integration role: binary metadata backbone for V2 header pair creation/parsing.
- Risks: checksum getter behavior depends on recognized hash name; unknown algorithms fallback to fixed 64-byte slice, which may hide incompatibilities.
- Study notes: verify header checksum serialization rules against official LUKS2 spec for all supported hash sizes.

## `sources/virtualization-containers/buildah/vendor/github.com/containers/luksy/v2json.go`
- Purpose: typed schema for LUKS2 JSON metadata.
- Important symbols/config: `V2JSON` root; keyslots/areas/KDFs/digests/segments/tokens structs; priority enum (`ignore/normal/high`).
- Dependencies: Go JSON tags and embedding conventions.
- Integration role: shared contract between `EncryptV2`, `ReadHeaders`, and `V2 Decrypt`.
- Risks: many fields are permissive strings/enums with limited intrinsic validation; malformed or unsupported combinations are handled later at runtime.
- Study notes: document which subset of schema is actually supported by decrypt/encrypt paths (currently mostly `luks2` keyslots + `crypt` segments + pbkdf2 digests).

