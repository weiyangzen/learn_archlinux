## CHUNK Notes — `sources/base-system/util-linux/po-man/ar.po` (bytes 1048576–1310720)

### Purpose
This chunk is an Arabic gettext catalog segment for util-linux manpages. It maps English `msgid` strings from AsciiDoc man sources to Arabic `msgstr` translations for command documentation.

### Important symbols / configuration
- Core PO structure: translator comments, source refs (`#:`), flags (`#, no-wrap`), `msgid`/`msgstr`.
- Source linkage points to many manpages, mainly:
  - `schedutils`: `ionice`, `taskset`, `uclampset`
  - `sys-utils`: `adjtime_config`, `blkdiscard`, `blkzone`, `blkpr`, `chcpu`, `chmem`, `choom`, `ctrlaltdel`, `dmesg`, `eject`, `fallocate`, `flock`, `fsfreeze`, `fstab`, `fstrim`, `hwclock`
- Formatting-sensitive tokens appear throughout and must be preserved:
  - AsciiDoc markup (`*opt*`, `_arg_`)
  - placeholders (`{colon}`, `{copyright}`)
  - escapes (`\040`, `\011`)
  - code/output blocks and literal command examples
- Semantics-heavy content includes kernel/syscall references, option behavior, exit codes, privilege requirements, and version-qualified behavior.

### Dependencies
- Depends on stable `msgid` text from `../*/**.adoc` man sources.
- Depends on PO/gettext localization workflow used by util-linux manpage build.
- Operational meaning depends on Linux kernel/userland concepts referenced in text (`sched_*`, `FITRIM`, RTC, OOM, etc.).

### Integration role
- Provides Arabic localized manpage content for a broad cross-section of util-linux tools.
- Acts as documentation-layer integration over kernel and userspace utilities without changing runtime binaries.

### Risks / quality concerns
- Placeholder/markup drift can break rendering or meaning (`{colon}`, option markers, `_arg_` shapes).
- Command/output examples translated too literally may diverge from real CLI output and confuse users.
- Some strings show potential formatting artifacts/typos (e.g., odd trailing `+`, bracket/argument-shape inconsistencies), worth targeted QA.
- This chunk is partial and ends mid-entry (`hwclock`), so completeness checks must be done against adjacent chunks.

### Study notes
- Best reviewed by topic clusters:
  1. Scheduling/affinity (`ionice`, `taskset`, `uclampset`)
  2. Block/storage ops (`blkdiscard`, `blkzone`, `blkpr`, `fstrim`, `fallocate`, `fsfreeze`)
  3. CPU/memory hotplug (`chcpu`, `chmem`)
  4. Logging/system control (`dmesg`, `ctrlaltdel`, `hwclock`)
  5. Mount/filesystem config (`fstab`, `adjtime_config`)
- Prioritize QA on strings with:
  - syscall names
  - numeric ranges/units
  - mutually-exclusive option rules
  - kernel version notes and exit status semantics.
