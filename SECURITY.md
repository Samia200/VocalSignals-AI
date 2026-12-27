# Security policy

## Reporting a vulnerability

Please do not publish exploitable details in a public issue. Use GitHub's **Report a vulnerability** option in the repository's Security tab to contact the maintainers privately.

## Current dependency advisory

The current dependency audit reports [GHSA-rr9w-vmjp-9cg9](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) / CVE-2026-137940 in Pillow. The advisory lists Pillow versions through 13.0.0 as affected and does not list a patched release. Pillow is currently a transitive plotting dependency; this project does not load untrusted images or use Pillow's affected `ImageMath` operations. This reduces exposure but does not remove the dependency vulnerability. Upgrade when the upstream project publishes a patched release.

The CI audit suppresses only this specific, currently unpatched advisory so other dependency advisories still fail the check. Remove that exception as soon as a fixed Pillow release is available.