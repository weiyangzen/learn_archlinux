# Research: sources/arch-packaging/aurweb/doc/sso.txt

## Purpose
Quick-start setup guide for integrating aurweb with Keycloak-based OpenID Connect single sign-on in local/developer environments.

## Important Symbols / Config
- Keycloak install source: official Arch package (`pacman -S keycloak`).
- Default Keycloak HTTP port `8080` conflicts with aurweb default; guide suggests changing to `8083`.
- Keycloak file touched: `/etc/keycloak/standalone.xml` (`socket-binding` line).
- aurweb config hooks:
- `[options] aur_location`
- `[sso] openid_configuration`
- Realm/client setup expectations:
- Realm name `aurweb`.
- Client type `openid-connect`, client name `aurweb`, root URL tied to aurweb location.

## Dependencies
- Running Keycloak service via systemd.
- Local network routes for aurweb and Keycloak endpoints.
- Correct OpenID discovery URL wiring in aurweb config.

## Integration Role
- Bridges external identity provider authentication into aurweb user login flows.
- Serves as baseline operator checklist for dev/test SSO enablement.

## Risks
- The guide references legacy Keycloak UI pathing (`/auth`) and standalone XML structure; version mismatches may require adaptation.
- Port/root URL mismatches can cause redirect URI and login loop failures.
- Minimal hardening guidance; not sufficient alone for production security posture.

## Study Notes
- Treat this doc as a bootstrap recipe; validate against the deployed Keycloak version and aurweb config schema before production rollout.
