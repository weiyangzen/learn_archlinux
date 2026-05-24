# Research: sources/graphics/wayland-protocols/unstable/idle-inhibit/idle-inhibit-unstable-v1.xml

Source group: `group-022223-cda0020a02b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/unstable/idle-inhibit/README`

**Purpose**
- Minimal descriptor for the unstable Wayland idle-inhibit protocol; states it is a “Screensaver inhibition protocol” and identifies maintainer ownership.

**Important symbols/configuration**
- No technical symbols or config in this file.
- Maintainer metadata:
  - Bryce Harrington `<bryce@osg.samsung.com>`

**Dependencies**
- Implicitly tied to the adjacent protocol XML (`idle-inhibit-unstable-v1.xml`) for actual interface definition.

**Integration role**
- Acts as a top-level index/label in the protocol directory, helping source navigability and ownership tracking in protocol collections.

**Risks**
- Extremely sparse; does not document behavior, versioning, or migration notes itself, so users must rely on XML/spec consumers for real details.

**Study notes**
- Treat as metadata only; use the XML file as authoritative for API semantics.


### FILE: `sources/graphics/wayland-protocols/unstable/idle-inhibit/idle-inhibit-unstable-v1.xml`

**Purpose**
- Defines unstable Wayland protocol `idle_inhibit_unstable_v1` for client-driven inhibition of compositor idle behavior (blanking/locking/screensaver/power-save effects) based on surface relevance.

**Important symbols/configuration**
- Protocol name: `idle_inhibit_unstable_v1`
- Interface: `zwp_idle_inhibit_manager_v1` (version `1`)
  - `destroy` (destructor): destroys manager object.
  - `create_inhibitor(id, surface)`:
    - `id`: `new_id` of `zwp_idle_inhibitor_v1`
    - `surface`: `wl_surface` being protected from idle effects
- Interface: `zwp_idle_inhibitor_v1` (version `1`)
  - `destroy` (destructor): removes inhibitor effect from associated `wl_surface`
- Behavioral constraints in description:
  - Inhibitor is honored only while associated surface is visually relevant/visible.
  - Not honored when surface is destroyed/unmapped/occluded/invisible.
  - Not retroactive if system is already idled when created; takes effect on later idle cycles.

**Dependencies**
- Core Wayland type dependency: `wl_surface`.
- Requires compositor support for global `zwp_idle_inhibit_manager_v1`.
- Protocol-generation/tooling dependency implied by XML interface schema (codegen in client/compositor stacks).

**Integration role**
- Adds a per-surface control point for apps needing uninterrupted display availability (e.g., media/presentation-like workflows) without globally disabling system idle policy.
- Integrates as an unstable extension layered over core Wayland objects.

**Risks**
- Marked explicitly experimental/unstable:
  - Backward-incompatible changes may occur via renamed protocol/interface versions.
  - Consumers must be version-aware and resilient to absence or evolution of globals.
- Semantics are compositor-mediated (“will not be honored” in several states), so behavior can vary with visibility/state tracking details.

**Study notes**
- Key lifecycle: bind manager global -> `create_inhibitor(surface)` -> keep inhibitor object alive while needed -> destroy inhibitor/manager when done.
- Correctness depends on understanding that inhibition is conditional, not absolute; visibility and idle-state timing are central to expected behavior.

