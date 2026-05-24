### CHUNK Notes — `sources/virtualization-containers/libvirt/po/ca.po` (bytes `0-262144`)

**Purpose**
- Catalan (`ca`) gettext catalog for libvirt user-facing text.
- Maps English `msgid` strings to Catalan `msgstr` for CLI help, daemon messages, runtime errors, and status output.

**Important symbols / configuration**
- Header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2018-02-24`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses gettext conventions: `msgid`, `msgstr`, `#, c-format`, `#, fuzzy`.
- Heavy use of positional format placeholders like `%1$s`, `%2$d`, `%1$llu`; these must be preserved exactly in translations.
- Contains many untranslated entries (`msgstr ""`) and fuzzy entries, indicating partial/stale localization.

**Dependencies**
- Depends on GNU gettext toolchain and runtime locale resolution.
- Formatting safety depends on `msgfmt` validation for `c-format` placeholders.
- Coupled to libvirt source strings generated from POT; when source strings change, PO needs refresh/merge.

**Integration role**
- Provides Catalan localization across multiple libvirt surfaces shown in this chunk:
  - `virsh`/CLI usage and help text.
  - Daemon/service text (`virtlockd`, `virtlogd`, admin server messaging).
  - Domain/network/storage/auth/migration/CPU/QEMU error messages.
- If missing, libvirt falls back to English for those messages.

**Risks observed in this chunk**
- Metadata drift risk: very old PO revision date vs recent POT date suggests high untranslated/backlog risk.
- `#, fuzzy` entries can produce incorrect or low-confidence translations.
- `c-format` strings are error-prone; placeholder mismatch can break output or trigger runtime formatting issues.
- Security/ops-critical messages (SSH host key verification, auth failures, migration/storage errors) are present; poor translation quality can affect operator response.

**Study notes**
- Treat this as a partial view (`chunk 1/4`): completeness and file validity cannot be concluded yet.
- Next checks after all chunks:
  - Run `msgfmt --check` on `ca.po`.
  - Quantify untranslated/fuzzy entries.
  - Review high-impact domains first: auth, TLS/SSH, migration, storage, and destructive operations.
