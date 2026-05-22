# Research: sources/arch-packaging/pacman/scripts/pacman-key.sh.in

## Purpose
Administrative frontend for pacman trust management: initialize keyring, import/export keys, fetch/refresh keys, sign trusted keys, verify signatures, and update trust DB.

## Important symbols/config
- Version/config substitutions:
  - `myver=@PACKAGE_VERSION@`
  - default config `@sysconfdir@/pacman.conf`
  - default keyring import dir `@keyringdir@`
- Operation flags enforce one primary operation per invocation (`ADD`, `DELETE`, `EXPORT`, `INIT`, `POPULATE`, `VERIFY`, etc.).
- Key functions:
  - `initialize`: creates/fixes keyring files (`pubring.gpg`, `secring.gpg`, `trustdb.gpg`), `gpg.conf`, `gpg-agent.conf`, and generates local master key if absent.
  - `populate_keyring`: imports packaged keyrings, local-signs trusted keys, imports ownertrust, disables revoked keys.
  - `receive_keys`/`refresh_keys`: combines WKD/email paths with keyserver fallback.
  - `verify_sig`: rejects armored signatures for package verification and requires `TRUST_FULLY|TRUST_ULTIMATE`.
- Runtime GPG command wrapper: `GPG_PACMAN=(gpg --homedir ... --no-permission-warning [--keyserver ...])`.

## Dependencies
- Requires `gpg`; also uses `vercmp`, `pacman-conf`, and libmakepkg `message`/`parseopts`.
- Uses gettext/ngettext where available.

## Integration role
- Canonical trust/key lifecycle tool for pacman ecosystem.
- Supports distro-provided keyring bootstrap (`--populate`) and local policy updates (`--lsign-key`, `--updatedb`).

## Risks
- Many operations require root; misuse can alter global package trust.
- Network-dependent key retrieval can fail ambiguously depending on WKD/keyserver state.
- Script performs interactive-like key editing/signing via command-fed gpg; behavior can change with gpg output/UX shifts.

## Study notes
- Strong guardrails: operation count validation, explicit permission checks, and key existence checks before destructive actions.
- Uses trustdb update as cross-cutting post-operation step when mutations occur.
