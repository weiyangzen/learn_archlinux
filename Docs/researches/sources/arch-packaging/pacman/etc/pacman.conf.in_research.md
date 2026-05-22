# Research: `sources/arch-packaging/pacman/etc/pacman.conf.in`

## Purpose
Template for system `pacman` configuration (`/etc/pacman.conf`) defining global package-manager options and repository declaration guidance.

## Important Symbols / Config
- Template placeholders in commented defaults:
- `@ROOTDIR@`, `@localstatedir@`, `@sysconfdir@` for `RootDir`, `DBPath`, `CacheDir`, `LogFile`, `GPGDir`, `HookDir`, mirrorlist include path.
- Active defaults in `[options]`:
- `HoldPkg = pacman glibc`
- `Architecture = auto`
- `CheckSpace`
- `ParallelDownloads = 5`
- Inactive optional toggles (commented):
- transfer commands (`XferCommand`), logging/UI (`UseSyslog`, `Color`, `NoProgressBar`, `VerbosePkgLists`), sandbox toggles (`DisableSandboxFilesystem`, `DisableSandboxSyscalls`), signature levels (`SigLevel`, `LocalFileSigLevel`, `RemoteFileSigLevel`), package ignore/include controls.
- Repository documentation block:
- precedence/order behavior, `$repo`/`$arch` substitution notes, sample `[core]` and `[custom]` stanzas.

## Dependencies
- Parsed by pacman/libalpm configuration loader.
- Optional runtime dependencies if enabled: `curl`/`wget` via `XferCommand`, mirrorlist files under `pacman.d`, GPG infrastructure for signature verification.

## Integration Role
Acts as the packaged baseline config template. Build/install substitution produces the concrete pacman config matching system prefix layout. It defines safe defaults and teaches repository stanza structure for downstream customization.

## Risks
- If signature-related options remain too permissive in derived configs, supply-chain risk increases.
- `ParallelDownloads` and transfer command choices can impact reliability on constrained networks.
- Accidentally enabling `DisableSandbox*` reduces security isolation.
- Repository order mistakes can cause unintended package source precedence.

## Study Notes
- This template intentionally keeps many options commented to favor discoverability and explicit local opt-in.
- Presence of sandbox disable switches shows security posture is configurable and should be audited in final deployed configs.
