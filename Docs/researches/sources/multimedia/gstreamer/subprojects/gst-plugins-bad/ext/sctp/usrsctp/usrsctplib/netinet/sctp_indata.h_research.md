# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_indata.h

Source group: `group-024321-5cf80666d404`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sctp_indata.c`

**Purpose**
- Core SCTP inbound data path: parses `DATA`/`I-DATA`, manages receive window (`rwnd`), TSN mapping arrays, stream reordering/reassembly, partial delivery, and SACK/NR-SACK processing.
- Also handles sender-side ACK consequences (freeing sent chunks, fast retransmit marking, congestion-control callbacks, PR-SCTP forward progress).

**Important symbols/configuration**
- Receive window and buffering: `sctp_set_rwnd()`, `sctp_calc_rwnd()`, `asoc->my_rwnd`, `size_on_reasm_queue`, `size_on_all_streams`, `cnt_*`, `sctp_max_chunks_on_queue`.
- Read queue/control objects: `struct sctp_queued_to_read`, `sctp_build_readq_entry()`, `sctp_build_ctl_nchunk()`, `sctp_add_to_readq()`.
- Reassembly/delivery: `sctp_queue_data_to_stream()`, `sctp_queue_data_for_reasm()`, `sctp_deliver_reasm_check()`, `sctp_add_chk_to_control()`, `sctp_place_control_in_stream()`.
- TSN tracking/sliding: `mapping_array`, `nr_mapping_array`, `mapping_array_base_tsn`, `highest_tsn_inside_{map,nr_map}`, `sctp_slide_mapping_arrays()`, `sctp_map_lookup_tab`.
- SACK processing: `sctp_sack_check()`, `sctp_express_handle_sack()`, `sctp_handle_sack()`, `sctp_process_segment_range()`, `sctp_strike_gap_ack_chunks()`.
- PR-SCTP: `sctp_try_advance_peer_ack_point()`, `sctp_handle_forward_tsn()`, `send_forward_tsn()`, handling `SCTP_FORWARD_TSN_SKIP`.
- Feature/sysctl switches heavily gate behavior: `idata_supported`, `sctp_do_drain`, `sctp_cmt_use_dac`, logging flags, delayed-ack/sack frequency, PR-SCTP flags.

**Dependencies**
- Tight coupling to SCTP core headers/modules: PCB/association structures, mbuf/socket buffer accounting, timers, output path, auth/asconf/reset subsystems, congestion-control function pointers.
- Uses OS-conditional paths (`__Userspace__`, FreeBSD/Apple/Windows branches) and lock primitives (`SCTP_TCB_LOCK`, `SCTP_INP_READ_LOCK`, socket locks).
- Relies on many utility macros for TSN/MID wrap-safe comparisons (`SCTP_TSN_*`, `SCTP_MID_*`) and queue ops (`TAILQ_*`).

**Integration role**
- Acts as the junction between packet input (`sctp_input`) and upper-layer delivery (`read_queue`/socket wakeups/callbacks), while feeding back ACK state into retransmission and congestion-control logic.
- Bridges receive-side correctness (fragment ordering, stream ordering, cumulative TSN progression) with send-side control loops (flight accounting, RTO updates, fast retransmit decisions).

**Risks**
- High state complexity: many interacting flags (`end_added`, `pdapi_started`, `on_strm_q`, `sent` states) and dual queueing planes (stream vs read queue).
- Lock/refcount fragility under conditional unlock/relock sections (notably Apple/userspace callbacks).
- Abort-on-protocol-violation is frequent; malformed peers can trigger many edge paths.
- Mapping-array and queue-size accounting must stay consistent; invariants show known sensitivity to underflow/logic drift.
- Old `DATA` vs `I-DATA` compatibility paths and PR-SCTP/CMT branches increase maintenance and regression surface.

**Study notes**
- Read in this order: `sctp_process_data()` -> `sctp_process_a_data_chunk()` -> `{queue_to_stream, queue_for_reasm, deliver_reasm_check}` -> `sctp_sack_check()` -> `{express_handle_sack, handle_sack}`.
- Track lifecycle of a single TSN/MID through mapping arrays, stream queues, read queue, then SACK-driven sender cleanup.
- Pay special attention to transitions between revocable/non-revocable maps (`mapping_array` vs `nr_mapping_array`) and partial-delivery behavior.

---

## `sctp_indata.h`

**Purpose**
- Public interface for inbound data/SACK handling in the SCTP stack and helper constructors for read-queue/control ancillary data.

**Important symbols/configuration**
- Exposes core APIs: `sctp_process_data()`, `sctp_handle_sack()`, `sctp_express_handle_sack()`, `sctp_sack_check()`, `sctp_slide_mapping_arrays()`, `sctp_handle_forward_tsn()`, `sctp_update_acked()`.
- Declares `sctp_build_readq_entry()` and macro `sctp_build_readq_entry_mac(...)` for fast initialization of `sctp_queued_to_read`.
- Includes `sctp_try_advance_peer_ack_point()` for PR-SCTP forward-TSN logic.

**Dependencies**
- Requires SCTP internal structs (`sctp_tcb`, `sctp_association`, `sctp_nets`, `sctp_tmit_chunk`, mbuf/chunk structs); intended for kernel/userspace SCTP internal build contexts.

**Integration role**
- Defines the contract used by input, output, timer, and stream-scheduler paths to invoke inbound parsing/delivery and ACK handling consistently.

**Risks**
- Macro-based initializer (`sctp_build_readq_entry_mac`) duplicates object setup logic; drift from `sctp_build_readq_entry()` implementation is a maintenance risk.
- Header exposes many internals, so signature/field changes can ripple widely across SCTP modules.

**Study notes**
- Use this header as the function map, then inspect corresponding `sctp_indata.c` implementations for behavior.
- Compare macro vs function initialization fields when debugging read-queue metadata inconsistencies.

