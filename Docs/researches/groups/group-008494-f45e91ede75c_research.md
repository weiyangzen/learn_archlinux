## FILE: `sources/base-system/systemd/mkosi/mkosi.extra/root/.gdbinit`

**Purpose**
- Provides default GDB behavior for the `root` user inside this `mkosi` extra root filesystem.
- Ensures deterministic, non-interactive debugging behavior in build/test environments.

**Important symbols/configuration**
- `set debuginfod enabled off`
  - Disables automatic debuginfo fetching from `debuginfod` servers.
- `set pagination off`
  - Disables paged output so commands print continuously (better for logs/automation).

**Dependencies**
- Requires GDB to read and honor `~/.gdbinit`.
- No direct code/module dependency; this is runtime debugger configuration.

**Integration role**
- Lives under `mkosi.extra/root/`, so it is likely injected into mkosi-built images as root’s home config.
- Supports systemd/mkosi workflows where debugging may happen in CI/chroots/VM images without network assumptions or interactive terminal paging.

**Risks / tradeoffs**
- With `debuginfod` disabled, missing local debuginfo will not be auto-resolved.
- Turning pagination off can reduce readability in long interactive sessions, though it improves scriptability.

**Study notes**
- Small but intentional reproducibility tweak: avoids network-dependent symbol lookup.
- Good indicator that this image setup prioritizes automation-friendly debugging output.
