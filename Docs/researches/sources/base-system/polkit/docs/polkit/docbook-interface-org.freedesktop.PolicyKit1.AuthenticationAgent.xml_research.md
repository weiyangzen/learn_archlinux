# Research: sources/base-system/polkit/docs/polkit/docbook-interface-org.freedesktop.PolicyKit1.AuthenticationAgent.xml

Source group: `group-004332-c5fdf92193a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/polkit/docs/polkit/docbook-interface-org.freedesktop.PolicyKit1.AuthenticationAgent.xml`
- **Purpose:** Defines the `org.freedesktop.PolicyKit1.AuthenticationAgent` D-Bus interface contract used by session agents when the system authority needs interactive authentication.
- **Important symbols/config:** Methods `BeginAuthentication(action_id, message, icon_name, details, cookie, identities)` and `CancelAuthentication(cookie)`; required cancel error `org.freedesktop.PolicyKit1.Error.Cancelled`; `cookie` is the correlation key.
- **Dependencies:** Tightly coupled to `org.freedesktop.PolicyKit1.Authority` methods `RegisterAuthenticationAgent`, `UnregisterAuthenticationAgent`, and `AuthenticationAgentResponse2`; references `Identity` struct and `PolkitAgentSession` helper/setuid flow.
- **Integration role:** This is the agent-side half of polkit’s interactive auth handshake; authority calls into agent, agent must call back to authority before returning.
- **Risks:** Returning before auth completion, not sending `AuthenticationAgentResponse2`, mishandling cancel paths, or mis-associating `cookie` can break auth flow or produce stale dialogs.
- **Study notes:** Track lifecycle as `Register -> BeginAuthentication -> Response2 or Cancelled -> return`; review known `details` keys (`polkit.caller-pid`, `polkit.subject-pid`) for context-rich UI.

## FILE: `sources/base-system/polkit/docs/polkit/docbook-interface-org.freedesktop.PolicyKit1.Authority.xml`
- **Purpose:** Canonical D-Bus spec for polkit authority at `/org/freedesktop/PolicyKit1/Authority` on bus name `org.freedesktop.PolicyKit1`.
- **Important symbols/config:** Core methods include `CheckAuthorization`, auth-agent registration/unregistration, `AuthenticationAgentResponse2`, temporary authorization APIs, and `Changed` signal; properties `BackendName`, `BackendVersion`, `BackendFeatures`.
- **Important enums/structs:** `CheckAuthorizationFlags` (`AllowUserInteraction`), `ImplicitAuthorization`, `AuthorityFeatures`, error domain `org.freedesktop.PolicyKit1.Error.*`; structs `Subject`, `Identity`, `ActionDescription`, `AuthorizationResult`, `TemporaryAuthorization`.
- **Dependencies:** Consumed directly via D-Bus and indirectly via `libpolkit-gobject-1`; interacts with session authentication agents and privileged helper path.
- **Integration role:** Defines the public authorization decision surface for mechanisms and the callback surface for authentication agents.
- **Risks:** Security-sensitive usage rules: only set interaction flag for real user actions, enforce unique `cancellation_id`, prefer `AuthenticationAgentResponse2` (explicitly notes security fix vs deprecated method), and avoid untrusted detail overrides.
- **Study notes:** Pay attention to subject encodings (`unix-process` with pidfd/pid+start-time, `unix-session`, `system-bus-name`) and result details (`temporary_authorization_id`, `dismissed`, retained-auth hints).

## FILE: `sources/base-system/polkit/docs/polkit/meson.build`
- **Purpose:** Wires gtk-doc generation for polkit docs.
- **Important symbols/config:** `gnome.gtkdoc(...)` with `doc_module = pk_api_name`; `src_dirs` includes `src/polkit` and `src/polkitagent`; excludes private headers; includes both D-Bus interface DocBook files in `content_files`; uses `polkit-1.types`; installs HTML assets.
- **Dependencies:** Meson `gnome` module, gtk-doc toolchain, `libpolkit_agent_dep`, image assets, generated symbols/types.
- **Integration role:** Build-time glue that turns API comments + DocBook sources into installed reference manual.
- **Risks:** Drift between documented symbols and source/types lists, missing asset paths, or wrong `fixxref_args` can produce broken docs/cross-links.
- **Study notes:** Any doc additions usually require synchronized edits across `content_files`, `polkit-1-sections.txt`, and `polkit-1.types`.

## FILE: `sources/base-system/polkit/docs/polkit/overview.xml`
- **Purpose:** Narrative guidance for designing mechanisms, clients, and authentication agents using polkit.
- **Important symbols/config:** Best-practice guidance around action granularity, implicit authorization choices (`auth_admin*` vs `auth_self*`), passing `polkit.message`/`polkit.gettext_domain`, handling missing authority service, and async authorization calls.
- **Dependencies:** References D-Bus authority methods, `libpolkit-gobject-1`, `libpolkit-agent-1`, `PolkitPermission`, `GtkLockButton`, and manpages (`polkit`, `polkitd`, `pkttyagent`).
- **Integration role:** Non-API but high-value behavioral spec that explains intended usage patterns and anti-patterns around the formal interfaces.
- **Risks:** Ignoring this guidance can cause UX regressions (blocking/threading), over-privileged defaults on multi-user systems, spoofing-prone designs, or fragile behavior when polkitd is unavailable.
- **Study notes:** Treat this as policy design doctrine: mechanism-centric checks, asynchronous flow, minimal rule bundling by apps, and clear fallback behavior.

## FILE: `sources/base-system/polkit/docs/polkit/polkit-1-docs.xml`
- **Purpose:** Top-level DocBook book that composes the full “polkit Reference Manual.”
- **Important symbols/config:** Uses XInclude to stitch `overview.xml`, D-Bus interface refs, library API XML files, auth-agent API, manpages, object hierarchy, glossary, index, and license appendix.
- **Dependencies:** Requires all referenced XML/SGML/manpage files and entities (`version.xml`, `extensiondir.xml`) to exist and resolve.
- **Integration role:** Central documentation manifest and ordering definition for published manual structure.
- **Risks:** Broken includes or stale paths silently degrade doc completeness or fail builds; typo `polit-index` id is likely harmless but notable.
- **Study notes:** Start here to understand doc information architecture and how generated/reference/manual content is merged.

## FILE: `sources/base-system/polkit/docs/polkit/polkit-1-sections.txt`
- **Purpose:** gtk-doc section index declaring which symbols appear in each API chapter.
- **Important symbols/config:** Enumerates public types/functions/macros for authority, subjects/identities, auth results/details/errors, temp auth, permission, and agent APIs; includes `<SUBSECTION Standard>` GObject boilerplate/macro symbols.
- **Dependencies:** Must match exported symbols from `src/polkit` and `src/polkitagent`.
- **Integration role:** Controls documentation grouping/completeness for generated API reference pages.
- **Risks:** Symbol drift causes missing docs, wrong categorization, or unresolved links despite code compiling.
- **Study notes:** Useful quick inventory of intended public API surface and de-facto ABI footprint.

## FILE: `sources/base-system/polkit/docs/polkit/polkit-1.types`
- **Purpose:** Lists GType getter functions for gtk-doc type scanning/introspection linkage.
- **Important symbols/config:** Covers core polkit object types plus agent types (`polkit_agent_session_get_type`, `polkit_agent_listener_get_type`, `polkit_agent_text_listener_get_type`).
- **Dependencies:** Corresponding type functions must exist and stay public.
- **Integration role:** Supports object hierarchy/type docs generation and cross-linking in gtk-doc output.
- **Risks:** Missing/stale entries lead to incomplete type docs and broken hierarchy pages.
- **Study notes:** Keep synchronized with newly introduced public GObject/GInterface types and deprecations.

