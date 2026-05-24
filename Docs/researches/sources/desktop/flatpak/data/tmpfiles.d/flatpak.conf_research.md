# Research: sources/desktop/flatpak/data/tmpfiles.d/flatpak.conf

Source group: `group-009667-f580ca1bfca2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/flatpak/data/tmpfiles.d/flatpak.conf`

**Purpose**
- Defines a `systemd-tmpfiles` rule to clean Flatpak-related temporary cache directories under `/var/tmp`.

**Important symbols / configuration**
- `R! /var/tmp/flatpak-cache-*`
- `R`: remove matching paths recursively.
- `!`: marks it as an aggressive/privileged cleanup rule (intended to run in system context).

**Dependencies**
- Requires `systemd-tmpfiles` processing (typically via `systemd-tmpfiles-clean.service`/timer or equivalent invocation).
- Assumes Flatpak creates temp cache paths matching `flatpak-cache-*` under `/var/tmp`.

**Integration role**
- Part of Flatpak desktop packaging/runtime hygiene.
- Prevents stale temporary cache buildup and reduces disk usage over time.

**Risks**
- Broad glob could remove paths that match naming pattern even if unexpectedly reused by something else.
- If cleanup runs while relevant processes still rely on those temp dirs, it could cause transient failures.
- Behavior depends on tmpfiles execution schedule; may differ across distros/service setups.

**Study notes**
- Verify exact tmpfiles semantics of `R`/`!` against systemd docs used by this repo’s target distro.
- Check where `flatpak-cache-*` is created in Flatpak source to confirm lifecycle assumptions.
- If troubleshooting cache-loss bugs, correlate with tmpfiles clean timer runs and `/var/tmp` contents.

