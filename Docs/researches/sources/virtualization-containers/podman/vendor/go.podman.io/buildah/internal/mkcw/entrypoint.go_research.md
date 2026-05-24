# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/entrypoint.go

Source group: `group-035569-26c633f56b66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/archive.go`
- **Purpose:** Core builder path for confidential-workload artifacts: prepares a writable overlay of an input rootfs, injects runtime metadata/files, creates a filesystem image, encrypts it, and streams a final tar archive (`entrypoint`, `krun-sev.json`, optional `sev.chain`, `tmp/`, `disk.img`).
- **Important symbols/config:**
  - `ArchiveOptions`: controls attestation URL, TEE type, CPU/memory sizing, temp dirs, passphrase, image sizing/slop, graph options, extra rootfs content.
  - `Archive(...)`: main orchestration function.
  - `minimumImageSize` (10 MiB), default CPUs/memory/filesystem/TEE constants.
  - `slop(...)`: applies additive sizing expressions like percentages and byte units.
  - `chainRetrievalError`: wraps `sevctl` failure context.
- **Dependencies:** external tools `sevctl`, `mkfs` (via `MakeFS`), and possibly attestation HTTP endpoint; libraries `luksy` (LUKS-style encryption), `overlay`, `mount`, `idtools`, `tmpdir`, OCI image-spec.
- **Integration role:** central integration point connecting TEE-specific metadata (`workload.go` types), measurement/registration (`attest.go`), embedded entrypoint (`entrypoint.go`), filesystem construction (`makefs.go`), and encryption/password generation (`luks.go`).
- **Risks/edge cases:**
  - Heavy runtime dependency on host binaries and mount/overlay permissions.
  - `IgnoreAttestationErrors` can allow continuing after failed cert-chain fetch, measurement, or registration.
  - Large temp-file and mount lifecycle; cleanup is best-effort with warning logs.
  - `ExtraImageContent` writes host files into guest rootfs; path/content trust boundary matters.
  - Background goroutine streams tar; downstream read interruption can surface late errors.
- **Study notes:** follow data flow in order: rootfs overlay -> `.krun_config.json` -> disk size estimation/padding -> `MakeFS` -> optional registration -> tar streaming with encrypted `disk.img` and KRUN footer.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/attest.go`
- **Purpose:** Handles workload registration against attestation service and generates launch measurement by invoking firmware measurement tooling.
- **Important symbols/config:**
  - `SendRegistrationRequest(...)`: builds `TeeConfig` flags per TEE type and POSTs JSON to `/kbs/v0/register_workload`.
  - `GenerateMeasurement(...)`: resolves firmware library candidates, runs `krunfw_measurement -c -m`, parses `SEV-ES:`, `SEV:`, or `SNP:` line.
  - Error wrappers: `measurementError`, `attestationError`, `httpError`.
- **Dependencies:** `net/http`, `url`, `path`; external command `krunfw_measurement`; filesystem lookup via `fileutils.Lexists`; schema types from `internal/mkcw/types`.
- **Integration role:** called by `Archive` when `AttestationURL` is set, binding generated workload identity and disk passphrase to remote KBS/attestation backend.
- **Risks/edge cases:**
  - Measurement depends on local shared library discovery (`LD_LIBRARY_PATH` + hardcoded dirs).
  - Non-200/202 HTTP responses become wrapped errors unless ignore mode is enabled.
  - URL path joining behavior must be watched for base-path deployments.
  - Parse logic expects exact prefixed output line from external tool.
- **Study notes:** validate TEE flag bitmasks against backend expectations; test with explicit `firmwareLibrary` path to avoid host-dependent lookup variance.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/entrypoint.go`
- **Purpose:** Embeds compressed guest entrypoint payload into the binary.
- **Important symbols/config:** `//go:embed "embed/entrypoint_amd64.gz"` -> `entrypointCompressedBytes`.
- **Dependencies:** Go `embed` directive only.
- **Integration role:** consumed in `Archive` to write executable `entrypoint` tar member.
- **Risks/edge cases:** architecture-specific payload naming (`amd64`) implies portability constraints; payload validity only checked at runtime decompression.
- **Study notes:** if entrypoint behavior changes, this embedded artifact (not just Go code) must be updated and versioned carefully.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/luks.go`
- **Purpose:** Utilities for passphrase generation and validation of LUKS-encrypted images.
- **Important symbols/config:**
  - `GenerateDiskEncryptionPassphrase()`: 32 random bytes -> hex string.
  - `CheckLUKSPassphrase(path, passphrase)`: reads LUKS headers and attempts decrypt on v1/v2 header(s).
- **Dependencies:** `crypto/rand`, `encoding/hex`, `github.com/containers/luksy`.
- **Integration role:** `Archive` uses generated passphrase when caller does not provide one; verification helper likely used by related tooling/tests.
- **Risks/edge cases:** successful header decrypt check does not prove full payload integrity; behavior differs depending on header presence and dual v2 headers.
- **Study notes:** useful for post-build validation workflows where attestation/KBS registration expects exact passphrase consistency.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/makefs.go`
- **Purpose:** Thin wrapper around host `mkfs` to create filesystem image pre-populated from a source directory.
- **Important symbols/config:** `MakeFS(sourcePath, imageFile, filesystem)` supports `ext2/ext3/ext4` via `mkfs -d` and `btrfs` via `mkfs --rootdir`.
- **Dependencies:** external `mkfs` command and filesystem-specific mkfs backends.
- **Integration role:** invoked by `Archive` after image sizing/truncation to materialize plaintext guest filesystem.
- **Risks/edge cases:** command availability/options can vary by distro/tool versions; unsupported fs returns explicit error; krun currently assumes `ext4`.
- **Study notes:** failures return both stderr and error, which upstream surfaces; check host mkfs compatibility in CI/runtime environment.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/workload.go`
- **Purpose:** Defines TEE/workload type aliases and reads/writes embedded KRUN workload config trailers in disk images.
- **Important symbols/config:**
  - Type aliases: `WorkloadConfig`, `SevWorkloadData`, `SnpWorkloadData`, `TeeType`.
  - Constants: `krunMagic = "KRUN"`, `maxWorkloadConfigSize` (1 MiB), `preferredPaddingBoundary` (4096), TEE constants (`SEV`, `SEV_NO_ES`, `SNP`).
  - `ReadWorkloadConfigFromImage(...)`: parse trailer `[KRUN][len-le64]` and decode preceding JSON.
  - `WriteWorkloadConfigToImage(...)`: append/overwrite config trailer with inferred/selected padding behavior.
- **Dependencies:** `encoding/binary/json`, file I/O, shared define/types packages.
- **Integration role:** establishes on-disk metadata format that `Archive` also writes into encrypted image footer.
- **Risks/edge cases:**
  - Trailer parsing assumes final 12 bytes exist and are readable.
  - Size guard prevents pathological allocations but may reject future larger configs.
  - Overwrite mode infers prior padding heuristically from zero-filled tail blocks.
  - Minor error-string typo (`found %q)` extra parenthesis) indicates low-risk formatting defect.
- **Study notes:** this file is the format contract; any change to magic, length encoding, or padding semantics affects backward/forward compatibility with consumers like krun/init and tooling.

