# Research: sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po/chunk-6f13d3845b47-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po/chunk-6f13d3845b47-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po/chunk-6f13d3845b47-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po/chunk-6f13d3845b47-00004-of-00005_research.md` |
| 5 | 1048576-1094463 | `Docs/researches/chunks/sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po/chunk-6f13d3845b47-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6f13d3845b47-00001-of-00005`

## `sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po` (chunk 1/5)

- **Purpose**: GNU gettext PO catalog for Japanese localization of Podman Markdown manpages. This chunk shows the catalog header plus a large set of extracted English source strings (`msgid`) from many CLI docs.
- **Important symbols/configuration**:
  - PO metadata header includes `Language: ja`, `Plural-Forms: nplurals=1; plural=0;`, `Generated-By: Babel 2.12.1`, `POT-Creation-Date: 2023-08-29`.
  - File is marked `#, fuzzy`, and nearly all entries here have empty `msgstr ""`, indicating untranslated or not yet finalized content.
  - Extensive source references (`#:`) map each string to specific Markdown manpage files/lines (e.g., `podman-build.1.md`, `podman-auto-update.1.md`).
  - Strings include section headers (`NAME`, `SYNOPSIS`, `DESCRIPTION`, `OPTIONS`, `EXAMPLES`, `SEE ALSO`) and many option descriptions, placeholders, and table labels.
- **Dependencies**:
  - Depends on upstream English docs under `docs/source/markdown/*.md`.
  - Depends on gettext/Babel extraction and PO tooling behavior (escaping, multiline handling, `python-format` markers).
  - Cross-doc links embedded in strings reference external docs (containers.conf, registries.conf, buildah/crun/runc/systemd manpages).
- **Integration role**:
  - Acts as the translation layer used by the documentation build to generate Japanese localized manpages/content.
  - Central aggregation point: one PO file contains strings from many command docs, so translation coverage here directly impacts JA docs breadth.
- **Risks**:
  - High untranslated surface (`msgstr` empty) means Japanese output may fall back to English extensively.
  - Placeholder/format integrity risk (`python-format`, inline backticks, escaped sequences) can break rendering if translated incorrectly.
  - Drift risk: source docs evolve quickly (many Podman flags/options); stale PO entries can produce outdated localized guidance.
  - Monolithic size increases merge conflict and reviewer burden.
- **Study notes**:
  - This chunk heavily covers `attach`, `auto-update`, and especially `build` option semantics, then begins later command pages (`commit`, `completion`, `compose`, `container-*`, `inspect` placeholders).
  - For future passes, prioritize high-impact operational/safety strings first (network/security/runtime flags, cgroup/rootless limitations, migration/checkpoint warnings).
  - Validate translators preserve CLI literals, option names, and structured tokens exactly (`--flag`, `ENV`, `io.containers.*`, Go-template placeholders like `.ContainerID`).

### Chunk 2: `chunk-6f13d3845b47-00002-of-00005`

## `sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po` (chunk `00002/00005`)

- **Purpose**: This chunk is part of a gettext PO catalog for Japanese localization of Podman markdown manpages. It maps English source strings (`msgid`) to Japanese translations (`msgstr`), and in this slice most `msgstr` are still empty.
- **Important symbols/configuration**:  
  - `#:` source references point to exact markdown manpage files and lines (for traceability).  
  - `msgid`/`msgstr` pairs are the core translation units.  
  - `#, python-format` marks format-sensitive strings that must preserve placeholders.  
  - Many strings include CLI flags, Go-template fields (`.State`, `.HealthStatus`, etc.), Markdown links, and escaped sequences (`\\-`, line breaks), all of which are structurally significant.
- **Dependencies**: Upstream Podman markdown docs under `docs/source/markdown/*.1.md`, gettext/PO tooling, and docs/manpage build pipeline. Content also references external manpages/projects (e.g., `crun`, `runc`, `containers.conf`, `systemd` docs).
- **Integration role**: Acts as the Japanese localization layer for a wide cross-section of Podman CLI docs in this chunk, including `container inspect/prune/restore/runlabel`, `cp`, `create/run` options, `events`, `generate systemd/spec`, `healthcheck`, `history`, and `image inspect/exists/diff`.
- **Risks**:  
  - High untranslated volume (`msgstr ""`) means JP docs may fall back to English.  
  - Translation errors could break semantics for flags/options, namespace/userns mappings, SELinux notes, and exit-code meanings.  
  - Placeholder/markup corruption risk in format strings, Go-template field names, and Markdown links.  
  - Repeated option text across `podman create`/`podman run` increases consistency drift risk if translations diverge.
- **Study notes**:  
  - This chunk is heavily option-dense, especially for `podman create/run` (networking, mounts/volumes, user namespaces, security, health checks, logging, restart/systemd behavior).  
  - It contains operationally sensitive guidance (rootless behavior, SELinux labeling, cgroup/userns constraints, remote-client limitations).  
  - Translation QA should prioritize command flags, default values, incompatibility notes, and examples that encode behavior.

### Chunk 3: `chunk-6f13d3845b47-00003-of-00005`

## `sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po` (chunk `6f13d3845b47-00003-of-00005`)

- **Purpose**: This chunk is a gettext PO segment for Japanese localization of Podman manpages, primarily covering `image`, `kube`, `machine`, `manifest`, `network`, and `pod` command docs plus shared template-field descriptions.
- **What’s in this partial view**:
  - Many `msgid` entries with empty `msgstr` (currently untranslated in this range).
  - Extracted source references (`#: ../../source/markdown/...`) tying each string back to specific manpage markdown files.
  - CLI syntax, option help, examples, return values, and “SEE ALSO” references.
  - Go-template/inspect field tokens (for example `.RepoTags`, `.CreatedAt`, `.NetworkInterface`, `.Rootful`) that must remain technically accurate.
- **Important symbols/configuration surfaced**:
  - Runtime/config paths: `/etc/containers/*`, `$HOME/.config/containers/*`, `${XDG_RUNTIME_DIR}/containers/auth.json`, `/var/lib/containers/*`.
  - Network backend concepts: **Netavark** vs **CNI**, DNS behavior, subnet defaults, `--ipam-driver`, `--route`, `--subnet`, `--gateway`.
  - Trust/signing policy controls: `policy.json`, `registries.d`, sigstore/simple-signing options.
  - Rootless/rootful constraints and remote-client limitations (Mac/Windows except WSL2 in multiple commands).
- **Dependencies**:
  - Upstream manpage markdown sources under `source/markdown/*.1.md`.
  - External linked docs from `containers/image`, `containers/storage`, `containers.conf`, and Linux manpages (`cgroups(7)`, `mount(8)` etc.).
  - Build-time localization pipeline (gettext/Sphinx/manpage generation) that consumes PO entries.
- **Integration role**:
  - This file is a localization layer, not executable logic. It controls user-facing Japanese text for Podman docs/manpages and must stay synchronized with upstream English `msgid` changes.
- **Risks**:
  - Large untranslated surface (`msgstr ""`) likely causes fallback to English and inconsistent Japanese UX.
  - High-impact semantic strings (security, trust policy, networking defaults, destructive flags like prune/rm/force) are easy to mistranslate and can lead to operator error.
  - Template field names and CLI literals must not be altered incorrectly; breaking exact tokens harms scriptability and user commands.
  - Chunk ends mid-entry (`podman-pod-kill` signal text), so context for that specific stanza is incomplete in this slice.
- **Study notes**:
  - Prioritize translation QA for safety-sensitive sections first: `image trust/sign`, `kube play/down`, `network create/rm/prune/update`, `machine init/set/rm`.
  - Keep a glossary for repeated terms (`rootless`, `infra container`, `manifest list`, `pod`, `namespace`, `label`, `dangling`) to avoid drift across hundreds of repeated entries.
  - Validate that command examples, option names, paths, and Go-template fields remain verbatim where required.

### Chunk 4: `chunk-6f13d3845b47-00004-of-00005`

## Chunk Notes: `sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po` (partial)

### Purpose
This is a gettext PO catalog for Japanese localization of Podman Markdown manpages.  
In this chunk, entries are largely `msgid` (English source) with mostly empty `msgstr`, indicating untranslated or pending Japanese strings.

### Important symbols / configuration in this chunk
- PO structure:
  - `#: ...` source references to upstream Markdown manpages and line numbers.
  - `msgid` source text.
  - `msgstr` translation target.
- Command/option-heavy docs represented here:
  - Pod lifecycle and observability: `podman-pod-*` (`kill`, `logs`, `pause`, `ps`, `restart`, `rm`, `start`, `stats`, `stop`, `top`, `unpause`)
  - Container lifecycle and listing: `podman-ps`, `podman-run`, `podman-start/stop/restart/rm`, `podman-top`
  - Image operations: `pull`, `push`, `save`, `tag`, `untag`, `rmi`
  - Remote/system management: `podman-remote`, `podman-system-*`, `podman-systemd.unit`
  - Secrets/volumes: `podman-secret-*`, `podman-volume-*`
- High-sensitivity literal tokens needing exact preservation in translation:
  - CLI flags (`--filter`, `--format`, `--all`, `--time`, etc.)
  - signal names (`SIGTERM`, `SIGKILL`)
  - env vars (`CONTAINER_HOST`, `CONTAINER_CONNECTION`, `CONTAINER_SSHKEY`, `CONTAINERS_CONF`)
  - file paths/config files (`containers.conf`, `registries.conf`, `storage.conf`, `/etc/subuid`, `/etc/subgid`)
  - template fields (`.ContainerIds`, `.MemUsage`, `.PIDs`, etc.)

### Dependencies
- Depends on upstream source manpages under `../../source/markdown/*.md` for msgid extraction.
- Depends on gettext/PO processing in docs build pipeline.
- Cross-doc dependency is explicit via SEE ALSO links (many `podman(1)` and related pages).
- Content references external container ecosystem docs (Buildah, CRI-O, containers/image, systemd, etc.).

### Integration role
This file is the localization bridge between canonical English Podman CLI docs and Japanese output in generated documentation/manpages.  
Because it includes dense operational and security guidance, translation quality directly affects correctness of user actions.

### Risks
- Empty `msgstr` means untranslated docs likely fall back to English, reducing locale coverage.
- Option syntax, placeholders, and format-template fields are easy to mistranslate or accidentally alter.
- Security-critical guidance (short-name pull risks, remote API exposure, reset/prune behavior) can become dangerous if wording drifts.
- Upstream docs evolve frequently; stale PO entries can misdocument flags/semantics.

### Study notes
- Treat this chunk as command-taxonomy reference for Podman operations plus system integration (systemd/Quadlet, remote API).
- Prioritize translation QA for:
  1. destructive commands (`rm`, `prune`, `reset`, `renumber`, `migrate`)
  2. security/network/identity options (`--identity`, API socket exposure, SELinux/security-opt)
  3. templating/filter grammar and exit-code semantics.

### Chunk 5: `chunk-6f13d3845b47-00005-of-00005`

### CHUNK: `sources/virtualization-containers/podman/docs/source/locale/ja/LC_MESSAGES/markdown.po` (chunk `6f13d3845b47-00005-of-00005`)

**Purpose**
- This chunk is part of a gettext PO catalog for Podman docs localization (`ja` locale).
- It maps English documentation strings (`msgid`) from multiple manpage markdown sources to Japanese translations (`msgstr`), which are currently mostly empty in this slice.

**Important symbols / configuration**
- `msgid` / `msgstr`: translation key-value pairs; empty `msgstr` indicates untranslated entries.
- `#:` source references (e.g., `podman-volume-rm.1.md:...`) tie each string to original markdown manpages.
- Coverage in this chunk includes:
  - `podman-volume-*` subcommands (`ls`, `mount`, `prune`, `reload`, `rm`, `unmount`, umbrella `podman-volume`)
  - `podman-wait`
  - core `podman.1` global options, env vars, config files, rootless notes, remote access, exit codes
  - `podmansh.1`

**Dependencies**
- Gettext/Sphinx i18n pipeline consuming `.po` files.
- Upstream markdown manpages under `../../source/markdown/*.md`.
- External docs/manpages referenced in strings (e.g., `containers.conf(5)`, `runc(8)`, `slirp4netns(1)`), indicating cross-project documentation coupling.

**Integration role**
- Serves as localization data, not runtime logic.
- Acts as the Japanese documentation layer for Podman CLI behavior, flags, defaults, and operational caveats.
- This final chunk appears to carry substantial CLI reference content, especially global Podman configuration semantics.

**Risks**
- High untranslated surface (`msgstr ""`) means Japanese docs may fall back to English or ship incomplete localization.
- Localization drift risk: options marked deprecated (e.g., slirp4netns path flag, CNI deprecation) can become stale quickly.
- Operationally sensitive text (rootless constraints, storage paths, remote behavior, hook warnings) requires precise translation to avoid user misconfiguration.

**Study notes**
- Treat this file as an index of doc surface area: source refs reveal which command families are documented and where.
- Prioritize translation/verification of:
  - destructive commands (`volume prune/rm`)
  - rootless limitations and filesystem/network caveats
  - global flags affecting storage, runtime, and remote connection behavior
  - exit-code semantics in `podman` and `podman wait`.
- For research continuity, cross-check these `msgid`s against current upstream manpages to detect changed wording before translation work.
