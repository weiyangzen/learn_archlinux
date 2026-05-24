## `sources/virtualization-containers/libvirt/po/sr@latin.po` (chunk `00003/00004`)

**Purpose**
- GNU gettext catalog segment for Serbian Latin (`sr@latin`) localization of libvirt/virsh strings.
- This chunk is mostly operational/diagnostic text for CLI commands and runtime failures (domains, migration, storage, network, device hotplug, QEMU/Xen/LXC interactions).

**Important symbols/configuration**
- `msgid`/`msgstr` pairs define source English text and localized output.
- `#, c-format` marks format-checked strings with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
- `#, fuzzy` marks potentially stale/approximate translations needing review.
- Many `msgstr ""` entries are untranslated in this span.
- String content includes command flags/options and XML attribute names (`--event`, `--timeout`, `<virtualport>`, `type=`, `path=`, etc.), so exact token fidelity matters.

**Dependencies**
- gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
- libvirt/virsh code paths that emit these `msgid` keys.
- Translator QA for placeholder and punctuation correctness.

**Integration role**
- User-facing localization layer for virsh help text, command validation errors, and hypervisor/backend failures.
- Cross-cuts many subsystems: migration, snapshots/checkpoints, block jobs, network filters/ports, secrets, CPU/memory tuning, node devices, security labeling, protocol/backend capability checks.

**Risks**
- Placeholder mismatch or reordered specifiers can cause runtime formatting errors or misleading diagnostics.
- Fuzzy/untranslated entries lead to mixed-language UX and harder troubleshooting.
- Inconsistent translation of technical tokens/flags may confuse CLI usage and scriptability.
- Escaping/newline-sensitive strings (including quoted XML snippets and `\n`) can break readability if edited incorrectly.

**Study notes**
- Treat this chunk as a high-density error/CLI surface map for libvirt behavior.
- Prioritize QA on `c-format` and migration/storage/security messages (highest operational impact).
- Keep command options, XML element names, and protocol identifiers untranslated where they are literal interfaces.
- Since this is a partial chunk, verify surrounding file metadata (headers/plural forms) in other chunks before final i18n conclusions.
