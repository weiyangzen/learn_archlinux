# Research: sources/base-system/systemd/man/sd_bus_message_append_string_memfd.xml

Source group: `group-008441-aa6d5a3de703`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/man/sd_bus_message_append.xml`
- Purpose: Documents generic varargs append APIs (`sd_bus_message_append`, `sd_bus_message_appendv`) for writing typed payloads into D-Bus messages.
- Important symbols/configuration: D-Bus type grammar (`basic`, `array`, `variant`, `structure`, `dictionary`), container delimiters `() {}`, and array/dict count-first calling convention.
- Dependencies: `sd-bus.h`; includes shared tables/errors from `sd_bus_message_append_basic.xml`; relies on D-Bus type system spec.
- Integration role: Core high-level write API used by method-return/reply helpers and manual message construction.
- Risks: Varargs type/count mismatches are easy footguns; `va_list` is consumed/undefined afterward; container signatures must be exact.
- Study notes: `s`/`g` accept `NULL` as empty string; `h` duplicates passed FD (caller keeps original).

### FILE: `sources/base-system/systemd/man/sd_bus_message_append_array.xml`
- Purpose: Specialized APIs for appending arrays efficiently (`_array`, `_array_memfd`, `_array_iovec`, `_array_space`).
- Important symbols/configuration: Supports only trivial element types (`y n q i u x t d`, not `b`); size must be multiple of element width.
- Dependencies: `memfd_create(2)`, `struct iovec`, shared error include.
- Integration role: Performance-oriented alternatives to generic append for large binary/numeric arrays.
- Risks: Wrong type/size alignment, transport may not support memfd passing (fallback copy), `_space` pointer valid only until next message mutation.
- Study notes: `_memfd` may seal memfd and supports full-file shortcut (`offset=0,size=UINT64_MAX`).

### FILE: `sources/base-system/systemd/man/sd_bus_message_append_basic.xml`
- Purpose: Appends one basic D-Bus field with explicit type code.
- Important symbols/configuration: Full basic-type table (`y b n q i u x t d s o g h`) and expected C types.
- Dependencies: D-Bus basic type rules; shared error section reused by many manpages.
- Integration role: Primitive building block under generic append/read helpers.
- Risks: C-type mismatch (notably boolean is `int`), invalid UTF-8/object-path/signature inputs, sealed/invalid message state.
- Study notes: Value is copied; for `h` FD is duplicated; `NULL` for `s/o/g` maps to empty string.

### FILE: `sources/base-system/systemd/man/sd_bus_message_append_string_memfd.xml`
- Purpose: Appends string (`s`) data from memfd/iovec or reserved in-message space.
- Important symbols/configuration: `sd_bus_message_append_string_memfd`, `_string_iovec`, `_string_space`.
- Dependencies: `struct iovec`, `sd_bus_message_append_basic` string constraints.
- Integration role: Efficient/string-streaming alternatives to plain `append("s", ...)`.
- Risks: Payload must still satisfy D-Bus string validity; `_space` caller must populate correctly including terminating NUL expectations.
- Study notes: In iovec mode, `iov_base==NULL` inserts spaces (ASCII 32), not zeros.

### FILE: `sources/base-system/systemd/man/sd_bus_message_append_strv.xml`
- Purpose: Appends a D-Bus string array from a C `NULL`-terminated vector.
- Important symbols/configuration: `sd_bus_message_append_strv(sd_bus_message *m, char **l)` (treated as `const char *const *` logically).
- Dependencies: String constraints from `sd_bus_message_append_basic`.
- Integration role: Convenience wrapper for common `as` payloads.
- Risks: Input must be properly terminated and each string valid UTF-8/D-Bus `s`.
- Study notes: Both pointer array and strings are copied; caller data can be changed after call.

### FILE: `sources/base-system/systemd/man/sd_bus_message_at_end.xml`
- Purpose: Checks whether message/container read cursor reached end.
- Important symbols/configuration: `complete` flag chooses current container vs whole message.
- Dependencies: Sealed-message read semantics.
- Integration role: Guard for parser loops and safe container exit logic.
- Risks: Requires sealed message (`-EPERM`), null message (`-EINVAL`).
- Study notes: Added in v246.

### FILE: `sources/base-system/systemd/man/sd_bus_message_copy.xml`
- Purpose: Copies message payload elements from source message into destination.
- Important symbols/configuration: `all=false` copies one complete type; `all=true` copies until end of current scope.
- Dependencies: Message sealing/state rules.
- Integration role: Useful for forwarding/transform pipelines and partial cloning.
- Risks: Destination must be appendable/unsealed; source must be sealed; container boundaries matter.
- Study notes: Success return is boolean-like (“anything copied?”), not byte count.

### FILE: `sources/base-system/systemd/man/sd_bus_message_dump.xml`
- Purpose: Debug rendering of messages as text or JSON variant.
- Important symbols/configuration: `SD_BUS_MESSAGE_DUMP_WITH_HEADER`, `SD_BUS_MESSAGE_DUMP_SUBTREE_ONLY`.
- Dependencies: `sd-json` (`sd_json_variant_unref`, `sd_json_variant_dump`).
- Integration role: Diagnostics/introspection during development and troubleshooting.
- Risks: Output format is explicitly unstable/non-machine-contractual; read pointer moves.
- Study notes: Rewind with `sd_bus_message_rewind` after dump if parser position matters.

### FILE: `sources/base-system/systemd/man/sd_bus_message_get_cookie.xml`
- Purpose: Reads message cookie and reply-cookie metadata.
- Important symbols/configuration: `sd_bus_message_get_cookie`, `sd_bus_message_get_reply_cookie`.
- Dependencies: Message must have been sent (cookie assignment lifecycle).
- Integration role: Correlation of requests/replies and transaction tracing.
- Risks: `-ENODATA` if unsent or no reply-cookie field exists.
- Study notes: Cookie uniqueness is per bus peer, not global.

### FILE: `sources/base-system/systemd/man/sd_bus_message_get_monotonic_usec.xml`
- Purpose: Retrieves sender monotonic/realtime timestamps and kernel sequence number.
- Important symbols/configuration: `sd_bus_message_get_monotonic_usec`, `_get_realtime_usec`, `_get_seqnum`.
- Dependencies: Transport support plus `sd_bus_negotiate_timestamp`.
- Integration role: Ordering/forensics/audit metadata for incoming messages.
- Risks: `-ENODATA` common when transport or negotiation lacks support; receive order may differ from send order.
- Study notes: `seqnum + boot_id` is recommended as globally unique message identifier.

### FILE: `sources/base-system/systemd/man/sd_bus_message_get_signature.xml`
- Purpose: Signature inspection helpers for full message/current container and checks.
- Important symbols/configuration: `sd_bus_message_get_signature`, `sd_bus_message_is_empty`, `sd_bus_message_has_signature`.
- Dependencies: D-Bus signature semantics.
- Integration role: Defensive parsing and dispatch by expected payload schema.
- Risks: `get_signature` returns `NULL` on error; wrong `complete` usage can validate wrong scope.
- Study notes: `has_signature(..., NULL)` is treated as empty-signature check.

### FILE: `sources/base-system/systemd/man/sd_bus_message_get_type.xml`
- Purpose: Queries message kind, error mapping, sender creds, and predicate helpers.
- Important symbols/configuration: `get_type`, `get_error`, `get_errno`, `get_creds`, `is_signal`, `is_method_call`, `is_method_error`.
- Dependencies: Error mapping subsystem (`sd-bus-errors`, `sd_bus_error_add_map`), message creators.
- Integration role: Core routing/validation for handlers and reply/error code paths.
- Risks: Null parameter handling (`-EINVAL`), interpreting `get_errno` (always non-negative) vs other APIs.
- Study notes: Getter pointer results are borrowed (not transferred).

### FILE: `sources/base-system/systemd/man/sd_bus_message_new.xml`
- Purpose: Low-level message allocation and message refcount lifecycle APIs.
- Important symbols/configuration: message type enum constants, `sd_bus_message_ref/unref/unrefp`, `sd_bus_message_get_bus`.
- Dependencies: Attached `sd_bus` object and connection state.
- Integration role: Foundation for all explicit message construction flows.
- Risks: Invalid type, unconnected/null bus (`-ENOTCONN`), misuse after refcount hits zero.
- Study notes: Interactive-authorization flag inherits initial bus setting.

### FILE: `sources/base-system/systemd/man/sd_bus_message_new_method_call.xml`
- Purpose: Constructs method-call messages and method-return messages.
- Important symbols/configuration: destination/path/interface/member validation; return creation from `call`.
- Dependencies: D-Bus naming/path/interface/member syntax; related high-level `sd_bus_call_method`.
- Integration role: Manual RPC request/reply framing.
- Risks: Invalid identifiers (`-EINVAL`), return creation requires method-call input and suitable call state (sealed/cookie constraints).
- Study notes: `destination` and sometimes `interface` may be `NULL` by API contract.

### FILE: `sources/base-system/systemd/man/sd_bus_message_new_method_error.xml`
- Purpose: Builds error-reply messages from `sd_bus_error`, name+format, or errno.
- Important symbols/configuration: `_new_method_error`, `_errorf`, `_errno`, `_errnof`.
- Dependencies: `sd_bus_error_*`, errno-to-D-Bus mapping.
- Integration role: Structured error responses in method handlers.
- Risks: Unset `sd_bus_error` rejected, call must be valid method call on connected bus.
- Study notes: `error==0` path can create “no-information” error reply, which may surprise consumers.

### FILE: `sources/base-system/systemd/man/sd_bus_message_new_signal.xml`
- Purpose: Creates broadcast or targeted signal messages.
- Important symbols/configuration: `sd_bus_message_new_signal`, `sd_bus_message_new_signal_to`.
- Dependencies: Valid D-Bus path/interface/member; destination-setting semantics.
- Integration role: Event publication from services.
- Risks: Identifier validation failures; bus must be connected.
- Study notes: `_signal_to` is shorthand for signal creation plus destination set.

### FILE: `sources/base-system/systemd/man/sd_bus_message_open_container.xml`
- Purpose: Container stack APIs for writing (`open/close`) and reading (`enter/exit`) nested types.
- Important symbols/configuration: container types `r/a/v/e`; `contents` signature must match.
- Dependencies: Signature grammar from append/read docs; `sd_bus_message_skip` for unread members.
- Integration role: Required for structured payloads beyond flat basic types.
- Risks: Unread members block `exit_container` (`-EBUSY`); type/content mismatch (`-ENXIO`); malformed message (`-EBADMSG`).
- Study notes: Behaves as stack; deep nesting is explicit and strict.

### FILE: `sources/base-system/systemd/man/sd_bus_message_read.xml`
- Purpose: Generic varargs reader and type peeking API.
- Important symbols/configuration: `sd_bus_message_read`, `readv`, `peek_type`; same grammar as append.
- Dependencies: Basic-type table imported from `sd_bus_message_read_basic.xml`.
- Integration role: Primary deserialization interface for handlers/clients.
- Risks: Pointer-type mismatch, variant/array “input args” misuse, borrowed string pointers lifetime, FD not duplicated.
- Study notes: `types` may be `NULL`/empty (no-op); `peek_type` returns `0` at end.

### FILE: `sources/base-system/systemd/man/sd_bus_message_read_array.xml`
- Purpose: Zero-copy-style access to array payload of trivial types.
- Important symbols/configuration: `type` may be explicit trivial type or `NUL` wildcard.
- Dependencies: Native-endian parsing requirement.
- Integration role: Fast path for large numeric/boolean arrays.
- Risks: Not usable for non-trivial arrays (`as`, structs, etc.); pointer lifetime tied to message; `-EOPNOTSUPP` on endian mismatch.
- Study notes: Empty arrays return size 0 with non-dereferenceable non-null pointer.

### FILE: `sources/base-system/systemd/man/sd_bus_message_read_basic.xml`
- Purpose: Reads one basic field from current read position.
- Important symbols/configuration: Full basic type map and exact expected output pointer types.
- Dependencies: D-Bus spec basic types.
- Integration role: Lowest-level typed pull API; shared error entries reused elsewhere.
- Risks: Borrowed string/object/signature pointers invalid after message mutation/free; FD ownership remains with message.
- Study notes: Returns `0` when end of currently opened array is reached.

### FILE: `sources/base-system/systemd/man/sd_bus_message_read_strv.xml`
- Purpose: Reads `as`/`ao`/`ag` arrays into newly allocated or extended strv.
- Important symbols/configuration: `read_strv` transfers ownership; `read_strv_extend` appends into existing `*l`.
- Dependencies: strv allocation utilities/conventions.
- Integration role: Convenience for common string-list payloads.
- Risks: Caller must free result; `NULL` may represent empty list; requires sealed/readable message state.
- Study notes: Extension API is useful for aggregating multiple list fields/messages.

### FILE: `sources/base-system/systemd/man/sd_bus_message_rewind.xml`
- Purpose: Resets read pointer to message start or current-container start.
- Important symbols/configuration: `complete` controls scope when inside container.
- Dependencies: Sealed-message read lifecycle.
- Integration role: Re-parse/re-dump scenarios after prior reads.
- Risks: Fails on unsealed message (`-EPERM`) or null message.
- Study notes: Return value indicates whether target scope is empty.

### FILE: `sources/base-system/systemd/man/sd_bus_message_seal.xml`
- Purpose: Finalizes message for transmission with cookie/timeout metadata.
- Important symbols/configuration: `sd_bus_message_seal(m, cookie, timeout_usec)`.
- Dependencies: `sd_bus_send`, `sd_bus_call`, `sd_bus_call_async`.
- Integration role: Transition point from mutable construction to immutable sendable object.
- Risks: Open containers (`-EBADMSG`), reply signature/vtable mismatch (`-ENOMSG`).
- Study notes: Usually implicit; send/call APIs auto-seal when needed.

### FILE: `sources/base-system/systemd/man/sd_bus_message_sensitive.xml`
- Purpose: Marks message memory as sensitive for zeroing on release.
- Important symbols/configuration: One-way marking via `sd_bus_message_sensitive`.
- Dependencies: Message lifecycle and reply propagation behavior.
- Integration role: Security hardening for credential/secret payloads.
- Risks: Cannot unmark once set; must apply before relying on sanitization semantics.
- Study notes: Sensitive marking propagates to replies of sensitive calls.

### FILE: `sources/base-system/systemd/man/sd_bus_message_set_destination.xml`
- Purpose: Sets/gets addressing fields (destination/sender) and reads header path/interface/member.
- Important symbols/configuration: `set_destination`, `set_sender`, corresponding getters.
- Dependencies: D-Bus service-name validity and message header semantics.
- Integration role: Addressing control for direct send/forward/unicast patterns.
- Risks: Setters fail when sealed or field already set (`-EPERM`, `-EEXIST`); getters may return `NULL` for non-applicable message types.
- Study notes: Returned strings are internal storage (borrowed, immutable).

### FILE: `sources/base-system/systemd/man/sd_bus_message_set_expect_reply.xml`
- Purpose: Controls per-message flags for reply expectation, auto-start, and interactive authorization.
- Important symbols/configuration: `NO_REPLY_EXPECTED`, `NO_AUTO_START`, `ALLOW_INTERACTIVE_AUTHORIZATION`.
- Dependencies: Method-call semantics and receiver policy frameworks (e.g., polkit).
- Integration role: Call behavior tuning (fire-and-forget, activation suppression, auth interaction).
- Risks: Getter semantics for first two are inverted (positive means flag not set); cannot set on sealed/wrong-type message.
- Study notes: Interactive-authorization flag should be paired with appropriate call timeout.

### FILE: `sources/base-system/systemd/man/sd_bus_message_skip.xml`
- Purpose: Advances read pointer without materializing values.
- Important symbols/configuration: `types` same grammar as `read`; `NULL` means skip one element of any type.
- Dependencies: Sealed, parseable message state.
- Integration role: Efficient selective parsing and container draining.
- Risks: End-of-message/type mismatch scenarios (`-ENXIO`, `-EBADMSG`), unsealed message (`-EPERM`).
- Study notes: Often paired with `enter/exit_container` to clear unread tails.

### FILE: `sources/base-system/systemd/man/sd_bus_message_verify_type.xml`
- Purpose: Checks whether current element type/signature matches expectation.
- Important symbols/configuration: `type` and/or `contents`; if both given, `type` must be container.
- Dependencies: Type grammar from append docs.
- Integration role: Defensive parser guards before `read`/`enter_container`.
- Risks: Invalid argument combinations (`-EINVAL`), requires sealed message.
- Study notes: Returns false (0) on mismatch or end-of-message without treating as hard error.

### FILE: `sources/base-system/systemd/man/sd_bus_negotiate_fds.xml`
- Purpose: Enables/disables feature negotiation: FD passing, timestamps, sender creds; exposes negotiated creds mask.
- Important symbols/configuration: `sd_bus_negotiate_fds`, `_timestamp`, `_creds(mask)`, `sd_bus_get_creds_mask`.
- Dependencies: Transport capabilities; `sd_bus_start`; downstream readers (`get_monotonic_usec`, `get_creds`, etc.).
- Integration role: Connection capability policy setup before/after start (depending on feature).
- Risks: `negotiate_fds` must be before start; shared-bus consumers can conflict if disabling metadata.
- Study notes: Docs explicitly note timestamp support is generally absent currently.

### FILE: `sources/base-system/systemd/man/sd_bus_new.xml`
- Purpose: Bus object allocation/lifecycle and convenience unref+close/flush variants.
- Important symbols/configuration: `sd_bus_new/ref/unref/unrefp`, `close_unref`, `flush_close_unref`, and `*_p` cleanup helpers.
- Dependencies: Later configuration (`sd_bus_set_address`) + `sd_bus_start`.
- Integration role: Entry point for low-level custom bus-connection setup.
- Risks: Mismanaged refs/leaks; misuse after unref-to-zero.
- Study notes: Prefer `sd_bus_default_*`/`sd_bus_open_*` for common cases.

### FILE: `sources/base-system/systemd/man/sd_bus_path_encode.xml`
- Purpose: Reversible mapping between arbitrary external IDs and valid D-Bus object paths.
- Important symbols/configuration: `encode/decode` and template-based `encode_many/decode_many` with `%` placeholders.
- Dependencies: D-Bus object-path syntax constraints.
- Integration role: Stable object path derivation from app-level identifiers.
- Risks: Prefix/template mismatches during decode; output allocations must be freed by caller.
- Study notes: Escape scheme uses `_` + hex; empty ID becomes `_`.

### FILE: `sources/base-system/systemd/man/sd_bus_pending_method_calls.xml`
- Purpose: Reports count of pending outgoing async method calls.
- Important symbols/configuration: `sd_bus_pending_method_calls(sd_bus *bus)`.
- Dependencies: Async call subsystem (`sd_bus_call_async`).
- Integration role: Backpressure/health metrics for client RPC pipeline.
- Risks: `-ECHILD` in post-fork/cross-module misuse; `NULL` bus silently returns 0.
- Study notes: Added in version 257 (newer API surface).

### FILE: `sources/base-system/systemd/man/sd_bus_process.xml`
- Purpose: Drives bus connection progress (auth/I/O/dispatch), one operation per call.
- Important symbols/configuration: optional `ret` returns unhandled message with owned ref.
- Dependencies: event-loop integration (`sd_bus_wait`, `sd_bus_get_fd`, `sd_bus_attach_event`).
- Integration role: Central pump for manual-loop users.
- Risks: Reentrant invocation (`-EBUSY`), post-fork use (`-ECHILD`), terminated connection errors.
- Study notes: Handlers returning `0` mean “not handled”, allowing further dispatch or `ret` delivery.

### FILE: `sources/base-system/systemd/man/sd_bus_query_sender_creds.xml`
- Purpose: Obtains sender credentials and privilege checks for a message.
- Important symbols/configuration: `sd_bus_query_sender_creds(mask, creds**)`, `sd_bus_query_sender_privilege(capability)`.
- Dependencies: Attached creds, optional augmentation, fallback to `sd_bus_get_name_creds`/`sd_bus_get_owner_creds`.
- Integration role: Authorization decisions in service handlers.
- Risks: Requires sealed message and connected bus; available creds may be partial by transport/policy.
- Study notes: `creds` ownership is transferred and must be unref’d by caller.

### FILE: `sources/base-system/systemd/man/sd_bus_reply_method_error.xml`
- Purpose: Sends error replies directly (without manual message object choreography).
- Important symbols/configuration: multiple variants (`error`, `errorf`, `errno`, `errnof`, plus `va_list` forms).
- Dependencies: `sd_bus_message_new_method_error*`, `sd_bus_send`.
- Integration role: Primary ergonomic API for method-handler failure paths.
- Risks: Invalid/non-method call, detached bus, unset error object; may propagate send-layer failures.
- Study notes: If caller marked request as no-reply-expected, function succeeds without transmitting.

### FILE: `sources/base-system/systemd/man/sd_bus_reply_method_return.xml`
- Purpose: Sends success replies to method calls using append-style type strings.
- Important symbols/configuration: `sd_bus_reply_method_return`, `sd_bus_reply_method_returnv`.
- Dependencies: Append grammar and send path.
- Integration role: Ergonomic success-return API in server handlers.
- Risks: Input call must be valid method call attached to connected bus; send errors bubble up.
- Study notes: Also no-op-success when no reply is expected.

### FILE: `sources/base-system/systemd/man/sd_bus_request_name.xml`
- Purpose: Requests/releases well-known bus names, sync and async.
- Important symbols/configuration: request flags `ALLOW_REPLACEMENT`, `REPLACE_EXISTING`, `QUEUE`; async callback/slot behavior.
- Dependencies: Bus-broker semantics and name-owner lifecycle.
- Integration role: Service identity acquisition and relinquishing.
- Risks: `QUEUE` returning `0` means queued (not failure); only works on broker connections, not direct peers.
- Study notes: Async default callback may terminate connection on acquisition failure if callback is `NULL`.

### FILE: `sources/base-system/systemd/man/sd_bus_send.xml`
- Purpose: Queues a message for transfer (`send`, `send_to`, `message_send`).
- Important symbols/configuration: optional cookie output; `send_to` destination shorthand.
- Dependencies: Message sealing behavior, transport buffering, `sd_bus_process` flushing.
- Integration role: Core transmit primitive under call/reply convenience APIs.
- Risks: FD-passing unsupported (`-EOPNOTSUPP`), write queue full (`-ENOBUFS`), connection lifecycle errors.
- Study notes: If `cookie==NULL` and message unsealed, API assumes no reply expected and sets headers accordingly.

### FILE: `sources/base-system/systemd/man/sd_bus_service_reconnect.c`
- Purpose: Complete example service that auto-reconnects to system bus and re-registers objects/name after broker restart.
- Important symbols/configuration: `object` struct (shared `bus`/`event` pointers), `setup()`, `on_disconnect`, `request_name_callback`, `property_get`, static vtable exposing `Example` property.
- Dependencies: `libsystemd` (`sd-bus`, `sd-event`), system bus socket path, external D-Bus policy config for owning `org.freedesktop.ReconnectExample`.
- Integration role: Practical reference for resilient daemon architecture using async name request + disconnect signal + event attachment.
- Risks: Assumes policy permits ownership; callback exits event loop on non-transient name errors; shutdown release-name may fail if bus already gone.
- Study notes: Demonstrates good lifecycle hygiene: detach/close old bus on reconnect, re-add vtable/matches, and cleanup via `sd_bus_flush_close_unrefp`/`sd_event_unrefp`.

