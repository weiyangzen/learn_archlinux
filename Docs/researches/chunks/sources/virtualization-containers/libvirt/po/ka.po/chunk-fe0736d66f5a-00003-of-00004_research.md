## CHUNK Research Notes: `sources/virtualization-containers/libvirt/po/ka.po` (bytes 524288–786432)

**Purpose**
- Georgian (`ka`) gettext catalog segment for libvirt/virsh runtime and CLI text.
- This slice is dominated by error/reporting strings (`failed`, `invalid`, `missing`, `unsupported`, `unknown`) plus command help text.

**Important symbols/configuration**
- PO structure: `msgid` (source English), `msgstr` (Georgian translation).
- `#, c-format` markers indicate positional format tokens like `%1$s`, `%2$d`, `%1$zu`; translations must preserve token count/order.
- Many `msgstr ""` entries here are untranslated; some are translated (e.g., `failed`, `network`, `operation failed`, `unknown error`, etc.).
- Includes CLI option/help phrasing (`--wait`, `--active`, migration/storage/network verbs), so wording affects operator UX.

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and libvirt’s i18n loading at runtime.
- Tight coupling to libvirt subsystems surfaced in messages: QEMU, Xen/libxenlight, LXC, storage backends (RBD/iSCSI/NFS/gluster), networking, migration, security (SELinux/AppArmor), guest agent/QMP.

**Integration role**
- Central localization layer for diagnostics and `virsh` command guidance.
- Bridges low-level subsystem failures into user-visible Georgian text across daemon, drivers, and tools.

**Risks**
- Placeholder corruption risk in translated `c-format` strings (can cause runtime formatting errors or misleading diagnostics).
- Large untranslated surface means mixed-language UX and weaker operability for Georgian users.
- Chunk boundary shows truncation mid-entry (`"zero-copy ... მ"`), so this is not a self-contained semantic unit.
- Inconsistent terminology risk across repeated concepts (`domain`, `pool`, `snapshot`, `network`, `hostdev`).

**Study notes**
- Prioritize auditing `c-format` entries first (token safety over style).
- Normalize glossary for frequent infra terms (domain/guest, pool/volume, snapshot/checkpoint, migration flags).
- Keep XML/CLI literals and option names unmodified in translation.
- For future passes, group by error families (`failed to`, `invalid`, `missing`, `unsupported`) to improve consistency and review speed.
