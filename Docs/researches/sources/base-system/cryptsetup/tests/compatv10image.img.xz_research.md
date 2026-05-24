# Research: sources/base-system/cryptsetup/tests/compatv10image.img.xz

Source group: `group-001293-6461d34d1d65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/cryptsetup/tests/compatimage2.img.xz`

**Purpose**
- Compressed LUKS2 compatibility test image (`XZ`, single stream/block).
- Used as `IMAGE1` (`compatimage2.img`) in `api-test-2.c` and included in test packaging (`meson.build`, `Makefile.am`).
- Serves as a stable fixture for API-level open/activate/UUID/cipher/offset/keyslot behavior checks.

**Important symbols / configuration found in image metadata**
- LUKS2 magic/version in header (`LUKS\xBA\xBE`, version `0x0002`).
- Embedded JSON metadata (duplicated primary/secondary copy as expected for LUKS2) includes:
  - `keyslots`:
    - Slot `0`: `pbkdf2` (`hash: sha256`, `iterations: 1862`)
    - Slot `1`: `argon2id` (`time: 4`, `memory: 65536`, `cpus: 2`)
    - Both use AF stripes `4000`, AF hash `sha256`
    - Area encryption: `aes-cbc-essiv:sha256`, key size 16 bytes
  - `segments[0]`: `type: crypt`, `offset: 4194304` (4 MiB), sector size 512
  - `digests[0]`: PBKDF2/SHA-256, references both keyslots
  - `config`: `json_size: 12288`, `keyslots_size: 4161536`
- Header UUID matches `api-test-2.c` constant:
  - `28632274-8c8a-493f-835b-da802e1c576b`
- Decompressed size: `4,194,816` bytes (about 4 MiB payload + metadata), compressed `131,316` bytes.

**Dependencies**
- Consumed by cryptsetup test binaries/scripts that require:
  - XZ decompression (`xz -dk/-cd`)
  - Loop device setup (in tests)
  - libcryptsetup + crypto backend support for LUKS2, PBKDF2/Argon2id, AES-CBC-ESSIV-SHA256.

**Integration role**
- API regression anchor in `api-test-2.c`:
  - attach loop to `compatimage2.img`
  - load as LUKS2
  - verify UUID/cipher/mode/key size/data offset (`8192` sectors)
  - activate via key material and passphrase
  - FIPS-gated behavior: Argon2 slot checks are skipped under FIPS.
- Also distributed into build/test dir via `meson.build`.

**Risks**
- Fixture is highly coupled to hardcoded expectations in tests (UUID, offset, cipher/mode, known digest behavior).
- Any intentional regeneration of this image must keep test constants synchronized.
- FIPS differences can mask slot-1 (Argon2id) behavior coverage.

**Study notes**
- This is not just “random encrypted data”: it contains deterministic metadata crafted to exercise mixed-KDF LUKS2 compatibility.
- The very high compression ratio indicates mostly predictable/zero-like encrypted payload pattern after fixture construction.

---

### FILE: `sources/base-system/cryptsetup/tests/compatv10image.img.xz`

**Purpose**
- Compressed legacy LUKS1 “v1.0-style” compatibility image used in shell compatibility tests (`compat-test`, `compat-test2`).
- Specifically used to validate older header/keyslot layout handling (commented in tests as “V1.0 header - not aligned first keyslot”).

**Important symbols / configuration from header**
- LUKS1 magic/version (`LUKS\xBA\xBE`, version `0x0001`).
- Header strings:
  - cipher name: `aes`
  - mode: `cbc-plain`
  - hash spec: `sha1`
- UUID in header:
  - `e0d6124b-f9b7-4592-8c27-5adaddb7f1a4`
- Anti-forensic stripe count appears as `0x00000fa0` (= `4000`) in keyslot records.
- Keyslot material offset progression reflects non-modern layout expectations used for compatibility validation.
- Decompressed size: `10,240,000` bytes, compressed `66,688` bytes.

**Dependencies**
- Test scripts rely on:
  - `xz -cd` extraction
  - `cryptsetup` LUKS1 open/close/header backup paths
  - root privileges + mapper/loop support for full flow tests.

**Integration role**
- In `compat-test`/`compat-test2`:
  - decompressed to `IMG10`
  - opened with known passphrase
  - integrity checked via known SHA1 of mapped plaintext
  - exercised with `luksHeaderBackup` + open with `--header` backup
  - wrong-passphrase denial path validated.
- Complements modern images by preserving coverage for old on-disk format edge cases.

**Risks**
- Legacy algorithms (`cbc-plain`, `sha1`) are intentionally weak by modern standards; use is test-only.
- Environmental absence of permissive legacy crypto policy/FIPS constraints can skip or fail these tests.
- If this binary fixture changes, expected test hashes and behavior in shell scripts may break.

**Study notes**
- This image is a compatibility corpus artifact, not a secure default template.
- Its value is in preserving behavior against historically formatted headers/keyslots.

---

### FILE: `sources/base-system/cryptsetup/tests/crypto-check.c`

**Purpose**
- Small CLI utility (`crypto-check`) that probes crypto primitive availability and FIPS status in test environments.
- Built in tests (`meson.build`, `Makefile.am`), reused by many shell tests as capability gate.

**Important symbols / behavior**
- `check_cipher(alg, mode, key_bits)`:
  - validates key size is byte-aligned and <= 256-byte local buffer.
  - fills key via `crypt_backend_rng(...)`.
  - checks userspace backend with `crypt_cipher_init/destroy`.
  - checks kernel crypto path with `crypt_cipher_check_kernel(...)`.
- `check_hash(hash)`:
  - verifies hash known (`crypt_hash_size >= 0`)
  - init/destroy hash handle.
- subcommands:
  - `version`
  - `fips_mode`
  - `fips_mode_kernel`
  - `hash <alg>`
  - `cipher <alg> <mode> [key_bits]` (default `256` bits)
- backend lifecycle:
  - skips full backend init for pure `fips_mode` / `fips_mode_kernel` fast paths.
  - otherwise requires `crypt_backend_init()` and always `crypt_backend_destroy()` before exit.

**Dependencies**
- Internal backend API header: `crypto_backend/crypto_backend.h`
- libcrypto backend symbols (linked as `libcrypto_backend` in meson).
- Standard C runtime; invoked from shell scripts.

**Integration role**
- Called by tests like `compat-test`, `reencryption-compat-test`, `00modules-test`, `tcrypt-compat-test`, `luks1-compat-test`.
- Acts as preflight/feature-gating to skip or adapt test paths (especially under FIPS or missing kernel/userspace crypto support).

**Risks**
- CLI parsing is intentionally strict; malformed key size exits through help.
- Default key size assumption (256) may not match every cipher/mode combo unless explicitly overridden by caller.
- Error message for backend init lacks trailing newline (`"Crypto backend init error."`) which can slightly degrade log readability.
- `strcmp` usage relies on transitive includes from backend headers; portability depends on that include chain.

**Study notes**
- This utility is a probe, not a benchmark or exhaustive validation tool.
- It deliberately checks both userspace and kernel paths, which is crucial for dm-crypt test reliability.

