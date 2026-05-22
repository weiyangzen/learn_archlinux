# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source/git.sh.in

## Purpose
Primary Git source backend for makepkg: mirror clone/fetch into cache, working-copy checkout in `$srcdir`, and checksum generation for pinned refs.

## Important symbols and config
- Guard: `LIBMAKEPKG_SOURCE_GIT_SH`.
- Imports: `util/error.sh`, `util/message.sh`, `util/pkgbuild.sh`.
- Environment hardening:
  - `GIT_CONFIG_GLOBAL=/dev/null` ignores user-global git config.
  - `GIT_CONFIG_SYSTEM=${MAKEPKG_GIT_CONFIG:-@sysconfdir@/makepkg.d/gitconfig}` pins system config source.
- `download_git(netfile)`:
  - Honors optional `get_vcs` flag.
  - URL normalization removes `git+`, URI fragment, query.
  - Initial clone uses `git clone --mirror` into `$SRCDEST` cache path.
  - Update path validates `remote.origin.url` (ignoring `.git` suffix) before `git fetch --all -p`; mismatch exits `E_NOT_A_CLONE_OF`.
  - Uses `-c safe.bareRepository=all` when addressing bare/mirror repository.
  - Sanitizes archive behavior by writing `$GIT_DIR/info/attributes` with `* -export-subst -export-ignore`.
- `extract_git(netfile)`:
  - Creates local working copy with `git clone -s` from mirror or updates existing copy with `git fetch`.
  - Supports fragment refs:
    - `commit=<sha>` or `tag=<name>` => direct ref.
    - `branch=<name>` => `origin/<name>`.
    - default ref: `origin/HEAD`.
  - Tag anti-forgery check: ensures ref resolves to an actual tag name match.
  - Checkout is forced into local branch `makepkg` via `git checkout --force --no-track -B makepkg`.
- `calc_checksum_git(netfile, integ)`:
  - For `tag`/`commit`, streams `git archive --format tar <ref>` into `${integ}sum`.
  - Otherwise returns `SKIP`.

## Dependencies
- External tools: `git`, `${integ}sum`.
- Runtime globals/helpers: `SRCDEST`, `srcdir`, `HOLDVER`, `MAKEPKG_GIT_CONFIG`, `E_NOT_A_CLONE_OF`, `get_url`, `get_filename`, `get_filepath`, `get_uri_fragment`, `dir_is_empty`, `cd_safe`.

## Integration role
Most security-sensitive VCS backend in this module set; provides deterministic source materialization and checksum support for pinned Git refs used widely by PKGBUILDs.

## Risks and edge cases
- URL equality check is string-based (minus `.git`), so alternate equivalent URL forms may fail identity check.
- `extract_git` updates existing working copy with `git fetch` only; local corruption or manual edits could still interfere until force-checkout.
- Unpinned refs (`branch`/default HEAD) get checksum `SKIP`, reducing content pinning guarantees.

## Study notes
- Config isolation and attribute sanitization are explicit supply-chain protections.
- Shared clone (`-s`) plus dedicated `makepkg` branch keeps extraction repeatable while minimizing network use.
