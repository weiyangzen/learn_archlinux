# Research: sources/base-system/cryptsetup/tokens/libcryptsetup-token.sym

Source group: `group-001302-9eea9af1d509`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/tokens/Makemodule.am`

- **Purpose**: Automake fragment that builds/distributes LUKS2 token plugin artifacts, specifically an SSH token plugin and a companion `cryptsetup-ssh` utility when `SSHPLUGIN_TOKEN` is enabled.
- **Important symbols/config**:
  - `EXTRA_DIST += tokens/libcryptsetup-token.sym`: ships the linker version-script file.
  - `TOKENS_LDFLAGS`: enforces plugin linker policy (`-no-undefined`, `-avoid-version`) and applies symbol export filtering via `--version-script`.
  - `tokendir = ${EXTERNAL_LUKS2_TOKENS_PATH}`: install path for external token modules.
  - `if SSHPLUGIN_TOKEN ... endif`: feature gate for all SSH token targets.
  - `token_LTLIBRARIES = libcryptsetup-token-ssh.la`: plugin library target.
  - `sbin_PROGRAMS += cryptsetup-ssh`: installs helper CLI.
- **Dependencies**:
  - Core: `libcryptsetup.la`.
  - SSH token: `@LIBSSH_LIBS@`, `@JSON_C_LIBS@`.
  - CLI extras: `@POPT_LIBS@`, `@PWQUALITY_LIBS@`, `@PASSWDQC_LIBS@`, `@ARGP_LIBS@`, `-lm`.
  - Shared utility sources from `src/` and `lib/`.
- **Integration role**:
  - Connects token plugin implementation (`tokens/ssh/*.c`) to cryptsetup’s plugin ABI and install layout.
  - Ensures the helper binary reuses internal utility code paths consistent with main tooling.
- **Risks / caveats**:
  - Build-system divergence risk vs Meson if target flags/deps drift.
  - `--version-script` and libtool flags can be toolchain/platform sensitive.
  - `tokendir` correctness is critical for runtime plugin discovery.
- **Study notes**:
  - Verify how `SSHPLUGIN_TOKEN` is configured (autoconf option path).
  - Trace runtime loading from `EXTERNAL_LUKS2_TOKENS_PATH` in core cryptsetup code.
  - Check whether shared sources between main binary and `cryptsetup-ssh` can cause behavior skew if compiled with different flags.

---

### `sources/base-system/cryptsetup/tokens/libcryptsetup-token.sym`

- **Purpose**: GNU ld version script defining the exported ABI surface for token plugins (`CRYPTSETUP_TOKEN_1.0`).
- **Important symbols/config**:
  - Mandatory exports: `cryptsetup_token_open`, `cryptsetup_token_version`.
  - Optional exports: `cryptsetup_token_open_pin`, `cryptsetup_token_buffer_free`, `cryptsetup_token_validate`, `cryptsetup_token_dump`.
  - `local: *;` hides all other symbols.
- **Dependencies**:
  - Consumed by linker via `-Wl,--version-script=...` from build files.
- **Integration role**:
  - Acts as ABI contract between plugin modules and cryptsetup token loader.
  - Prevents accidental symbol leakage from plugin shared objects.
- **Risks / caveats**:
  - Any mismatch between implemented function names and this script can cause load/runtime failures.
  - ABI version block (`CRYPTSETUP_TOKEN_1.0`) implies compatibility expectations; changes require careful versioning.
- **Study notes**:
  - Confirm loader behavior when optional callbacks are absent.
  - Review plugin interface headers to map exact prototypes and lifecycle expectations.

---

### `sources/base-system/cryptsetup/tokens/meson.build`

- **Purpose**: Meson-side setup for token plugin symbol export policy and SSH token subdirectory inclusion.
- **Important symbols/config**:
  - `libcryptsetup_token_sym_path`: absolute path to `libcryptsetup-token.sym`.
  - `token_link_args`: includes `-Wl,--version-script=...`.
  - `subdir('ssh')`: delegates actual SSH token target definitions to `tokens/ssh/meson.build`.
- **Dependencies**:
  - Meson + linker support for `--version-script`.
  - Downstream dependency resolution occurs in `subdir('ssh')`.
- **Integration role**:
  - Provides Meson parity for ABI symbol control equivalent to Automake’s `TOKENS_LDFLAGS`.
- **Risks / caveats**:
  - Potential parity gap if `ssh` subdir omits flags/deps matching Automake.
  - Non-GNU/compatible linkers may not honor this flag uniformly.
- **Study notes**:
  - Inspect `tokens/ssh/meson.build` for full target/dependency equivalence with `Makemodule.am`.
  - Validate whether Meson conditionally enables SSH token the same way as `SSHPLUGIN_TOKEN` in autotools.

