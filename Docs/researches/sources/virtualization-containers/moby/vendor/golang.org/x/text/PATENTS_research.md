# Research: sources/virtualization-containers/moby/vendor/golang.org/x/text/PATENTS

Source group: `group-034334-a20bfc999f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/text/LICENSE`

**Purpose**
- Defines the redistribution and liability terms for vendored `golang.org/x/text` code (BSD-3-Clause style Go project license text).

**Important Symbols / Configuration**
- No code symbols or runtime configuration.
- Key legal conditions:
  - Preserve copyright + license/disclaimer in source redistributions.
  - Reproduce same notices in binary redistributions/docs.
  - No endorsement use of Google LLC or contributor names without permission.
  - Full “AS IS” warranty disclaimer and limitation of liability.

**Dependencies**
- No technical dependencies.
- Legal dependency: downstream packaging/release processes must carry required notices.

**Integration Role**
- Establishes compliance requirements for including this vendored library inside Moby’s source and distributed binaries.
- Affects release engineering, image packaging, and third-party notice generation.

**Risks**
- Compliance risk if notices/disclaimers are omitted in source/binary distributions.
- Branding/legal risk if project/contributor names are used in marketing without permission.
- No direct runtime/security behavior impact by itself.

**Study Notes**
- Treat as authoritative licensing metadata for this vendored subtree.
- Verify corresponding NOTICE/license-bundle generation includes this text for binary artifacts.

---

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/text/PATENTS`

**Purpose**
- Adds a patent grant from Google for “this implementation” of Go-distributed works, including relevant claims necessarily infringed by that implementation.

**Important Symbols / Configuration**
- No code symbols or runtime configuration.
- Key legal mechanics:
  - Patent license is perpetual/worldwide/non-exclusive/royalty-free/irrevocable (with termination condition).
  - Scope limited to claims necessarily infringed by the implementation (not by further modifications only).
  - Termination triggers if recipient initiates/joins certain patent litigation alleging infringement by this implementation.

**Dependencies**
- No technical dependencies.
- Legal dependency on recipient conduct (litigation behavior affects grant continuity).

**Integration Role**
- Complements LICENSE by clarifying patent rights posture for vendored Go project code.
- Relevant to legal review of redistribution and enterprise consumption of Moby builds containing this subtree.

**Risks**
- Patent-license termination risk under specified litigation scenarios.
- Misinterpretation risk if teams assume patent coverage extends to all downstream modifications.

**Study Notes**
- Keep paired with LICENSE in third-party legal documentation.
- For policy-sensitive distributions, flag this termination clause for legal/compliance review.

