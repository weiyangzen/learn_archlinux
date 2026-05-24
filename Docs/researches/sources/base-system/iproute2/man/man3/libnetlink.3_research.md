# Research: sources/base-system/iproute2/man/man3/libnetlink.3

Source group: `group-003344-eb26c4a83e6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/man/man3/Makefile`

- **Purpose**
  - Minimal build/install/check rules for section-3 manpages in this directory (`*.3`), mainly `libnetlink.3`.

- **Important symbols / configuration**
  - `MAN3PAGES = $(wildcard *.3)`: auto-discovers all man3 files in this folder.
  - `install` target:
    - `$(INSTALLDIR) $(DESTDIR)$(MANDIR)/man3`
    - `$(INSTALLMAN) $(MAN3PAGES) $(DESTDIR)$(MANDIR)/man3`
  - `check` target loops all pages through `$(MAN_CHECK)` with `$(MAN_REDIRECT)`, fails fast on first page error.
  - `all`, `clean`, `distclean` are intentionally no-op/minimal; `distclean: clean`.
  - `.PHONY` declared for `install clean distclean check`.

- **Dependencies**
  - Relies on parent build system/toolchain to define `INSTALLDIR`, `INSTALLMAN`, `DESTDIR`, `MANDIR`, `MAN_CHECK`, `MAN_REDIRECT`.
  - Shell loop semantics in `check` assume POSIX shell behavior.

- **Integration role**
  - Hooks into repository-wide install/check flow for documentation packaging quality.
  - No compilation logic; only lifecycle management for manpage artifacts.

- **Risks / quirks**
  - If required vars are unset/mis-set in higher-level make config, install/check silently misbehave or fail.
  - `all` does nothing, so any generated-manpage expectation must be handled elsewhere.

- **Study notes**
  - Treat this as an adapter target: behavior is mostly controlled by top-level make includes and env variables, not local logic.
  - For failures, inspect expanded values of `MAN_CHECK` and `MAN_REDIRECT` first.

---

## `sources/base-system/iproute2/man/man3/libnetlink.3`

- **Purpose**
  - Man page documenting `libnetlink` helper API used by iproute2 for rtnetlink/netlink socket operations, dumping, listening, and attribute construction.

- **Important symbols / API surface**
  - Session/socket lifecycle: `rtnl_open`.
  - Request/IO path: `rtnl_wilddump_request`, `rtnl_dump_request`, `rtnl_send`, `rtnl_talk`.
  - Receive/dispatch path: `rtnl_dump_filter`, `rtnl_listen`, `rtnl_from_file`.
  - Message attribute builders: `addattr32`, `addattr_l`, `rta_addattr32`, `rta_addattr_l` (intended).
  - Callback-heavy interfaces pass `sockaddr_nl*`, `nlmsghdr*`, optional control data/cookies.
  - Return-value contract called out: read funcs return `0` or negative errno; send funcs return bytes sent or `-1`.

- **Dependencies**
  - Headers: `<asm/types.h>`, `<libnetlink.h>`, `<linux/netlink.h>`, `<linux/rtnetlink.h>`.
  - Linux kernel netlink/rtnetlink ABI types (`nlmsghdr`, `rtattr`, multicast groups, message types).
  - FILE-based replay path depends on raw socket-captured message bundles.

- **Integration role**
  - Documents internal library used by iproute2 tools to talk to kernel networking subsystems.
  - Bridges low-level netlink message encoding/decoding with higher-level dump/listen helpers.
  - Supports both live socket processing and offline parsing (`rtnl_from_file`), useful for debugging/replay tooling.

- **Risks / quirks**
  - Explicitly marked internal/legacy: recommends `libmnl` for new programs.
  - BUGS section notes some functions may `fprintf`/`exit` on fatal errors, reducing library composability.
  - Manpage inconsistency/typo: final constructor entry repeats `rta_addattr32`; second one should correspond to variable-length variant (`rta_addattr_l`), so docs may mislead.
  - Mentions `rtnetlink (3)` / `netlink (3)` in text, while SEE ALSO references section 7 pages; possible doc drift.

- **Study notes**
  - Focus on callback contracts and non-blocking “one message bundle” behavior in `rtnl_dump_filter`/`rtnl_listen`.
  - Verify actual function prototypes/behavior in `libnetlink.h` and implementation before relying on man text, due to noted documentation inconsistencies.
  - Pay attention to buffer sizing (`maxlen`, attribute append helpers) since this is a common netlink message-corruption boundary.

