# Research: `sources/arch-packaging/pacman/doc/pacman.conf.5.asciidoc`

## Purpose
Configuration-file reference for pacman/libalpm covering global options, repository definitions, download/security behavior, and signature policy.

## Important Symbols / Config
- Section model: `[options]` + repository stanzas
- Strict directive casing requirement (CamelCase)
- Key globals: `RootDir`, `DBPath`, `CacheDir`, `HookDir`, `GPGDir`, `LogFile`, `Architecture`, `ParallelDownloads`, `DownloadUser`, sandbox toggles
- Package behavior controls: `HoldPkg`, `IgnorePkg`, `IgnoreGroup`, `NoUpgrade`, `NoExtract`, `CleanMethod`
- Signature policy layers: `SigLevel`, `LocalFileSigLevel`, `RemoteFileSigLevel` and `Package*/Database*` prefixes
- Repo directives: `Include`, `CacheServer`, `Server`, `Usage`, per-repo `SigLevel`

## Dependencies
- Consumed by `pacman`, `pacman-conf`, and hook/keyring tooling.
- Connects to `alpm-hooks(5)` and `repo-add(8)` usage.

## Integration Role
Central runtime policy source determining where packages come from and how strictly they are validated.

## Risks
- Repository order controls precedence regardless of version; misordering can select unintended sources.
- Weak `SigLevel` or broad ignore directives can materially reduce security/update correctness.

## Study Notes
- Supports composable include files and mirrorlists; configuration layering is a major operational pattern.
