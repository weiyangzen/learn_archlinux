# Group Research Trace: `group-000226-71d4eb1bda44`

## Scope summary
This group covers two devtools build-library shell scripts that implement local/offloaded package build orchestration for Arch Linux packaging workflows.

## Group findings
- `build.sh` is the primary coordinator for `pkgctl build` option parsing, repo/arch resolution, PKGBUILD mutation, build execution, release hooks, and optional host installation.
- `offload.sh` is the remote execution backend for `pkgctl build --offload`, including client transport logic and server subcommands for build directory lifecycle and artifact/log collection.
- Both scripts rely heavily on shared devtools library modules and makepkg environment/config conventions.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/devtools/src/lib/build/build.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/build/offload.sh_research.md`

## Manifest coverage
- `sources/arch-packaging/devtools/src/lib/build/build.sh`
- `sources/arch-packaging/devtools/src/lib/build/offload.sh`

All manifest files in this worker task were read and documented.
