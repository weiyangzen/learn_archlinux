# Research: sources/security/gnupg/g13/t-g13tuple.c

Source group: `group-026469-81a11124e7bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/g13/sh-dmcrypt.c`

- **Purpose**: Implements low-level DM-crypt lifecycle for `g13-syshelp`: create, mount, unmount, suspend (with key wipe), and resume encrypted block-device containers.
- **Important symbols/config**:
  - Layout constants define on-disk format: `SECTOR_SIZE=512`, `PHY_SECTOR_SIZE=4096`, `SETUP_AREA_SECTORS=32`, header/footer copy counts, and minimum encrypted span.
  - `mk_setup_area_prefix()` builds a 32-byte private G13 packet prefix (`"GnuPG/G13"`, format version, copy counts, setup-area size).
  - Keyblob tuple tags used heavily: `KEYBLOB_TAG_*` for container type, sizes, offsets, algorithm string, encrypted key, header copy.
- **Dependencies**:
  - GnuPG internals: tuple/keyblob helpers (`g13tuple`, `keyblob`), secure memory wiping, `gcry_randomize`, `gnupg_exec_tool`, status/log/error layers.
  - External binaries: `/sbin/dmsetup`, `/bin/mount`, `/bin/umount`, `/bin/findmnt`, `/bin/fuser`.
  - Linux block metadata (`stat`, `major/minor`) and DM device-mapper behavior.
- **Integration role**:
  - Backend bridge between decrypted keyblob metadata and kernel dm-crypt mapping commands.
  - Enforces structural consistency checks at mount/resume time (`CONT_NSEC`, `ENC_NSEC`, `ENC_OFF`).
  - Emits plain-device status (`STATUS_PLAINDEV`) for upper layers after successful mapping.
- **Risks / edge cases**:
  - `check_blockdev()` depends on parsing `dmsetup deps` text output; format changes could break busy checks.
  - Device identity for operations is derived from username/label naming convention; collision/label mismatch could target wrong mapper path.
  - Hardcoded 16-byte key path (AES-128-style) and algorithm defaults reduce agility; filler is used to mask key-size assumptions.
  - “Fixme” notes indicate missing validation that a busy mapper device is truly a G13 container before unmount/suspend.
- **Study notes**:
  - Trace tuple schema end-to-end (`create -> encrypt keyblob -> read/decrypt -> mount/resume`) to understand trust boundaries.
  - Compare dmsetup table strings in create/mount with suspend/resume message flow (`key wipe` / `key set`).

---

### `sources/security/gnupg/g13/suspend.c`

- **Purpose**: High-level `g13` commands for suspend/resume that decide when to delegate to privileged syshelp backend.
- **Important symbols/config**:
  - `g13_suspend_container()` and `g13_resume_container()` are the public entry points.
  - `needs_syshelp` heuristic: currently `strncmp(filename, "/dev/", 5)`; non-device paths return `GPG_ERR_NOT_SUPPORTED`.
  - Resume pipeline: read encrypted keyblob (`g13_keyblob_read`) → decrypt (`g13_keyblob_decrypt`) → parse tuples (`create_tupledesc`) → validate content type → backend resume (`be_resume_container`).
- **Dependencies**:
  - Backend API (`be_suspend_container`, `be_resume_container`, `be_is_supported_conttype`).
  - Keyblob and tuple parsers.
  - Server-side decrypt helper (`g13_keyblob_decrypt` from `server.h`).
- **Integration role**:
  - Orchestrates user-facing resume/suspend operations and performs type validation before backend activation.
  - Acts as policy gate deciding when privileged helper is required.
- **Risks / edge cases**:
  - `/dev/` prefix heuristic is acknowledged as incomplete (FIXME); may misclassify valid containers.
  - `mountpoint_buffer` is allocated variable but unused in shown code (maintenance smell).
  - Security assumption noted in comment: keyblob read from device by non-syshelp path may rely on world-readable access.
- **Study notes**:
  - Follow how `conttype` is encoded as 2 bytes in tuples and mapped to backend implementations.
  - Check where `g13_keyblob_read` enforces integrity/authenticity before decrypt.

---

### `sources/security/gnupg/g13/suspend.h`

- **Purpose**: Minimal interface header exposing suspend/resume container APIs.
- **Important symbols/config**:
  - Declarations: `g13_suspend_container(ctrl_t,const char*)`, `g13_resume_container(ctrl_t,const char*)`.
  - Include guard: `G13_SUSPEND_H`.
- **Dependencies**:
  - Relies on shared types (`gpg_error_t`, `ctrl_t`) from broader G13 headers.
- **Integration role**:
  - Connects command/control layers to suspend/resume implementation in `suspend.c`.
- **Risks / edge cases**:
  - No direct logic; risk is interface drift if implementation signatures change without header sync.
- **Study notes**:
  - Useful anchor for call-graph searches when mapping container lifecycle entry points.

---

### `sources/security/gnupg/g13/t-g13tuple.c`

- **Purpose**: Module test for tuple integer encoding/decoding behavior (`append_tuple_uint`, `find_tuple_uint`) and raw tuple retrieval.
- **Important symbols/config**:
  - Test vector table `tv[]` covers valid/invalid variable-length integer encodings and expected `gpg_err_code_t`.
  - Builds two tuple blobs:
    - `mb`: raw test byte sequences.
    - `mb2`: canonical encodings from `append_tuple_uint` for valid cases.
  - Verifies three paths per case: decode from raw tuples, decode from canonical tuples, and byte-for-byte retrieval via `find_tuple`.
- **Dependencies**:
  - Tuple/keyblob APIs, membuf utilities, libgpg-error string/error helpers.
  - Standalone test harness with simple option parsing (`--verbose`, `--debug`).
- **Integration role**:
  - Regression safety for keyblob tuple numeric semantics used by container metadata (sizes, offsets, type tags).
- **Risks / edge cases**:
  - Focused only on integer tuple logic; does not exercise full keyblob crypto or malformed container packet structures.
  - Exits on setup failures; limited diagnostics granularity beyond stderr messages and `errcount`.
- **Study notes**:
  - Use this as a spec for accepted tuple integer wire format and overflow/range rejection behavior (`GPG_ERR_ERANGE`, `GPG_ERR_NOT_FOUND`).

