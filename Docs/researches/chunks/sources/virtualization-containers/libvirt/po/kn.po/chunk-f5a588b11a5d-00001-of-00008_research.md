### `sources/virtualization-containers/libvirt/po/kn.po` (chunk `00001/00008`)

**Purpose**
- Kannada (`kn`) gettext catalog for libvirt user-facing text (CLI help, daemon logs, validation errors, migration/network/storage/domain messages).
- This chunk is a **partial view** (bytes `0-262144`) and covers header + early message set (roughly symbols/messages starting from help text through many `A*`, `B*`, `C*`, `D*`, `E*`, `F*` entries).

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2025-02-19`
  - `Language: kn`
  - `Plural-Forms: nplurals=1; plural=0;`
- Uses gettext constructs: `msgid`/`msgstr`, plus flags like `fuzzy`, `c-format`, `sh-format`.
- Many format-parameterized strings (`%1$s`, `%2$d`, `%1$llu`, etc.) must stay placeholder-compatible.
- Significant number of untranslated entries in this chunk (`msgstr ""`) and many `#, fuzzy` entries.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `xgettext`, runtime locale loading).
- Libvirt code paths that emit these exact `msgid`s (virsh, libvirtd/virt* daemons, drivers such as QEMU/network/storage).

**Integration role**
- Acts as the Kannada localization layer for libvirt’s diagnostics/help UX.
- When translations are missing or fuzzy/unusable, runtime typically falls back to English `msgid`.

**Risks observed in this chunk**
- **Staleness drift**: PO revision date predates POT creation date, indicating template updates likely not fully merged.
- **Fuzzy mistranslation risk**: visible copy/paste mismatch examples (e.g., `virtlogd` defaults translated as `virtlockd` paths), which can mislead operators.
- **Format-string safety risk**: incorrect placeholder order/type in translated `c-format` entries can trigger runtime format errors.
- **Operational clarity risk**: security/network/migration error messages with incomplete translation may reduce incident response quality.

**Study notes**
- This chunk appears lexically ordered and includes mixed translated/untranslated content; full quality judgment needs remaining chunks (`00002-00008`).
- Recommended verification steps for later pass:
  - `msgfmt --check --check-format` on `kn.po`
  - prioritize non-empty `fuzzy` entries tied to security, migration, storage, and daemon startup/help text.
