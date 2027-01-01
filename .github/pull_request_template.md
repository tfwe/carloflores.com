## Summary

-

## Cross-Profile Drift Checklist

- [ ] Updated `profile.json` and `public/index.html` together for any role, cert, or project change
- [ ] Ran `python3 scripts/check_profile.py` locally (CI also verifies HTML parity, excluded slugs, and cert expiry)
- [ ] Mirrored career, certification, or featured-project changes to LinkedIn (`https://www.linkedin.com/in/carlo-flores/`) if applicable (GitHub `tfwe/tfwe` README syncs automatically from `profile.json` on merge to `main` once `PROFILE_SYNC_TOKEN` is configured)
