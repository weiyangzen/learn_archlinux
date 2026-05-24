## `sources/security/gnupg/po/nl.po` (CHUNK `ab2a3d16fda3-00002-of-00002`)

- **Purpose**: Dutch (`nl`) gettext catalog content for GnuPG user-facing text, mainly error/status/help strings for certificate validation, network lookups, Assuan IPC tooling, config management, and smartcard operations.
- **Chunk scope note**: This is a partial tail chunk (bytes `262144-277981`) and begins mid-fragment (`n"`), so file header/context (metadata, plural forms, etc.) is not visible here.

- **Important symbols/configuration**
  - `msgid`/`msgstr` pairs, many with `#, c-format`, meaning placeholder fidelity (`%s`, `%u`, `%d`) is required.
  - Security/network validation strings: LDAP URL checks, OCSP request/response handling, CRL checks, certificate chain/revocation status.
  - IPC/service terms indicate component wiring: `assuan_inquire`, `dirmngr`, `keyboxd`, socket/ADDR connection options.
  - CLI/help text for tools like `@GPG@-connect-agent`, `@GPGCONF@`, `gpg-check-pattern`; includes option descriptions and usage/syntax blocks.
  - Smartcard/YubiKey strings include destructive-flow warnings (UIF/factory reset), key replacement prompts, KDF/PIN setup.
  - `#~ msgid` entries are obsolete/fuzzy-retired strings preserved by gettext tooling.

- **Dependencies implied by strings**
  - GNU gettext runtime and PO compilation pipeline.
  - Upstream C modules emitting these exact `msgid`s (OCSP/CRL, LDAP, Assuan, card daemon flows).
  - Crypto/cert stack references in text (`gcry_md_open`, `ksba_cert_hash`) imply libgcrypt/KSBA-related call sites in source.

- **Integration role**
  - Provides localized diagnostics and operational guidance for security-critical workflows; operators rely on these strings during cert validation, daemon connectivity issues, and key/card management.
  - Acts as a contract with source code: `msgid` identity and format specifiers must match compiled call sites.

- **Risks**
  - Placeholder mismatch in `c-format` entries can cause runtime format errors or malformed output.
  - Translation wording drift in security states (`revoked`, `good`, “too old/non-current/future status”) can mislead operator decisions.
  - Obsolete `#~` entries may hide stale terminology if later reintroduced without review.
  - Multi-line help/usage translations can desync from actual option behavior after upstream CLI changes.

- **Study notes**
  - For code-to-text traceability, search source tree by exact `msgid` (e.g., OCSP/Assuan messages) to map each string to module/function ownership.
  - Prioritize review of high-impact phrases: revocation outcomes, trust/issuer failures, and interactive card-reset warnings.
  - Validate Dutch strings with `msgfmt --check-format` in CI to catch format-specifier regressions early.
