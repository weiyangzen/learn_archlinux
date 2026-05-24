### `sources/base-system/util-linux/po/it.po` (CHUNK `00001/00004`)

**Purpose**
- Italian gettext catalog for `util-linux`, mapping English `msgid` strings to Italian `msgstr`.
- Covers user-facing text across many low-level tools (`fdisk`, `sfdisk`, `cfdisk`, `mkswap`, `mount`/`umount`, `login` utilities, etc.), including warnings and destructive-operation prompts.

**Important symbols / configuration in this chunk**
- PO header metadata:
  - `Project-Id-Version: util-linux-ng 2.13.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2008-04-18`
  - `Language: it`, UTF-8 content.
- Standard gettext structure:
  - `#: path:line` source references.
  - Flags like `#, fuzzy` and `#, c-format`.
  - `msgid` / `msgstr` pairs.
- Catalog includes:
  - CLI usage/help text.
  - Error paths and validation messages.
  - Partition type names (GPT/MBR enums from `include/pt-gpt-partnames.h`, `include/pt-mbr-partnames.h`).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and util-linux NLS build flow.
- Runtime locale selection (`LANG=it*`) and libc gettext lookup.
- Tight coupling to upstream source strings: when `msgid` changes, this catalog must be merged/refreshed.

**Integration role**
- Central Italian localization layer for many binaries in one catalog.
- Affects operator comprehension for storage and system-admin commands, including irreversible actions (partition writes, wipe/discard flows, swap setup, mount errors).

**Risks observed in this chunk**
- High translation drift: POT is 2026, PO revision is 2008.
- Many entries are `fuzzy` or empty `msgstr`, implying fallback to English or potentially incorrect Italian.
- Some fuzzy mappings appear semantically wrong (example pattern: generic “invalid …” mapped to old “id non valido”), risky for diagnostics clarity.
- `c-format` strings require strict placeholder parity; stale translations can cause runtime formatting issues if unchecked.
- This chunk ends mid-entry (partial file view), so completeness cannot be concluded yet.

**Study notes / next checks**
- Run quality passes:
  - `msgfmt -c` for format-string validation.
  - `msgattrib --untranslated --fuzzy` to quantify gaps.
- Prioritize reviewing strings tied to destructive operations and safety prompts (`fdisk/sfdisk/cfdisk/mkswap`).
- Confirm yes/no localized prompts remain compatible with parser behavior (`rpmatch`-style interactions in some tools).
