# Research: sources/base-system/pciutils/maint/check-man-pages

Source group: `group-004319-9ffe93f6d5b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/pciutils/maint/README`
- **Purpose**: Human release checklist for pciutils maintainers.
- **Important symbols/config**: Release order is explicit: update `pci.ids`, verify versions in `Makefile` and `lib/pci.h`, load SSH key `~/.ssh/id_korg`, run `maint/tag-release`, `maint/push-to-public`, `maint/release`, then remote web publish via `ssh jw 'cd web && bin/release-prog pciutils X.Y.Z'`.
- **Dependencies**: Working git remotes/tags, SSH agent/key setup, maintainer access to host aliases (`jw`) and remote release tooling.
- **Integration role**: Orchestrates all other `maint/*` scripts as a manual runbook; final remote command suggests project website/publication is a separate step after artifact/tag prep.
- **Risks**: Highly manual and stateful; missing any step can desync tag/source/web release. Host aliases and key names are maintainer-specific.
- **Study notes**: Compare this checklist against automation in `maint/release` to identify what is still intentionally manual (tagging, public push, website publish).

### `sources/base-system/pciutils/maint/check-man-pages`
- **Purpose**: Lint generated man pages.
- **Important symbols/config**: `set -e`; `check()` runs `groff -mandoc -t -ww -b -z -K utf8` and `mandoc -T lint`; filters two known style warnings with `grep -v`.
- **Dependencies**: `bash`, `groff`, `mandoc`, `grep`; files matching `*.[1-9]` in cwd.
- **Integration role**: QA helper for documentation generation, likely used before release packaging.
- **Risks**: Script suppresses failure (`|| true`) around both lint pipelines, so CI use would not fail on many issues; warning filters may hide real regressions if message text overlaps.
- **Study notes**: Confirm whether non-zero exit is intentionally avoided for developer convenience; if used in CI, consider strict mode variant.

### `sources/base-system/pciutils/maint/gen-zone`
- **Purpose**: Convert PCI ID database-style input into DNS TXT zone records.
- **Important symbols/config**:  
  - Parses hierarchical tab-indented IDs into composite keys in `%ids`.  
  - Supports plain, `.gz`, `.bz2` inputs via `zcat`/`bzcat`.  
  - `esc()` trims leading spaces and escapes quotes for TXT payload.  
  - Output format: reversed ID components joined by `.`, suffix `.pci`, TXT `"i=<name>"`.
- **Dependencies**: Perl runtime, shell decompressors, expected pci.ids-like indentation/format.
- **Integration role**: Auxiliary data-export tool for publishing/querying PCI IDs through DNS.
- **Risks**: Uses two-arg `open` with piped strings (shell-invocation surface); strict indentation assumptions; exits on duplicate IDs or parse mismatch; comment export exists but disabled.
- **Study notes**: Verify accepted grammar against current `pci.ids` conventions (tabs/spaces), and decide whether disabled comment TXT records are intentionally omitted for size/privacy.

### `sources/base-system/pciutils/maint/push-to-public`
- **Purpose**: Push `master` and tags to public remotes.
- **Important symbols/config**: `set -e`; pushes to remotes named `public` and `github`.
- **Dependencies**: Git remotes with those exact names and push permission.
- **Integration role**: Post-tag release propagation step (referenced by README).
- **Risks**: Branch hardcoded to `master`; assumes both remotes exist and are in sync policy-wise.
- **Study notes**: Check whether repository default branch changed; if so, this script is a latent release blocker.

### `sources/base-system/pciutils/maint/release`
- **Purpose**: Project-specific release driver built on `UCW::Release`.
- **Important symbols/config**:  
  - Reads API version from `lib/pci.h` (`PCI_LIB_VERSION`) and pauses for manual confirmation.  
  - Detects version from `Makefile`, prior versions from `ChangeLog`.  
  - Adds rule for `win32/config.h` substitution mode.  
  - Alpha detection via `-` in version controls `ALPHADIR` and `ALPHA_VERSION` condition.  
  - Upload target configured as `scp://jabberwock.../pci/<alpha?>`.  
  - Generates package and files (`README`, `pciutils.lsm`), dispatches test/patch/upload.  
  - Extra flows: upload `pci.ids`, create uncompressed tar + detached sig for kernel.org tooling, create/upload GitHub release via `gh`.
- **Dependencies**: Perl, local `maint/release.pm`, `scp/ssh`, `gpg`, GitHub CLI `gh`, custom `/home/mj/tree/kup/kup`, access to remote hosts/accounts.
- **Integration role**: Central release automation script tying source packaging, signing, multi-channel publishing, and metadata artifacts together.
- **Risks**: Environment-specific paths/users/hosts; extensive shell backticks and implicit error handling; mixed artifact conventions (`.sign`, `.sig`, `.asc` rename); interactive confirmations reduce unattended reproducibility.
- **Study notes**: Map each upload/publish path to current infrastructure ownership; review whether kernel.org and GitHub steps are both authoritative or one is legacy.

### `sources/base-system/pciutils/maint/release.pm`
- **Purpose**: Generic Perl release framework (`UCW::Release`) used by `maint/release`.
- **Important symbols/config**:  
  - Core state keys: `rules`, `conditions`, `distfiles`, `uploads`, `do_test`, `do_patch`, `do_upload`, `do_sign`.  
  - Rule actions: `p` preprocess, `s` variable substitution, `-` discard.  
  - `CopyFile()` implements `@VAR@` substitution and lightweight conditional preprocessing (`ifdef/ifndef/else/endif`, plus Makefile compatibility).  
  - `GenPackage()` copies filtered files, optional `make distclean`, builds tar.gz, signs with GPG, archives to `$HOME/archives/sw/<pkg>`.  
  - `Dispatch()` runs `Test`, `MakePatch`, `Upload` based on flags.  
  - CLI options via `Getopt::Long` (`--no*` forms supported).
- **Dependencies**: Perl + `Getopt::Long`, shell tools (`find`, `cp`, `tar`, `diff`, `gzip`, `make`, `gpg`, `scp`, `ftp`), project build system.
- **Integration role**: Reusable engine under project-specific release wrappers; captures packaging policy and transport mechanisms.
- **Risks**: Heavy shell command interpolation/backticks; potential command-injection/path fragility if inputs become untrusted; preprocessing is simplistic (not full C preprocessor semantics); FTP path still supported (legacy security concern).
- **Study notes**: High-value modernization target if reproducible and non-interactive releases are desired; especially command execution model and secure transfer defaults.

### `sources/base-system/pciutils/maint/tag-release`
- **Purpose**: Create a signed git tag for a release version.
- **Important symbols/config**: Expects exactly one arg (`vX.Y.Z`), uses fixed GPG key ID `1F3D0761D9B65F0B` with `git tag -u`.
- **Dependencies**: Git, local secret key availability/trust.
- **Integration role**: First formal release artifact in README flow; ensures tags are cryptographically signed before pushing.
- **Risks**: Hardcoded key ID tied to specific maintainer; fails for contributors without that key.
- **Study notes**: If maintainership rotates, this script must be updated or generalized (config/env-driven key selection).

