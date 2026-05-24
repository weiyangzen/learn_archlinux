# Research: sources/multimedia/pipewire/src/modules/module-jack-tunnel/weakjack.h

Source group: `group-025633-30b541f774dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/src/modules/module-jack-tunnel/weakjack.h`

**Purpose**
- Defines a `struct weakjack` function-pointer table for JACK APIs and two inline loaders (`weakjack_load_by_path`, `weakjack_load`) to resolve JACK symbols at runtime via `dlopen`/`dlsym`.
- Enables optional JACK integration without hard link-time dependency on `libjack` (a classic “weak runtime binding” pattern).

**Important symbols / configuration**
- `struct weakjack`: grouped pointers for JACK client lifecycle, transport timing, port management, callbacks, and MIDI buffer/event APIs.
- `weakjack_load_by_path(...)`:
  - Opens a specific library path with `RTLD_NOW`.
  - Zeroes struct via `spa_zero(*jack)`.
  - Resolves required `jack_*` symbols using `LOAD_SYM(...)`; any missing symbol fails load.
  - Returns `0` on success, `-ENOENT` if open fails, `-ENOSYS` if symbol resolution fails.
- `weakjack_load(...)`:
  - Sanitizes `lib` by stripping `../` segments.
  - Searches `LIBJACK_PATH` first, else defaults to `PREFIX/lib64`, `PREFIX/lib`, `/usr/lib64`, `/usr/lib`, `LIBDIR`.
  - Uses `pw_split_walk` for `:`-separated search list and `snprintf` into `PATH_MAX` buffer.
  - Returns first successful load result or last error (`-ENOENT` / `-ENAMETOOLONG` / loader errors).

**Dependencies**
- System: `<dlfcn.h>`, JACK headers (`jack.h`, `transport.h`, `midiport.h`).
- PipeWire internals referenced: `pw_log_info`, `spa_zero`, `pw_split_walk`, build macros (`PREFIX`, `LIBDIR`), and errno-style codes.

**Integration role**
- Utility layer for `module-jack-tunnel` to call JACK through indirection, isolating the rest of module code from direct `libjack` linkage and allowing deployment where JACK may be absent.

**Risks / edge cases**
- Strict all-symbol requirement: any JACK ABI/version mismatch causes total failure.
- Handle lifetime: `dlopen` handle is not stored in `struct weakjack`; this header alone does not expose explicit unload/ownership tracking on success.
- Search-path behavior depends on environment and compile-time paths; misconfiguration can silently prevent JACK support.
- `../` stripping is minimal sanitization; still relies on caller-provided `lib` semantics.

**Study notes**
- Compare call sites to confirm where the `dlopen` handle is retained/unloaded (or intentionally leaked for process lifetime).
- Verify expected JACK minimum version by matching all required symbols.
- Review how `LIBJACK_PATH` is documented for users of `module-jack-tunnel`.

