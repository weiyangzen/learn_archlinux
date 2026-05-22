# Research: scripts/clone-case-sensitive-sources.sh

## Purpose
Shell helper to clone or fast-refresh a small set of upstream repositories that are known to have case-sensitivity friction on default macOS volumes. It supports a caller-provided destination root and falls back to `$HOME/Code/linux-src`.

## Important Symbols / Config
- `set -euo pipefail`: hard-fail mode for unset vars and command errors.
- `target_root="${1:-$HOME/Code/linux-src}"`: optional first argument chooses target checkout root.
- `clone_or_update(name, url)`: idempotent helper.
  - If `<target>/<name>/.git` exists: `git fetch --depth 1 origin` then `git reset --hard FETCH_HEAD`.
  - Else: `git clone --depth 1`.
- `stat -f %i "$target_root"`: guard to ensure the path can be inspected before work begins.
- Managed repos:
  - `linux` from kernel.org torvalds tree
  - `linux-firmware` from kernel.org firmware tree
  - `iptables` from netfilter
  - `upower` from freedesktop GitLab

## Dependencies
- Runtime tools: `bash`, `git`, `stat`, `mkdir`, POSIX coreutils.
- Network access to listed git remotes.
- Assumes BSD `stat` flags (`-f %i`), so behavior is macOS/BSD-oriented.

## Integration Role
- Operates as a preparatory workspace utility for local source acquisition outside submodule-based flows.
- Complements repository research tooling by making external source trees available in a predictable local root.

## Risks / Edge Cases
- Destructive update path: `git reset --hard FETCH_HEAD` removes local modifications in managed checkouts.
- Platform portability: `stat -f %i` is not GNU `stat` syntax; Linux hosts may fail this check.
- Shallow clone/fetch (`--depth 1`) omits history and tags needed for archaeology/bisect.
- Availability/reliability depends on external remote endpoints.

## Study Notes
- Script intentionally optimizes for fast, reproducible snapshots over preserving local branch state.
- Final heredoc message explicitly documents case-sensitive filesystem mitigation (APFS sparsebundle or Linux filesystem).
