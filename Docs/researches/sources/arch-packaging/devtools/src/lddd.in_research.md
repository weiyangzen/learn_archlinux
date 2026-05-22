# Research: sources/arch-packaging/devtools/src/lddd.in

## Purpose
Legacy host audit script to find ELF binaries with unresolved dynamic library links and suggest packages to rebuild.

## Important Symbols / Config
- Scans trees from `$PATH`, common library dirs, and `/etc/ld.so.conf.d/*` content.
- Heavy `find` exclusion list filters many non-ELF/non-relevant extensions.
- For each ELF file (`file` check), runs `ldd` and captures `not found` entries.
- Produces temp artifacts:
  - `raw.txt`
  - `affected-files.txt`
  - `pacman.txt`
  - `possible-rebuilds.txt` (unique package list)

## Dependencies
`lib/common.sh`, `find`, `file`, `ldd`, `grep`, `sed`, `pacman -Qo`, `awk`, `sort`.

## Integration Role
System-level troubleshooting helper outside strict package build pipeline.

## Risks
- Expensive full-filesystem scans.
- `ldd` on untrusted binaries is generally risky.
- Reads all `/etc/ld.so.conf.d/*` paths without extra validation.

## Study Notes
Useful as a quick rebuild candidate generator after soname bumps or partial upgrade breakage.
