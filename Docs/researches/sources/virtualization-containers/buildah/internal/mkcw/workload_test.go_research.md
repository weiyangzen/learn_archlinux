# Research: sources/virtualization-containers/buildah/internal/mkcw/workload_test.go

Source group: `group-027266-d19481928abb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `archive.go`
**Purpose**
Builds a Confidential Workload tar stream from a rootfs: overlays/modifies rootfs, writes krun config, creates/extents filesystem image, encrypts it with LUKS, and emits archive entries (`entrypoint`, optional `sev.chain`, `krun-sev.json`, `tmp/`, `disk.img`).

**Important symbols/config**
- `ArchiveOptions`: control plane for attestation URL, CPU/memory sizing, temp dirs, tee type, image sizing/slop, passphrase, firmware lib, extra files, graph options.
- `Archive(...)`: main pipeline; returns `io.ReadCloser` tar stream + `WorkloadConfig`.
- `chainRetrievalError`: wraps `sevctl export` failures.
- `slop(size, slopExpr)`: size inflation parser (`%` and byte sizes like `10GB`).
- Constants: `minimumImageSize`, default TEE/memory/CPU/filesystem.

**Dependencies**
- External tools: `sevctl`, `mkfs`, `krunfw_measurement` (indirect via attestation path).
- Packages: `overlay`, `mount`, `idtools`, `luksy`, OCI image-spec config, tempdir helpers.

**Integration role**
Core producer for `mkcw`: bridges container rootfs -> encrypted runtime artifact expected by krun/attestation flow.

**Risks**
- Heavy runtime dependence on host binaries and mount/overlay permissions.
- Uses goroutine + pipe for streaming; consumer errors can surface late.
- `slop` parses with `ParseInt(..., bitSize=8)` for percentages, so large percentages can overflow parse expectations.
- Writes attacker-controlled `ExtraImageContent` paths into joined rootfs path; path normalization safety depends on caller discipline.

**Study notes**
- Footer format is `workloadConfigJSON + "KRUN" + uint64(lenJSON)` with 4096 alignment padding.
- TEE-specific behavior: SEV may include `sev.chain`; SNP uses static `generation:"milan"` tee data.

---

## `archive_test.go`
**Purpose**
Validates archive generation end-to-end, including workload config serialization, embedded disk footer readability, and passphrase registration/validation.

**Important symbols/config**
- `TestSlop`: expression parser coverage.
- `dummyAttestationHandler`: in-memory fake `/kbs/v0/register_workload`, caches passphrases by workload ID.
- `TestArchive`: combinatorial matrix over HTTP status and ignore flags; unpacks tar and validates artifacts.

**Dependencies**
- `net/http` test server, tar reader, `ReadWorkloadConfigFromImage`, `CheckLUKSPassphrase`.

**Integration role**
Regression safety for full artifact pipeline + attestation handoff contract.

**Risks**
- Very large combinatorial test matrix; may be slow/flaky in constrained CI.
- Behavior depends on host availability of `sevctl` and firmware library; test skips when missing.
- Some loop flags are “expectation flags” rather than passed options, which can obscure intent.

**Study notes**
- Strong contract check: passphrase posted to attestation service must decrypt produced `disk.img`.

---

## `attest.go`
**Purpose**
Handles attestation registration flow: generate launch measurement, build TEE config flags JSON, and POST registration to KBS endpoint.

**Important symbols/config**
- Aliases to internal `types`: `RegistrationRequest`, `TeeConfig`, flags/min-fw structs.
- Error wrappers: `measurementError`, `attestationError`, `httpError`.
- `SendRegistrationRequest(...)`: orchestration with optional error suppression.
- `GenerateMeasurement(...)`: finds firmware library candidate path(s), runs `krunfw_measurement`, parses `SEV-ES:`, `SEV:`, or `SNP:` line.

**Dependencies**
- External binary `krunfw_measurement`.
- Filesystem probing via `fileutils.Lexists`.
- URL/path composition and HTTP POST.

**Integration role**
Attestation side-channel for `Archive`: binds workload ID + measurement + passphrase into remote KBS registration.

**Risks**
- Measurement correctness relies on parsing stdout text prefix contract.
- URL path join behavior may alter/customize base path unexpectedly if caller passes complex path.
- Ignored attestation errors can permit artifact production without successful registration.

**Study notes**
- TEE flag sets differ between `SEV`, `SEV_NO_ES`, and `SNP`; this is policy-critical.

---

## `entrypoint.go`
**Purpose**
Embeds compressed runtime entrypoint payload into binary.

**Important symbols/config**
- `//go:embed "embed/entrypoint_amd64.gz"`
- `entrypointCompressedBytes []byte`

**Dependencies**
- Go embed system; consumed by `archive.go` for tar `entrypoint`.

**Integration role**
Supplies bootstrapping executable script/binary packaged into output archive.

**Risks**
- Architecture-specific asset (`amd64`) hardwired.
- Runtime depends on successful gzip decompression in archive pipeline.

**Study notes**
- Keeps entrypoint versioning tied to source tree asset rather than external download.

---

## `luks.go`
**Purpose**
LUKS utility helpers: verify passphrase against encrypted image and generate random passphrase.

**Important symbols/config**
- `CheckLUKSPassphrase(path, passphrase)`: supports LUKS v1 and v2 headers.
- `GenerateDiskEncryptionPassphrase()`: 32 random bytes hex-encoded.

**Dependencies**
- `github.com/containers/luksy`, OS file I/O, crypto/rand.

**Integration role**
Used by archive flow (passphrase generation) and tests/validation (post-build decryption check).

**Risks**
- Decrypt check opens and parses full headers; malformed/corrupt files bubble low-level errors.
- Hex passphrase length fixed (64 chars); policy assumptions should align with consumer expectations.

**Study notes**
- v2 path attempts both header A and B decrypt validation.

---

## `luks_test.go`
**Purpose**
Verifies LUKS passphrase checker for v1/v2 encrypted data and multiple passphrases.

**Important symbols/config**
- `TestCheckLUKSPassphrase`
- Subtests: `v1`, `v2` with sector sizes `512/1024/2048/4096`.

**Dependencies**
- `luksy.EncryptV1/EncryptV2`, `EncryptWriter`, temp files, testify.

**Integration role**
Confirms compatibility with encryption headers emitted by upstream `luksy` and expected passphrase behavior.

**Risks**
- Tests only synthetic zero-data payload; does not validate larger/corrupted real-world images.

**Study notes**
- Explicitly proves wrong passphrase rejection across both LUKS versions.

---

## `makefs.go`
**Purpose**
Formats image filesystems populated from source directory using host `mkfs`.

**Important symbols/config**
- `MakeFS(sourcePath, imageFile, filesystem)` supports `ext2/ext3/ext4` and `btrfs`.
- Uses `mkfs -d` for ext* and `mkfs --rootdir` for btrfs.

**Dependencies**
- External `mkfs` command and variant feature support.

**Integration role**
Transforms prepared rootfs tree into plaintext disk image before LUKS encryption.

**Risks**
- Host mkfs implementations differ; option support can vary.
- No xfs support (explicitly noted).

**Study notes**
- krun init currently assumes `ext4`; other options mainly future/flex support.

---

## `workload.go`
**Purpose**
Defines workload type aliases/constants and implements read/write of krun workload footer in disk images.

**Important symbols/config**
- Aliases: `WorkloadConfig`, `SevWorkloadData`, `SnpWorkloadData`, `TeeType`.
- Constants: `krunMagic="KRUN"`, `maxWorkloadConfigSize`, `preferredPaddingBoundary`.
- `ReadWorkloadConfigFromImage(path)`: reads trailing signature+length and unmarshals JSON.
- `WriteWorkloadConfigToImage(file, bytes, overwrite)`: appends/pads config footer, optionally replacing previous one.

**Dependencies**
- JSON, binary little-endian layout, file seek/truncate operations.

**Integration role**
Defines on-disk metadata contract used by archive creation and downstream readers.

**Risks**
- Strict footer assumptions; truncated/corrupt images fail hard.
- Overwrite logic infers previous padding heuristically from trailing zeros and size divisibility.

**Study notes**
- Footer is always terminal data; write path truncates file at new end after replacement/append.

---

## `workload_test.go`
**Purpose**
Exercises read/write footer behavior including overwrite and append growth semantics.

**Important symbols/config**
- `TestReadWriteWorkloadConfig`
- Validates:
  - read fails before footer exists,
  - overwrite mode initially grows then rewrites in-place,
  - append mode grows,
  - final read succeeds.

**Dependencies**
- Temp file with fixed initial size, random config bytes, testify.

**Integration role**
Protects disk footer lifecycle contract (initial add, replace, append).

**Risks**
- Does not assert decoded config equality/content, only success and file size behavior.

**Study notes**
- Useful for understanding intended overwrite semantics and padding reuse behavior.

