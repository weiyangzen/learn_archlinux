# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/bcrypt/bcrypt.go

Source group: `group-035009-fea22c6e43a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/bcrypt/base64.go`

- **Purpose**
  - Implements bcrypt-specific Base64 encoding/decoding (non-standard alphabet `./A-Za-z0-9`) used for bcrypt salt/hash formatting compatibility.

- **Important symbols/config**
  - `alphabet`: bcrypt radix-64 alphabet (different from RFC 4648).
  - `bcEncoding`: `base64.NewEncoding(alphabet)`.
  - `base64Encode(src)`: encodes then strips trailing `=` padding.
  - `base64Decode(src)`: re-adds padding then decodes.

- **Dependencies**
  - Go stdlib `encoding/base64`.

- **Integration role**
  - Utility layer consumed by [`bcrypt.go`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/bcrypt/bcrypt.go) for salt handling and final hash text generation/parsing.

- **Risks / edge cases**
  - `base64Decode` uses `numOfEquals := 4 - (len(src) % 4)`, which appends 4 `=` when input length is already multiple of 4. In this package’s normal bcrypt flows, input lengths are expected non-multiples (e.g., 22-char salt), so this usually works; broader reuse could be fragile.
  - No explicit input validation beyond decoder errors.

- **Study notes**
  - Bcrypt’s string format depends on this custom alphabet and no-padding encoding; compatibility depends on preserving both details.

---

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/bcrypt/bcrypt.go`

- **Purpose**
  - Core bcrypt implementation: password hashing, hash verification, cost extraction, parsing/formatting bcrypt hash strings, and adaptive Blowfish key setup.

- **Important symbols/config**
  - Cost bounds: `MinCost=4`, `MaxCost=31`, `DefaultCost=10`.
  - Version markers: `majorVersion='2'`, `minorVersion='a'`.
  - Size constants: `maxSaltSize=16`, `encodedSaltSize=22`, `encodedHashSize=31`, `minHashSize=59`.
  - Errors: `ErrMismatchedHashAndPassword`, `ErrHashTooShort`, `ErrPasswordTooLong`, `InvalidCostError`, `InvalidHashPrefixError`, `HashVersionTooNewError`.
  - Public API: `GenerateFromPassword`, `CompareHashAndPassword`, `Cost`.
  - Internal flow:
    - `newFromPassword` generates random salt (`crypto/rand`), encodes, computes hash.
    - `newFromHash` parses `$2a$<cost>$<salt><hash>`.
    - `bcrypt` runs Blowfish-based expansion/encryption and encodes 23 bytes (intentional compatibility quirk).
    - `expensiveBlowfishSetup` performs `1<<cost` expansion rounds, includes trailing NUL in key for C-compatibility.

- **Dependencies**
  - Stdlib: `crypto/rand`, `crypto/subtle`, `errors`, `fmt`, `io`, `strconv`.
  - External vendored dependency: `golang.org/x/crypto/blowfish`.
  - Local dependency: custom Base64 helpers in `base64.go`.

- **Integration role**
  - Security primitive implementation used by any code in this vendored tree needing bcrypt password hash creation/verification; exposes stable API and bcrypt wire-format compatibility.

- **Risks / edge cases**
  - CPU cost is exponential (`1<<cost`): high cost values can cause severe latency/DoS risk if attacker-controlled.
  - Passwords >72 bytes are rejected (`ErrPasswordTooLong`), matching bcrypt limitation.
  - Version handling rejects hashes with major version newer than supported.
  - `newFromHash` primarily validates structure via length/version/cost; malformed payload may fail later in decode/compare paths.

- **Study notes**
  - This file intentionally preserves historical bcrypt quirks for interoperability:
    - Uses trailing NUL in key schedule input.
    - Encodes only 23 of 24 encrypted bytes.
  - Constant-time compare is applied to formatted hash bytes to reduce timing leakage during verification.

