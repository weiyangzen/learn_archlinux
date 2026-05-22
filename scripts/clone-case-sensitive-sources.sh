#!/usr/bin/env bash
set -euo pipefail

target_root="${1:-$HOME/Code/linux-src}"

mkdir -p "$target_root"

if [ "$(stat -f %i "$target_root" 2>/dev/null || echo unknown)" = "unknown" ]; then
  echo "Cannot inspect target path: $target_root" >&2
  exit 1
fi

clone_or_update() {
  local name="$1"
  local url="$2"
  local path="$target_root/$name"

  if [ -d "$path/.git" ]; then
    echo "Updating $path"
    git -C "$path" fetch --depth 1 origin
    git -C "$path" reset --hard FETCH_HEAD
  else
    echo "Cloning $url -> $path"
    git clone --depth 1 "$url" "$path"
  fi
}

clone_or_update linux https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git
clone_or_update linux-firmware https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git
clone_or_update iptables https://git.netfilter.org/iptables
clone_or_update upower https://gitlab.freedesktop.org/upower/upower.git

cat <<EOF

Done.

If this is a normal case-insensitive macOS volume and the Linux checkout is
dirty immediately after clone, move $target_root to a case-sensitive APFS
sparsebundle or a Linux filesystem.
EOF
