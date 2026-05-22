# Research: `models/authentication.py`

## Purpose
Models authentication-related installer state: root password presence, user list linkage, and optional U2F login mode.

## Important symbols/config
- `U2FLoginMethod` enum (`Passwordless`, `SecondFactor`) with translated display labels.
- `U2FLoginConfiguration` serializes method and `passwordless_sudo` toggle.
- `AuthenticationConfiguration` (`SubConfig`) stores `root_enc_password`, `users`, and `u2f_config`.
- Helpers: `has_superuser()`, `has_regular_user()`.

## Dependencies
- `Password` and `User` from `models.users`.
- `SubConfig` abstraction and `tr(...)` translations.

## Integration role
- Acts as typed container for auth wizard output and serialized config state.
- Supplies summary lines used in final configuration previews.

## Risks
- `parse_arg` only sets root encrypted password/U2F; user loading appears delegated elsewhere, so partial config assembly order matters.
- U2F parse returns `None` when method missing, silently ignoring incomplete objects.

## Study notes
- U2F and user/root password concerns are co-located but partially populated by different pipelines.
- Review calling code to confirm where `users` are injected.
