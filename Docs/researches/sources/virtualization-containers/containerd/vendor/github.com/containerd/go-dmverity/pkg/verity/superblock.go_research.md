# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/pkg/verity/superblock.go

Source group: `group-028769-9ee9202e6520`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/pkg/verity/merkle.go`
- **Purpose**: Implements dm-verity Merkle tree layout, hash-tree size calculation, hash-tree generation, and verification over data/hash devices.
- **Important symbols/configuration**:
  - `CryptHash`: core runtime context (algorithm, block sizes, salt, offsets, devices, root hash).
  - `NewCryptHash`: selects hash (`sha256` fallback if requested hash unavailable), initializes `rootHash` buffer by digest size.
  - `hashLevels`: computes per-level offsets/block counts with overflow/level guards (`VerityMaxLevels`).
  - `createOrVerify`: block-by-block hashing and optional hash-device read/write/verify, with hash-type-specific padding (`hashType 0` vs `1`).
  - `CreateOrVerifyHashTree`: orchestrates all levels, then computes/validates final root hash.
  - `bytesEqual`: constant-time style comparison (XOR-accumulate).
- **Dependencies**: Go `crypto` hash registry (`sha1/sha256/sha512`), `os`/`io` for device I/O, constants from `params.go`.
- **Integration role**: Low-level engine used by top-level `Create`, `Verify`, and `GetHashTreeSize` in `verity.go`.
- **Risks**:
  - Algorithm fallback to SHA-256 can hide config mistakes if caller expects strict failure.
  - `verifyZero` error offsets use `seekRd` (data offset) even when checking hash padding/spare regions; diagnostics may be misleading.
  - Reads/writes assume stable block devices/files and exact block alignment.
- **Study notes**:
  - `hashType` controls salt order and digest slot packing behavior.
  - Level construction runs from top to bottom by precomputing offsets; final root comes from hashing highest level blocks.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/pkg/verity/params.go`
- **Purpose**: Defines shared dm-verity constants and parameter schema used across create/verify/open flows.
- **Important symbols/configuration**:
  - Constants: `VeritySignature`, `SuperblockSize`, `VerityMaxHashType`, `VerityMaxLevels`, `VerityMaxDigestSize`, `MaxSaltSize`, `diskSectorSize`.
  - `Params`: user/input config structure (hash algo, block sizes, data block count, salt, offsets, UUID, superblock mode flag).
  - `DefaultParams`: `sha256` + `HashType=1`.
  - `IsBlockSizeValid`: enforces 512-byte aligned power-of-two block size in `[512, 512KiB]`.
- **Dependencies**: None external; pure definitions/validation helper.
- **Integration role**: Canonical config contract shared by `superblock.go`, `verity.go`, and merkle logic.
- **Risks**:
  - Duplicate block-size validation logic exists here and in `utils` (potential drift if one changes).
- **Study notes**:
  - `NoSuperblock` toggles whether metadata is externally provided vs read/written from verity superblock.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/pkg/verity/superblock.go`
- **Purpose**: Handles dm-verity superblock struct lifecycle: build, serialize/deserialize, read/write at offset, and param reconciliation.
- **Important symbols/configuration**:
  - `Superblock` struct fixed to 512 bytes (checked in `init()` panic guard).
  - `ReadSuperblock`/`WriteSuperblock`: sector alignment + int64 overflow guards.
  - `validateBasic`: signature/version checks.
  - `buildSuperblockFromParams`: validates params, normalizes algorithm/salt, fills fields, forces `p.NoSuperblock=false`.
  - `adoptParamsFromSuperblock`: merges or validates caller params against on-disk metadata and computes `HashAreaOffset`.
  - `isHashAlgorithmSupported`: runtime availability gate for `sha1/sha256/sha512`.
- **Dependencies**: `encoding/binary`, `github.com/google/uuid`, `github.com/containerd/go-dmverity/pkg/utils`.
- **Integration role**: Metadata bridge between user params and on-disk format used by `Create`, `Verify`, `InitParams`, `DumpDevice`.
- **Risks**:
  - Mutates input `Params` (`NoSuperblock`, offsets, inferred fields), which may surprise callers expecting immutability.
  - Hash algorithm allowlist is hardcoded; adding algorithms requires coordinated updates.
- **Study notes**:
  - `sbOffset==0` special-cases hash area to one hash block after start; nonzero offset uses aligned post-superblock location.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/pkg/verity/verity.go`
- **Purpose**: Public high-level API for dm-verity lifecycle: create tree, verify, initialize params, dump metadata, open/close/check mapped device.
- **Important symbols/configuration**:
  - `validateParams`: central sanity checks (hash type/name, block sizes, digest size, overflow, alignment, page-size warning).
  - `Create`/`Verify`: optional superblock write/read + Merkle engine execution.
  - `InitParams`: resolves params from superblock or derives `DataBlocks` in no-superblock mode.
  - `Open`: optionally loads root-hash signature into kernel keyring, builds dm target params, creates and activates `/dev/mapper/<name>`.
  - `Check`: confirms active verified state and optional root-hash match via table status.
- **Dependencies**: internal `dm`, `keyring`, `utils`; `golang.org/x/sys/unix`; OS/file APIs.
- **Integration role**: Main integration surface between on-disk metadata/hash tree logic and Linux device-mapper runtime.
- **Risks**:
  - `Create` can truncate hash device when separate from data device (`os.O_TRUNC`), destructive if path is wrong.
  - `Open` performs privileged kernel/device-mapper operations; failures can be environment/policy-specific.
  - Verification state check relies on parsing status strings (`"V"`/hex containment), which is interface-fragile.
- **Study notes**:
  - Superblock and no-superblock flows diverge early; follow `InitParams` and `HashAreaOffset` carefully when tracing bugs.
  - Signature workflow depends on kernel keyring + dm-verity signature support and trusted key policy.

