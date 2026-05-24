# Research: sources/security/gnupg/doc/gpg.texi

Source group: `group-026447-3af9818cfe82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/doc/gpg.texi`

**Purpose**
- Texinfo source for the `gpg` manual/chapter (“Invoking GPG”), covering CLI commands, options, config files, unattended usage, interoperability, warnings, and return semantics.
- Acts as canonical user-facing behavior spec for OpenPGP operations in GnuPG (sign/encrypt/decrypt/verify/key management).

**Important symbols/configuration**
- Structural Texinfo markers: `@node`, `@section`, `@subsection`, `@table`, `@menu`, `@mansect`, `@manpage`.
- Macro usage: `@gpgname`, `@value{...}`, `@option{...}`, `@command{...}`, `@file{...}` for shared naming and generated docs.
- Core machine-interface guidance: `--with-colons`, `--status-fd`, `--command-fd`, and references to `doc/DETAILS`.
- Security/compliance controls documented in depth: trust models (`pgp`, `tofu`, `tofu+pgp`, `always`), algorithm policy options, PQC toggles (`--require-pqc-encryption`), key retrieval/import behaviors, and deprecated/obsolete flags.

**Dependencies**
- Documentation build/include dependencies: `defs.inc`, `opt-homedir.texi`, `specify-user-id.texi`, `trust-values.texi`, `see-also-note.texi`.
- Runtime component dependencies described: `gpg-agent`, `dirmngr`, `keyboxd`, smartcard/TPM paths, keyserver/WKD/DANE/LDAP mechanisms.
- External integration dependency explicitly recommended: GPGME for programmatic use instead of parsing human output.

**Integration role**
- Bridge between implementation and operators/scripters: defines expected CLI semantics and safe automation patterns.
- Supplies content for generated man page (`gpg.1`) and Info/PDF docs; this file is effectively part of the public interface contract.
- Centralizes migration and compatibility behavior (legacy keyrings, deprecated options, RFC/PGP compatibility modes).

**Risks**
- High drift risk: huge option surface with many deprecated/alias behaviors can become inconsistent with code over time.
- Security misuse risk if readers apply dangerous flags (`--rfc2440`, `--ignore-mdc-error`, inline passphrase options, `--trust-model always`, `--lock-never`) without context.
- Automation fragility risk if users ignore warnings and parse human-readable output instead of status/colon formats.
- Legacy/compatibility text can mislead if consumers don’t distinguish version-specific behavior (notably 2.1+/2.2+/2.4+ notes).

**Study notes**
- Treat this as an API reference, not just user help; many script contracts are defined here.
- Prioritize sections: unattended usage, trust/compliance, import/export filters, and key-management quick commands.
- Cross-check with `doc/DETAILS` and runtime configs (`gpg.conf`, `common.conf`, `dirmngr.conf`) when implementing tooling.
- When auditing security posture, focus on defaults vs override flags and explicit warnings in this document.

