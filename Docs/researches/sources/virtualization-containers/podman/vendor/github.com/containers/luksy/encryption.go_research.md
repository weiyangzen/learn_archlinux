# Research: sources/virtualization-containers/podman/vendor/github.com/containers/luksy/encryption.go

Source group: `group-035154-c408cbb510fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/.cirrus.yml`
- **Purpose:** Cirrus CI pipeline for building and testing `luksy` across unit and BATS test subsets.
- **Important symbols/config:** `GOVERSION=1.23`, installs `bats` and `cryptsetup`; runs `make`, `go test -cover`, then reruns tests on mapped secondary `GOARCH` (`amd64->386`, `arm64->arm`, etc.); separate `defaults` and `aes` BATS targets.
- **Dependencies:** Debian `apt`, Go toolchain, `bats`, `cryptsetup`, project `Makefile/tests`.
- **Integration role:** Upstream quality gate for vendored library behavior and crypto compatibility.
- **Risks:** Hard-pinned Go path/version and distro package assumptions can drift; partial architecture map leaves many arches untested.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/.dockerignore`
- **Purpose:** Excludes local build artifacts from Docker build context.
- **Important symbols/config:** Ignores `lukstool` and `lukstool.test`.
- **Dependencies:** Docker build context behavior.
- **Integration role:** Keeps image builds smaller/cleaner and avoids copying host binaries.
- **Risks:** Minimal list; other transient artifacts may still bloat context.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/.gitignore`
- **Purpose:** Standard Go-oriented ignore rules.
- **Important symbols/config:** Ignores binaries, shared libs, `*.test`, coverage `*.out`, `go.work`.
- **Dependencies:** Git ignore semantics.
- **Integration role:** Prevents accidental commits of generated artifacts.
- **Risks:** `vendor/` is intentionally not ignored (commented), so vendored trees can still change noisily.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/Dockerfile`
- **Purpose:** Multi-stage container build producing `luksy` binary artifacts.
- **Important symbols/config:** Builder uses Fedora + `golang make`; runs `make clean all`; final stage is `fedora-minimal` and copies entire source tree path into `/usr/local/bin/`.
- **Dependencies:** Fedora registries, `dnf`, project `Makefile`.
- **Integration role:** Reproducible build packaging path for tool distribution/testing.
- **Risks:** Final `COPY` appears broad (directory into `/usr/local/bin`), which may place non-binary files in bin path.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/LICENSE`
- **Purpose:** Apache-2.0 license grant and conditions.
- **Important symbols/config:** Copyright, patent grant, redistribution terms, warranty disclaimer.
- **Dependencies:** Legal compliance workflows.
- **Integration role:** Governs reuse of vendored `luksy` within Podman.
- **Risks:** Downstream redistribution must preserve notices/terms; patent-termination clause applies on litigation.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/Makefile`
- **Purpose:** Local build/test automation.
- **Important symbols/config:** `all -> luksy`; `luksy` target builds `./cmd/luksy`; `clean` removes binary/test artifact; `test` runs Go tests + BATS suite.
- **Dependencies:** Go toolchain, `bats`, `cmd/luksy` source, shell `RM`.
- **Integration role:** Common entrypoint used by CI and developers.
- **Risks:** Assumes `bats` installed; no lint/static-analysis targets.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/OWNERS`
- **Purpose:** Reviewer/approver ownership metadata.
- **Important symbols/config:** Single maintainer `nalind` for both reviewer and approver.
- **Dependencies:** Repo governance tooling that reads OWNERS files.
- **Integration role:** Controls code review routing upstream.
- **Risks:** Bus-factor concentration.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/README.md`
- **Purpose:** Project scope statement.
- **Important symbols/config:** Emphasizes offline LUKS v1/v2 encryption/decryption and non-device-mapper use case; recommends `cryptsetup` when available.
- **Dependencies:** User understanding of LUKS/cryptsetup context.
- **Integration role:** Clarifies why this library exists in container workflows lacking dm-crypt access.
- **Risks:** “Clunkier cousin” framing signals limited ambition vs full cryptsetup compatibility.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/decrypt.go`
- **Purpose:** Password verification + stream decryptor construction for LUKS1 and LUKS2 payloads.
- **Important symbols/config:** `ReaderAtSeekCloser`; `V1Header.Decrypt`; `V2Header.Decrypt`; supports PBKDF2/Argon2(i/id), AF merge, digest verification, payload offset/size discovery.
- **Dependencies:** `golang.org/x/crypto/{pbkdf2,argon2}`, header/json structs, `v1decrypt/v2decrypt`, `afMerge`, hash resolver.
- **Integration role:** Core read path for consuming encrypted images/files without kernel dm-crypt.
- **Risks:** Logs decryption attempt errors to `stderr` (possible information leak/noisy embedding); returns on first digest with zero active keys in v2 loop, which may skip other usable digests.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/encrypt.go`
- **Purpose:** Builds LUKS1/LUKS2 headers and returns streaming encryptor closures.
- **Important symbols/config:** `EncryptV1`, `EncryptV2`; defaults `aes-xts-plain64`; dynamic PBKDF2/Argon2 tuning; keyslot stripe generation; JSON/header rebuild loop for v2 layout consistency.
- **Dependencies:** random source, UUIDs, PBKDF2/Argon2, header/json types, `afSplit`, `v1encrypt/v2encrypt`, tuning helpers.
- **Integration role:** Core write path producing portable LUKS-formatted encrypted payload files.
- **Risks:** Likely checksum bug in v2 header generation (`d1.Write(zeropad)` used while finalizing `h2`); rebuild logic uses `goto` and many moving offsets, increasing maintenance/regression risk.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/encryption.go`
- **Purpose:** Cipher primitive dispatch, AF split/merge math, block-aligned stream wrapper IO.
- **Important symbols/config:** `v1encrypt/v1decrypt`, `v2encrypt/v2decrypt`, supported ciphers (`aes`,`twofish`,`cast5`,`serpent`), modes (`cbc-*`,`xts-*`,`ecb`), `hasherByName`, `EncryptWriter`/`DecryptReader`.
- **Dependencies:** Go crypto stdlib + `x/crypto` (`xts`, `twofish`, `cast5`, `ripemd160`) + `github.com/aead/serpent`.
- **Integration role:** Shared cryptographic engine used by both encrypt and decrypt flows.
- **Risks:** `afSplit` random-fill length appears inconsistent with stripe geometry (`(keysize-1)*stripes` vs expected full first `stripes-1` blocks), potentially reducing entropy in stripe bytes; ECB branch logic is unusual and may not process per-block as intended; wrapper zero-pads final write (not authenticated padding scheme).

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/luks.go`
- **Purpose:** Detects LUKS version and parses corresponding header structures (plus v2 JSON metadata).
- **Important symbols/config:** `ReadHeaders`, `ReadHeaderOptions` (currently empty), v1/v2 magic/version checks, secondary v2 header read at `HeaderSize()`, JSON decode/size verification.
- **Dependencies:** `io.ReaderAt`, `encoding/json`, `V1Header`, `V2Header`, `V2JSON`.
- **Integration role:** Entry point for format introspection before encrypt/decrypt operations.
- **Risks:** Strict assumptions (e.g., expected magic and size thresholds) can reject edge/corrupt-but-recoverable images; options struct is placeholder only.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/tune.go`
- **Purpose:** Runtime calibration helpers for PBKDF2 iterations and Argon2 memory cost to ~1s derivation.
- **Important symbols/config:** `IterationsPBKDF2`, `MemoryCostArgon2`, `MemoryCostArgon2i`, internal doubling/proportional scaling loop.
- **Dependencies:** `time`, `hash`, `x/crypto/{pbkdf2,argon2}`.
- **Integration role:** Feeds KDF hardness values into header creation in `encrypt.go`.
- **Risks:** Machine-dependent calibration hurts reproducibility across environments; naming mismatch (`MemoryCostArgon2i` uses `argon2.IDKey`) may confuse callers.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/v1header.go`
- **Purpose:** Binary-layout model and accessor/mutator API for LUKS1 header + keyslots.
- **Important symbols/config:** `V1Header`, `V1KeySlot`, offsets/length constants, magic/version guards, big-endian integer encoding, keyslot active sentinels (`0xdead`/`0xac71f3`), format constants (`V1Stripes=4000`, `V1SectorSize=512`).
- **Dependencies:** `encoding/binary`, `syscall` errors, helper funcs from package (`trimZeroPad`, `dupInt8`).
- **Integration role:** Foundation data structure used by read/encode/decode and KDF workflows.
- **Risks:** Manual offsets are brittle; subtle helper bug risk in `V1KeySlot.setInt8` loop condition (`len(s)` instead of input length) indicates low-level correctness hazards.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/v2header.go`
- **Purpose:** Binary-layout model and field access API for 4096-byte LUKS2 headers.
- **Important symbols/config:** `V2Header`, magic constants (`V2Magic1`,`V2Magic2`), manual big-endian read/write helpers, checksum/salt/UUID/header-size fields, alignment constants (`V2SectorSize=4096`).
- **Dependencies:** `strings`, `syscall`, package hash resolver for checksum-length interpretation.
- **Integration role:** Used by `ReadHeaders` and `EncryptV2` for on-disk metadata generation/validation.
- **Risks:** Hand-rolled endian routines and fixed offsets are error-prone; checksum accessor behavior depends on declared hash algorithm validity.

## `sources/virtualization-containers/podman/vendor/github.com/containers/luksy/v2json.go`
- **Purpose:** Go type schema for LUKS2 JSON metadata document.
- **Important symbols/config:** `V2JSON` root with `Config/Keyslots/Digests/Segments/Tokens`; typed unions via embedded pointers; priority enum (`ignore/normal/high`); string-encoded numeric fields via struct tags.
- **Dependencies:** Go JSON marshal/unmarshal reflection behavior.
- **Integration role:** Contract layer between raw JSON block and encrypt/decrypt logic.
- **Risks:** Many optional pointer fields require strict nil checks (seen in decrypt path); unsupported JSON variants may decode but remain semantically unusable.

### Study Notes
- Focus code-reading order: `v1header.go`/`v2header.go`/`v2json.go` -> `luks.go` -> `encrypt.go`/`decrypt.go` -> `encryption.go` -> `tune.go`.
- Highest-value audit targets: v2 checksum generation path, `afSplit` stripe randomization math, and cross-compatibility with `cryptsetup` test vectors for each cipher/mode.


