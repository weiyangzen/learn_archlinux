# Research: sources/graphics/xserver/test/bigreq/request-length.c

Source group: `group-022522-0b5353e984b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/test/bigreq/meson.build`

**Purpose**
- Conditionally builds and registers a regression test binary (`request-length`) for BIG-REQUEST/XInput behavior.

**Important symbols / configuration**
- `dependency('xcb', required: false)`
- `dependency('xcb-xinput', required: false)`
- Gate on `get_option('xvfb')` plus both deps being found.
- `executable('request-length', 'request-length.c', dependencies: [...])`
- `test('request-length', simple_xinit, args: [requestlength, '--', xvfb_server])`

**Dependencies**
- Build-time/runtime linkage: `xcb`, `xcb-xinput`.
- Test harness integration: `simple_xinit`, `xvfb_server`, Meson `test()`.

**Integration role**
- Ensures this test only participates when virtual X server testing is enabled and required client-side XCB pieces are present.
- Hooks the binary into the broader X server test flow via `simple_xinit`.

**Risks**
- Silent coverage drop: missing deps or `xvfb` option off means test is skipped entirely.
- No explicit diagnostic here for skipped conditions; failures may look like “not run” rather than “pass/fail.”

**Study notes**
- This is a strict feature-gated regression test registration file, not test logic.
- To understand behavior, pair with `request-length.c` and surrounding Meson options/defaults.

---

## FILE: `sources/graphics/xserver/test/bigreq/request-length.c`

**Purpose**
- Crafts and sends a malformed XISelectEvents-style request (including BIG-REQUEST length field) directly on the X socket to verify server-side robustness.
- Detects whether server disconnects client (expected safe behavior) vs processes malformed request (buggy behavior).

**Important symbols / configuration**
- XCB setup: `xcb_connect`, `xcb_get_file_descriptor`.
- Extension lookup: `xcb_query_extension(..., "XInputExtension")` and `rep->major_opcode`.
- BIG-REQUEST enable: `xcb_big_requests_enable`.
- Manually packed request struct (`xise_req`) with key fields:
  - `opcode = XCB_INPUT_XI_SELECT_EVENTS`
  - `length_bigreq = 0` (explicit bug trigger comment)
  - `num_masks = 0` (comment notes this typically triggers `BadValue`)
- Raw I/O path: `write(fd, &xise_req, sizeof(xise_req))`, `poll`, `read`.
- Return code contract:
  - `0`: disconnected (`POLLHUP`) => expected/acceptable.
  - `1`: got matching `BadValue` for crafted request => malformed request got processed (regression).
  - `2`: unexpected response path => investigate.

**Dependencies**
- C/POSIX: `unistd.h`, `poll.h`, `stdlib.h`.
- XCB libs/headers: `xcb`, `xcb/bigreq.h`, `xcb/xinput.h`.

**Integration role**
- Low-level negative test payload for the Meson test target.
- Validates server request parsing boundary/validation behavior in BIG-REQUEST + XInput path.

**Risks**
- Minimal error handling:
  - No check for failed `xcb_connect`, null extension reply, or short `write/read`.
- Manual struct serialization relies on wire-layout assumptions (packing/endianness/alignment concerns).
- Uses raw fd I/O alongside XCB, which is intentional but brittle and tightly coupled to protocol framing expectations.

**Study notes**
- Test intentionally bypasses XCB request builders (“XCB can’t help us here”) to produce invalid wire data.
- The comments encode expected security posture: malformed client should be disconnected, not serviced with normal protocol error handling.

