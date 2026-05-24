# Research: sources/base-system/linux-pam/libpamc/test/regress/test.secret@here

Source group: `group-003713-2e336fde63d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/linux-pam/libpamc/test/regress/run_test.sh](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/libpamc/test/regress/run_test.sh)
- **Purpose**: Minimal regression launcher for the C libpamc test client.
- **Important symbols/configuration**: Sets `LD_LIBRARY_PATH=../..` so `test.libpamc` resolves in-tree libpamc libs; sets `PAMC_AGENT_PATH=../agents` so libpamc can find the test agent.
- **Dependencies**: POSIX `/bin/sh`, compiled `./test.libpamc`, local agent binaries under `../agents`.
- **Integration role**: Environment bootstrap layer between build artifacts and regression executable.
- **Risks**: Relative paths are brittle (must run from this directory); inherits ambient environment; no error handling/log capture.
- **Study notes**: Confirms tests are designed to run against uninstalled local artifacts, not system-installed PAMC components.

### [sources/base-system/linux-pam/libpamc/test/regress/test.libpamc.c](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/libpamc/test/regress/test.libpamc.c)
- **Purpose**: C regression client for `libpamc`, validating challenge/response behavior of the `secret@here` agent via libpamc API.
- **Important symbols/configuration**:
  - `struct internal_packet { length, at, buffer }`: dynamic packet buffer helper.
  - `append_data`, `append_string`: packet building primitives.
  - `packet_to_prompt` / `prompt_to_packet`: conversion between local buffers and `pamc_bp_t` binary prompts.
  - PAMC API/macros: `pamc_start`, `pamc_converse`, `pamc_end`, `PAM_BP_RENEW/FILL/EXTRACT/...`.
  - Control flow constants: `PAM_BPC_SELECT`, `PAM_BPC_OK`, `PAM_BPC_DONE`, `PAM_BPC_TRUE`.
  - Identity format: `<login>@local.host`; fixed client cookie `"123451234512345"`.
  - Secret source: `~/.secret@here`, matched by identity prefix.
- **Dependencies**: `security/pam_client.h` (libpamc ABI), C runtime, `/usr/bin/md5sum`, `getlogin()`, agent discovery via `PAMC_AGENT_PATH`.
- **Integration role**: End-to-end protocol regression through official libpamc transport abstraction (as opposed to manual pipe framing).
- **Risks**:
  - Explicitly insecure digest generation (`echo ... | md5sum`) leaks material via process list and is shell-injection-prone.
  - Uses MD5 (weak cryptography), acceptable only for legacy regression parity.
  - Heavy `exit(1)` failure style; no cleanup on many error paths; multiple leaks (`malloc`/`strdup`/packet buffers/prompts not consistently freed).
  - `getlogin()` can fail in non-interactive/sessionless environments, making test flaky in CI/containers.
  - Parsing assumes simple whitespace-delimited secret file and no edge-case escaping.
- **Study notes**: This file is the libpamc reference flow to compare against the Perl script. For deeper protocol understanding, cross-read `pam_client.h` binary-prompt macros and the `secret@here` agent implementation.

### [sources/base-system/linux-pam/libpamc/test/regress/test.secret@here](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/libpamc/test/regress/test.secret@here)
- **Purpose**: Perl regression script that performs the same `secret@here` handshake directly over stdin/stdout binary prompts (without libpamc).
- **Important symbols/configuration**:
  - `open2(\*Reader,\*Writer,"../agents/secret\@here blah")`: launches agent subprocess.
  - Binary protocol helpers:
    - `WriteBinaryPrompt`: packs `length(4-byte N) + control(1-byte C) + data`.
    - `ReadBinaryPrompt`: reads/parses 5-byte header + payload.
  - Control expectations: first reply `1` (OK), second reply `0x03` (DONE).
  - `CreateDigest`: md5 via `/usr/bin/md5sum -`.
  - `IdentifyLocalSecret`: reads `~/.secret@here`, expects `<identifier> <secret>` lines.
  - Cookie/user domain defaults: `"12345"` and `<whoami>@local.host`.
- **Dependencies**: Perl with `IPC::Open2`, `/usr/bin/whoami`, `/usr/bin/md5sum`, agent binary in `../agents`, per-user secret file.
- **Integration role**: Protocol-level oracle/reference test for agent behavior; useful to distinguish libpamc issues from agent/protocol issues.
- **Risks**:
  - Same MD5/legacy-security caveats as C test.
  - Limited robustness on short reads and malformed packets; minimal retry/recovery semantics.
  - Hardcoded paths and assumptions about local user home/state reduce portability.
- **Study notes**: Good for understanding on-the-wire format quickly. Compare with `test.libpamc.c` to see what libpamc abstracts (packet framing, prompt object handling) versus raw protocol mechanics.

