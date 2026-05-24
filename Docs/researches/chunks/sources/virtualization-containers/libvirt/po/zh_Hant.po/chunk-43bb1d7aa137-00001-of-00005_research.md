## CHUNK Notes: [`sources/virtualization-containers/libvirt/po/zh_Hant.po`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/zh_Hant.po)

- **Purpose**
  - Traditional Chinese gettext catalog for libvirt UI/CLI/runtime messages.
  - This chunk is the early portion of the file (header + large block of `msgid` entries), mostly with empty `msgstr` (untranslated).

- **Important symbols / configuration**
  - PO header fields: `Project-Id-Version: libvirt 12.0.0`, `Language: zh_Hant`, `Plural-Forms: nplurals=1; plural=0;`.
  - `#, c-format` marks format-checked strings with positional placeholders like `%1$s`, `%2$d`.
  - Source references (`#: ...`) map each string to concrete C files (e.g., `tools/virsh.c`, `src/qemu/...`, `src/conf/...`).
  - Includes many user-facing operational strings: CLI help text, daemon default paths (`$XDG_CONFIG_HOME`, `$XDG_RUNTIME_DIR`), validation and error diagnostics, auth/policy prompts.

- **Dependencies**
  - GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`) and libvirt i18n loading at runtime.
  - Tight coupling to libvirt source message keys; when upstream `msgid` changes, this catalog must be merged/refreshed.
  - Translation platform metadata suggests Weblate-driven updates.

- **Integration role**
  - Central localization layer for multiple libvirt subsystems: virsh/virt-admin tooling, qemu/libxl/lxc/vbox/esx/hyperv drivers, security/auth, networking/storage.
  - A single catalog enables consistent translation across CLI, daemon errors, and policy authorization messages.

- **Risks**
  - Large untranslated surface (`msgstr ""`) means zh_Hant users will see English fallback for many strings.
  - Placeholder integrity risk: `%n$` tokens must be preserved exactly in translations.
  - Security-sensitive prompts (SSH host key verification, access-denied/auth messages) require precise wording to avoid operator mistakes.
  - Chunk is partial; completeness/quality assessment for whole file requires remaining chunks.

- **Study notes**
  - Prioritize translation/review by impact buckets:
    1. Security/auth prompts and destructive action messages.
    2. CLI usage/help for `virsh`/`virt-admin`.
    3. Frequent runtime failures (qemu/network/storage validation errors).
  - Validate with `msgfmt --check-format` and placeholder audits before shipping locale updates.
