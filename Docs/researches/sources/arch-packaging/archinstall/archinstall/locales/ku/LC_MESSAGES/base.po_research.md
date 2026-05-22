# Research: sources/arch-packaging/archinstall/archinstall/locales/ku/LC_MESSAGES/base.po

## Purpose
Primary Kurdish (`ku`) gettext translation source for Archinstall’s `base` domain. Defines human-editable `msgid` -> `msgstr` mappings that compile into runtime `base.mo`.

## Important Symbols / Config
- Header block:
  - `Language: ku`
  - `Language-Team: Cyaxares`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.8`
- Structural elements:
  - Standard gettext entries (`msgid`, `msgstr`), multiline strings, comment flags.
  - `#, python-brace-format` tags for interpolation-sensitive strings.
  - `#, fuzzy` tags marking uncertain/needs-review translations.
- Scale/health metrics (from gettext tooling and file scan):
  - `557 translated`, `61 fuzzy`, `49 untranslated`.
  - `668` total `msgid` entries in file.
  - `28` entries explicitly tagged `python-brace-format`.
  - `77` lines matching empty `msgstr ""` declarations (includes header + untranslated entries).

## Dependencies
- Consumed by gettext compiler (`msgfmt`) to produce `base.mo`.
- Coupled with Archinstall source strings; any upstream `msgid` mutation invalidates old translations.
- Depends on translator discipline for placeholders (`{}`, `{error}`, `{max_downloads}`, etc.) and escape sequences.

## Integration Role
- Provides user-facing Kurdish text for nearly all installer workflows:
  - system identity/timezone/locale
  - user/sudo/root credential prompts
  - block device selection, partitioning, mountpoints, encryption, LVM, Btrfs subvolumes/snapshots
  - package/profile/greeter selection
  - networking (interfaces, DNS, Wi-Fi)
  - pacman behavior (parallel downloads, color)
  - bootloader options (including removable media/NVRAM variants)
  - accessibility/help/navigation key hints
  - newer security and UX flows (U2F/HSM, credential file encryption)

## Risks
- Coverage gaps remain: untranslated strings near newer features (e.g., print service, compression algorithm, bootloader/location variants, KDE flavor descriptors, password strength labels).
- Fuzzy entries can be semantically wrong despite being non-empty (examples include reused translations with mismatched domain meaning).
- Formatting hazards:
  - one translation contains literal `\r\n` (Nvidia compatibility line), confirmed by tooling warning.
  - multiple brace-format entries require strict placeholder parity to avoid runtime exceptions.
- Terminology consistency risk: mixed translations for similar UI concepts (e.g., “NetworkManager” vs “Network Manager”, varied “default/berdest” patterns).

## Study Notes
- File was reviewed fully (2235 lines) in ordered chunks and cross-checked with `msgfmt --statistics`.
- Translation quality appears usable for core installer flows but incomplete for recently added UI surface.
- Recommended maintenance focus:
  - resolve all untranslated `msgstr` entries,
  - audit all `fuzzy` items for semantic correctness,
  - run placeholder/escape validation before catalog compilation.
