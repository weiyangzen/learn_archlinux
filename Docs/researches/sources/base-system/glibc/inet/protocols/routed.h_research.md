# Research: sources/base-system/glibc/inet/protocols/routed.h

Source group: `group-002347-12356a83bc3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/inet/protocols/routed.h`

- **Purpose**: Defines wire-level data structures and constants for legacy RIP (Routing Information Protocol) used by BSD `routed`-style components.
- **Important symbols/config**: `RIPVERSION`, `struct netinfo`, `struct rip` (with union-backed variable payload), command codes `RIPCMD_*`, routing limits like `HOPCNT_INFINITY`, `MAXPACKETSIZE`, and timing policy constants (`SUPPLY_INTERVAL`, `EXPIRE_TIME`, `GARBAGE_TIME`, etc.).
- **Dependencies**: Includes `<sys/socket.h>` for `struct sockaddr`; relies on C layout assumptions for packet parsing.
- **Integration role**: Shared ABI/protocol contract between userland routing daemons/tools and network packet serialization/deserialization logic; not active routing logic itself.
- **Risks**: Uses old struct layout patterns (`ru_nets[1]` flexible-tail idiom), fixed packet size assumptions, and historical RIP v1 semantics (no modern auth/security). Easy to misuse if mixed with modern sockaddr variants or different packing expectations.
- **Study notes**: Track how timer constants map to daemon state transitions (valid -> invalid -> garbage). Compare with RIP v2 docs to understand what this header omits.

## FILE: `sources/base-system/glibc/inet/protocols/rwhod.h`

- **Purpose**: Declares packet format for the historical `rwho/rwhod` host status broadcast protocol.
- **Important symbols/config**: `struct outmp` (tty/user/session time), `struct whod` (host metadata, load averages, boot time, array of `whoent`), `WHODVERSION`, `WHODTYPE_STATUS`.
- **Dependencies**: Includes `<sys/types.h>` for integer typedefs and `<paths.h>` for runtime path definitions (formerly `_PATH_RWHODIR`).
- **Integration role**: Serves as compatibility schema for tools/daemons exchanging `rwhod` status datagrams and reading spool/status files.
- **Risks**: Fixed-width char fields can truncate names; integer fields (`int`, `int32_t`) are architecture/endianness sensitive across heterogeneous systems; large static array size depends on `sizeof(struct whoent)`.
- **Study notes**: Verify how producers/consumers normalize byte order and time units; check whether modern builds still use this protocol or only keep header compatibility.

## FILE: `sources/base-system/glibc/inet/protocols/talkd.h`

- **Purpose**: Defines request/response protocol structures for classic `talk` client and `talkd` invitation server rendezvous workflow.
- **Important symbols/config**: `CTL_MSG`, `CTL_RESPONSE`, `TALK_VERSION`; request types (`LEAVE_INVITE`, `LOOK_UP`, `DELETE`, `ANNOUNCE`); response codes (`SUCCESS`, `NOT_HERE`, `BADVERSION`, etc.); operational timers `MAX_LIFE`, `RING_WAIT`; fixed string sizes `NAME_SIZE`, `TTY_SIZE`.
- **Dependencies**: Includes `<sys/types.h>`, `<sys/socket.h>`, `<stdint.h>`, and `<bits/types/struct_osockaddr.h>` (legacy 4.3-style socket address type).
- **Integration role**: Contract between talk clients and daemon for invitation storage, lookup, and announcement before opening a direct stream session.
- **Risks**: Uses obsolete `osockaddr` and fixed-size username/tty buffers; protocol is unauthenticated and historically insecure on untrusted networks; strict struct layout compatibility required.
- **Study notes**: Focus on handshake sequence (`LOOK_UP` -> `ANNOUNCE` -> `CTL_RESPONSE`) and how `id_num` correlates request/response state.

## FILE: `sources/base-system/glibc/inet/protocols/timed.h`

- **Purpose**: Defines the Time Synchronization Protocol (TSP) message format and command taxonomy used by legacy `timed` systems.
- **Important symbols/config**: `TSPVERSION`, `MAXHOSTNAMELEN`, `struct tsp` with union payload (`tsp_time` or `tsp_hopcnt`), command constants `TSP_*` (election, master/slave control, date setting, trace, loop detection), `TSPTYPENUMBER`.
- **Dependencies**: Includes `<sys/types.h>` and `<sys/time.h>` for `struct timeval`.
- **Integration role**: Shared message schema for master/slave election and time-adjustment control traffic in `timed`-style daemons/tools.
- **Risks**: Legacy protocol with no built-in trust model; ambiguous union usage requires correct interpretation by `tsp_type`; potential portability issues from fixed hostname length and struct representation.
- **Study notes**: Map each `TSP_*` type to protocol phases (discovery, election, sync, conflict resolution). Pay attention to where `tsp_seq` is validated to prevent stale/looped control messages.

