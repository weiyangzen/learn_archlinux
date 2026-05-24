# Research: sources/base-system/systemd/src/random-seed/random-seed-tool.c

Source group: `group-008780-c33e1dd55fdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/random-seed/meson.build`

- **Purpose:** Registers the `systemd-random-seed` executable in systemd’s build graph.
- **Important symbols/configuration:** Uses `libexec_template` with:
  - `name: systemd-random-seed`
  - `conditions: ['ENABLE_RANDOMSEED']` (feature-gated build)
  - `sources: random-seed-tool.c`
- **Dependencies:** Relies on Meson-side variables/macros defined elsewhere (`executables`, `libexec_template`, `ENABLE_RANDOMSEED`).
- **Integration role:** This is the build-time hook connecting the random seed tool implementation to produced binaries when random-seed support is enabled.
- **Risks:** If `ENABLE_RANDOMSEED` is off or misconfigured, runtime random-seed load/save behavior will be absent.
- **Study notes:** Minimal file; most behavior is controlled by the C source and global Meson feature toggles.

## `sources/base-system/systemd/src/random-seed/random-seed-tool.c`

- **Purpose:** Implements `systemd-random-seed load|save` to move entropy between `/var/lib/systemd/random-seed` and kernel RNG (`/dev/urandom`) during boot/shutdown.
- **Important symbols/configuration:**
  - `SeedAction` (`ACTION_LOAD`, `ACTION_SAVE`) selected via verb dispatch (`VERB_FULL` + `dispatch_verb`).
  - `CreditEntropy` state machine controls whether entropy crediting is allowed.
  - `SYSTEMD_RANDOM_SEED_CREDIT` env var:
    - unset/false/invalid => no credit
    - `force` => forced credit
    - true => conditional credit via xattr + first-boot checks
  - Xattr key: `user.random-seed-creditable` marks whether saved seed may later be credited.
  - Seed size logic: `CLAMP(st_size, random_pool_size(), RANDOM_POOL_SIZE_MAX)`.
- **Dependencies:**
  - Kernel/syscalls: `getrandom`, `fstat`, `ftruncate`, `fsetxattr/fremovexattr`, `fsync`, `open`, `access`.
  - systemd internals: logging, option/verb framework, fs/io helpers, SHA-256 helpers, random helpers, machine-id API (`sd_id128_get_machine`).
  - Runtime paths/macros from systemd headers, notably `RANDOM_SEED` and `/run/systemd/first-boot`.
- **Integration role:**
  - `load` path: mixes machine-id into RNG (non-credited), reads seed file, optionally credits entropy, removes creditable xattr, then writes back a fresh seed synchronously.
  - `save` path: writes a new seed (prefer `getrandom`, fallback `/dev/urandom`) and sets creditable xattr only when seed came from `getrandom`.
  - Hash chaining (`sha256_ctx`) ensures new seed incorporates old seed material to avoid entropy regression across rotations.
- **Risks and edge cases:**
  - Crediting depends on xattr support and correct fsync sequencing; unsupported xattrs downgrade behavior.
  - First-boot marker suppresses crediting by design (golden-image safety); operationally important for image pipelines.
  - If `getrandom(GRND_NONBLOCK)` returns `EAGAIN`, `load` can block (synchronous barrier), while `save` does not block unless configured by code path.
  - Potentially subtle logging/error path: `ftruncate` error reports `r` though `r` may not reflect `errno` from `ftruncate`.
- **Study notes:**
  - The security model is “credit once”: remove creditable flag before crediting, then only re-mark after successfully generating a fresh high-quality seed.
  - The code is defensive against cloned images by mixing machine-id and avoiding crediting on first boot.
  - CLI surface is intentionally tiny (`load`, `save`, common help/version), suggesting service/unit-level orchestration elsewhere.

