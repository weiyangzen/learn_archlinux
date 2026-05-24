# Research: sources/base-system/networkmanager/contrib/fedora/utils/makerepo.sh

Source group: `group-003894-c7150474992a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/contrib/fedora/utils/makerepo.sh`

**Purpose**
- Bash utility to reconstruct a usable upstream-style git history from a Fedora/RHEL/CentOS dist-git package checkout.
- Workflow: run `${FEDPKG} prep` -> initialize git in unpacked source dir -> commit full tarball state -> derive clean state via `.gitignore` -> revert spec patches in reverse -> reapply patches forward -> optionally align history onto detected upstream base commit -> optionally run `${FEDPKG} local`.

**Important symbols / configuration**
- Core env/config knobs:
- `FEDPKG` (`fedpkg`/`rhpkg`/`centpkg`) auto-detected from dist-git remote URL.
- `RELEASE_BASE_COMMIT` optional override for upstream base; `-` disables detection.
- `NO_REMOTE` skips remote fetch/mirror logic.
- `LOCAL`/`--local`, `--dist`, optional numeric `REVERT_COUNT`.
- Key functions:
- `detect_build_type`, `detect_dirname`: identify spec/build layout and unpacked source directory.
- `split_patch`: splits multi-commit mbox patches for reverse apply reliability.
- `spec_parse_patch_p`: reads `%patchN ... -pX` level from spec.
- `get_local_mirror`: maintains a local bare mirror cache under `.git/.makerepo-*.git`.
- Git tags used as milestones: `ALL`, `BASE`, `CLEAN`, `REVERT*`, `BEFORE_PATCH*`, `PATCH*`, `LAST`.

**Dependencies**
- External commands: `git`, `sed`, `awk`, `sort`, `uniq`, `tar`, `patch`, `perl`, `readlink`, and `${FEDPKG}` toolchain.
- Expects dist-git structure (`*.spec`, `sources`) and unpacked source after `prep`.
- Relies on patch metadata conventions in RPM spec (`PatchN:`, `%patchN`).

**Integration role**
- Bridge between RPM packaging history and upstream development history for debugging/backporting/audit.
- Encodes package-specific upstream remote mapping (NetworkManager family, ModemManager, glib2, iproute, etc.).
- Supports local upstream clone integration via `../.git/local` and mirror caching for faster repeated runs.

**Risks / fragile areas**
- Uses destructive working-tree operations inside generated repo (`git reset --hard`, `git clean -fdx`), so assumptions about scope must hold.
- Heuristic-heavy detection (source dir, base commit inference, known commit table) can fail or choose wrong ancestry.
- Patch parsing is regex-based and may break on atypical spec syntax/macros.
- Remote URLs include legacy endpoints (`git://`, old hostnames), potentially stale.
- `eval` in `containsElement` is shell-fragile if misused (currently controlled inputs).

**Study notes**
- Script is stateful and milestone-tag driven; understanding tag progression explains recovery/debug paths.
- Two correctness checks are central: tree equality after base re-rooting and after each patch reapply.
- `.git/makerepo.gitignore` + `.git/makerepo.gitignore.last-*` are key for preserving local noise exclusions across runs.

