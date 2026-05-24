## CHUNK Notes: [sources/virtualization-containers/libvirt/po/zh_CN.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/zh_CN.po)

**Purpose**
- This chunk is a Chinese (`zh_CN`) gettext catalog segment for libvirt/virsh runtime messages, mostly error/report strings across VM lifecycle, disk/network parsing, migration, QEMU, DBus/HAL, and device configuration paths.

**Important symbols/configuration**
- `msgid` / `msgstr`: source English string to translated Chinese string mapping.
- `#~`: obsolete/deprecated entries kept in PO history (not active in final MO output).
- `#, fuzzy`: translation marked uncertain/outdated and requiring review.
- `%s`, `%d`, `%llu`, etc.: format placeholders that must stay semantically aligned with source.
- Many strings are validation/enforcement text (`unknown ...`, `missing ...`, `invalid ...`, `not supported ...`), indicating parser/config guardrails.

**Dependencies**
- GNU gettext toolchain (`xgettext`/`msgmerge`/`msgfmt`) and libvirt i18n build flow.
- Upstream libvirt source message keys: translation correctness depends on exact `msgid` continuity.

**Integration role**
- Feeds localized CLI/daemon diagnostics for Chinese users, especially in virsh operations (domain start/shutdown/save/restore), XML parsing, migration checks, and backend capability errors.
- Even obsolete/fuzzy entries reflect historical message evolution and help translators sync with upstream changes.

**Risks**
- High volume of `#~` and `fuzzy` entries suggests drift; untranslated or stale messages may fall back to English.
- Potential placeholder/order mismatches can break runtime formatting or produce misleading diagnostics.
- Some translations appear semantically off or typo-prone, which can reduce troubleshooting clarity for operators.

**Study notes**
- Treat this chunk as localization maintenance data, not feature logic.
- For quality review, prioritize:
  1. Active (non-`#~`) entries with `fuzzy`.
  2. Placeholder parity checks between `msgid` and `msgstr`.
  3. Critical operational domains: migration, storage chain/backing files, QEMU capabilities, networking/bridge, security/auth.
