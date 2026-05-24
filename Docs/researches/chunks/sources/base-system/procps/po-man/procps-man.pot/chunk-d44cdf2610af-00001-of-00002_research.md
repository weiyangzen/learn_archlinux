## Chunk Research Notes: `sources/base-system/procps/po-man/procps-man.pot` (bytes 0-262144)

- **Purpose**
  - This is a gettext POT template for procps-ng manpages, not executable code.
  - It centralizes translatable `msgid` strings extracted from roff man sources (e.g., `../man/free.1`, `../man/ps.1`, `../man/top.1`) so translators can produce localized PO files.

- **Important symbols / configuration**
  - Template metadata block: `Project-Id-Version`, `POT-Creation-Date`, `Report-Msgid-Bugs-To`, charset/encoding headers.
  - Translation units use gettext structure: `msgid` (source text), `msgstr` (translation placeholder), with source references `#:` and format hints (`#, no-wrap`, `type: TH/SH/TP/...`).
  - Embedded manpage markup tokens are preserved inside strings (`B<...>`, `I<...>`, escapes like `\\[oq]`), so translators must not break roff syntax.
  - This chunk covers large portions of docs for `free`, `kill`, `pgrep/pkill/pidwait`, `pidof`, `pmap`, `pwdx`, `skill/snice`, `slabtop`, `sysctl`, `sysctl.conf`, `tload`, `uptime`, `vmstat`, `w`, `watch`, `ps`, and the beginning of `top`.

- **Dependencies**
  - Build/doc toolchain dependencies: gettext extraction/merge flow and groff/man rendering conventions.
  - Runtime conceptual dependencies described by docs: Linux `/proc` interfaces (`/proc/meminfo`, `/proc/sys`, `/proc/slabinfo`, `/proc/loadavg`, etc.), kernel features (`pidfd_*`, namespaces, cgroups, overcommit behavior, systemd session data).
  - Cross-manpage references are extensive (`SEE ALSO` links among procps tools and kernel manpages).

- **Integration role**
  - Acts as the i18n source-of-truth for procps manual text during release/build.
  - Changes here propagate to localized manpages after PO updates; this directly affects user-facing CLI documentation quality and consistency.
  - Serves as a map of command semantics/options for distro docs QA and translation QA.

- **Risks / caveats**
  - Translation breakage risk is high if roff/gettext escape sequences are altered.
  - Semantic drift risk: docs may mention kernel/systemd behavior that differs across distro/kernel versions.
  - Some options are mode/platform dependent (`systemd` vs non-systemd behavior, namespace/root requirements, `subset=pid` mount effects, kernel-version feature gates).
  - This is a partial chunk; `top(1)` and possibly later entries are incomplete in this view.

- **Study notes**
  - Treat this file as documentation data, not logic; validate behavior against underlying command implementations when accuracy matters.
  - For research, follow `#:` references back to specific man source files for context around each string block.
  - Prioritize high-impact docs sections for correctness checks: option semantics, exit codes, environment variables, kernel/version constraints, and warning/BUGS sections.
