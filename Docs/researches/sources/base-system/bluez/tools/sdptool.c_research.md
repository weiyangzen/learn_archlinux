# Research: sources/base-system/bluez/tools/sdptool.c

## Purpose
Implements the BlueZ SDP command-line client for browsing, querying, and publishing Bluetooth Service Discovery Protocol records.

## Important Symbols / Config
- Large command-dispatch table mapping subcommands (browse/search/add/del-style flows) to handlers.
- Service record construction logic for common profiles, including attribute lists and UUID/class setup.
- SDP session management for local/remote operations and record registration lifecycle.
- Output formatting paths (human-readable inspection of service attributes and protocol descriptors).

## Dependencies
- BlueZ SDP library interfaces (`sdp_*` APIs, UUID/data element helpers, session calls).
- Bluetooth address/transport utilities from BlueZ common libraries.
- Standard CLI parsing and memory lifecycle management in C.

## Integration Role
- Core diagnostic and provisioning tool for legacy/classic Bluetooth service discovery workflows.
- Supports developers/operators validating remote service exposure and local record registration.
- Acts as a reference implementation for SDP data-model handling in user-space.

## Risks
- High complexity and command-surface area increase maintenance burden.
- Attribute/record construction errors can silently publish malformed service records.
- Legacy behavior compatibility constraints can make refactoring risky.
- Input validation gaps in CLI data can trigger hard-to-debug runtime failures.

## Study Notes
- Start from command dispatch and follow one command end-to-end (parse -> session -> record/query -> print).
- Identify reusable record-construction helpers versus command-specific logic.
- Verify ownership/lifetime patterns around SDP data elements and session teardown.
