# Research: sources/base-system/cryptsetup/lib/verity/rs_decode_char.c

Source group: `group-001262-9a1584c22315`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/lib/verity/rs.h`
- **Purpose**
  - Defines the Reed-Solomon (RS) codec context (`struct rs`) and public API used by verity FEC encode/decode logic.
- **Important symbols/config**
  - `A0` encodes log(0) in index form as `rs->nn`.
  - `MAX symbol domain`: `mm` bits per symbol, `nn = (1<<mm)-1`.
  - `modnn()` performs fast modulo reduction over GF field order.
  - API: `init_rs_char`, `free_rs_char`, `encode_rs_char`, `decode_rs_char`.
- **Dependencies**
  - Pure C header; consumed by `rs_encode_char.c`, `rs_decode_char.c`, and `verity_fec.c`.
- **Integration role**
  - Core abstraction layer for RS primitives used by dm-verity FEC workflows.
- **Risks**
  - `data_t` is `unsigned char`; practical symbol size effectively capped to 8 bits.
  - `A0` relies on initialized `rs`; misuse before init can corrupt arithmetic assumptions.
- **Study notes**
  - Understand “poly form vs index form” conversions; almost all decoder complexity depends on this convention.

## FILE: `sources/base-system/cryptsetup/lib/verity/rs_decode_char.c`
- **Purpose**
  - Implements RS decode and correction (`decode_rs_char`) using syndrome computation + Berlekamp-Massey + Chien search + Forney-like correction.
- **Important symbols/config**
  - `MAX_NR_BUF 256` hard-limits roots/temporary polynomial storage.
  - Uses local arrays (`lambda`, `s`, `omega`, `root`, `loc`, etc.) for one-shot decode state.
  - Returns: `0` (clean), `>0` (corrected error count), `<0` (uncorrectable/error).
- **Dependencies**
  - `rs.h` field tables (`alpha_to`, `index_of`, `genpoly`) and parameters (`nroots`, `fcr`, `prim`, `iprim`, `pad`).
- **Integration role**
  - Called by FEC path in `verity_fec.c` when reading parity and attempting repair.
- **Risks**
  - If `rs->nroots >= 256`, function rejects (`-1`); callers must keep roots bounded.
  - Correction applies only when `loc[j] >= pad`; shortened-code edge handling is sensitive.
  - Arithmetic correctness depends on `init_rs_char` producing valid primitive field.
- **Study notes**
  - Trace loop phases in order: syndromes -> lambda -> roots -> omega -> apply fixes.
  - Error count returned is “detected/corrected positions,” not a full integrity guarantee.

## FILE: `sources/base-system/cryptsetup/lib/verity/rs_encode_char.c`
- **Purpose**
  - Builds RS codec tables/polynomial (`init_rs_char`), frees context, and encodes parity bytes (`encode_rs_char`).
- **Important symbols/config**
  - Validates `symsize`, `fcr`, `prim`, `nroots`, `pad` ranges.
  - Generates GF lookup tables from `gfpoly`; rejects non-primitive polynomial (`sr != 1` check).
  - Builds generator polynomial from roots and converts it to index form for fast encoding.
- **Dependencies**
  - `rs.h`; libc allocation/string/memory ops.
- **Integration role**
  - Initialization and encode side for FEC generation in `verity_fec.c`; decode path also depends on init-generated tables.
- **Risks**
  - Multiple allocation steps with manual cleanup; generally handled but still maintenance-sensitive.
  - `UNNORMALIZED` branch indicates optional math path; compile-time divergence could alter behavior.
- **Study notes**
  - `iprim` computation is key for decoder root stepping.
  - Encoding iterates over `nn - nroots - pad` data symbols; shortened-code behavior comes from `pad`.

## FILE: `sources/base-system/cryptsetup/lib/verity/verity.c`
- **Purpose**
  - High-level dm-verity orchestration: superblock read/write, UUID generation, parameter verification, activation, and info dump.
- **Important symbols/config**
  - On-disk header struct `verity_sb` (`packed`) with signature `"verity\0\0"`, hash algo, block sizes, data blocks, salt.
  - `VERITY_read_sb` validates signature/version/hash type/block sizes, loads algo/salt/UUID.
  - `VERITY_write_sb` normalizes algorithm to lowercase (kernel expectation).
  - `VERITY_hash_offset_block` computes first hash block considering optional header.
  - `VERITY_verify_params` optionally performs userspace verification and FEC repair fallback.
  - `VERITY_activate` sets up dm target and optional root-hash signature keyring flow.
- **Dependencies**
  - `libcryptsetup` internals (`device_*`, `dm_*`, keyring helpers, logging, crypt hash helpers), `uuid` library.
- **Integration role**
  - Control-plane entry points used by cryptsetup commands for verity lifecycle.
- **Risks**
  - Uses many external helper APIs; error semantics are tightly coupled to libcryptsetup internals.
  - Keyring/signature path must clean up reliably; code unlinks key in `out` path.
  - Header I/O alignment requirements (`MISALIGNED_512`) can reject otherwise readable layouts.
- **Study notes**
  - Distinguish `CRYPT_VERITY_NO_HEADER` mode from normal header mode; many offsets and checks branch on it.
  - `VERITY_dump` computes capacity heuristics when offsets are unknown, not a full layout parser.

## FILE: `sources/base-system/cryptsetup/lib/verity/verity.h`
- **Purpose**
  - Public/internal interface declaration for verity subsystem modules.
- **Important symbols/config**
  - `VERITY_MAX_HASH_TYPE 1`.
  - `VERITY_BLOCK_SIZE_OK(x)` macro encodes validity constraints (must be power-of-two, 512..512K, 512-aligned).
  - Declares create/verify/FEC/activate/superblock/hash sizing APIs.
- **Dependencies**
  - Forward declarations for `crypt_device`, `crypt_params_verity`, `device`, `volume_key`.
- **Integration role**
  - Shared contract across `verity.c`, `verity_hash.c`, `verity_fec.c`, and external callers in libcryptsetup.
- **Risks**
  - Macro naming (`*_OK`) can be misread: it returns true for invalid sizes in current usage pattern.
- **Study notes**
  - Treat this header as module map; concrete behavior lives in `.c` units.

## FILE: `sources/base-system/cryptsetup/lib/verity/verity_fec.c`
- **Purpose**
  - Implements dm-verity Forward Error Correction encoding/checking using RS(255, rsn) style interleaved parity.
- **Important symbols/config**
  - RS constants: `FEC_RSM=255`, valid `rsn` range from `FEC_MIN_RSN`/`FEC_MAX_RSN`.
  - `FEC_PARAMS(roots)` binds RS config: 8-bit symbols, GF poly `0x11d`, `fcr=0`, `prim=1`.
  - `fec_context` tracks interleaving geometry (`blocks`, `rounds`, `rsn`, `roots`, block size).
  - `FEC_interleave` maps RS logical offsets to physical layout.
  - `VERITY_FEC_validate` enforces same data/hash block size and roots range.
- **Dependencies**
  - `rs.h` codec APIs, verity sizing helpers, device/file I/O helpers from internals.
- **Integration role**
  - Called from verify flow to repair (`check_fec=1`) and from create/update flows to generate parity.
- **Risks**
  - Interleaving math and offsets are complex; off-by-one or wrong area sizing can silently damage parity usefulness.
  - Reads from multiple devices assume stable layout and readable metadata extents.
  - Error reporting is coarse (`-EIO`, `-EPERM`) versus root-cause granularity.
- **Study notes**
  - Understand protected region model in `VERITY_FEC_blocks`: data + hash area (+ possible padding metadata).
  - `errors` output is accumulated decode correction count, useful for audit/telemetry.

## FILE: `sources/base-system/cryptsetup/lib/verity/verity_hash.c`
- **Purpose**
  - Builds or verifies dm-verity hash tree and root hash in userspace.
- **Important symbols/config**
  - Limits: `VERITY_MAX_LEVELS 63`, `VERITY_MAX_DIGEST_SIZE 1024`.
  - `hash_levels()` computes per-level block counts and starting positions.
  - `verify_hash_block()` handles hash version ordering difference:
    - version 1: `salt || data`
    - version 0: `data || salt`
  - `create_or_verify()` processes one tree layer with optional zero-padding/spare-area checks.
  - `VERITY_create_or_verify_hash()` orchestrates full-tree pass and root digest compare/write.
- **Dependencies**
  - Crypt hash backend (`crypt_hash_*`), constant-time compare (`crypt_backend_memeq`), device/path helpers, stdio file handles.
- **Integration role**
  - Backend for `VERITY_verify()` and `VERITY_create()`, used by higher-level `VERITY_verify_params` and setup flows.
- **Risks**
  - Extensive offset arithmetic; overflow guards exist but layout bugs remain high-impact.
  - Uses `FILE*` with reopen/`fflush` workaround for cross-platform cache visibility; subtle portability area.
  - Verification failures differentiate data-tree mismatch (`-EPERM`) and root hash mismatch (`-EFAULT`), callers must interpret correctly.
- **Study notes**
  - Tree fanout is `hash_block_size / digest_slot_size` (slot padded to power-of-two for version 1 handling).
  - `VERITY_hash_blocks()` reuses level math with digest size from volume key size; ensure caller-provided params are finalized first.

