# Work by others that is included

| Skill | From | Version | Licence | Changes |
|---|---|---|---|---|
| `core/skills/frontend-design` | https://github.com/anthropics/skills (`skills/frontend-design`), Anthropic | 719bc4d | Apache-2.0, see `LICENSE.txt` in its folder | None here |
| `packs/stacks/postgresql/skills/supabase-postgres` | https://github.com/supabase/agent-skills (`skills/supabase-postgres-best-practices`), Supabase | c9be0e9 | MIT, see `LICENSE` in its folder | Renamed. Its changelog, contributing guide and template were left out |
| `packs/topics/gsap/skills/gsap-*` (8 skills) | https://github.com/greensock/gsap-skills, GreenSock | aed9cfd | MIT, see `LICENSE` in each folder | A note at the top. The example for sideways scrolling was corrected and tested. One wrong plugin name corrected. Links to example projects that are not included were removed |
| `packs/topics/motion/skills/interface-motion`, `choreography`, `gestures` | https://github.com/emilkowalski/skills, Emil Kowalski | 3ee2f06 | MIT, see `LICENSE` in each folder | Renamed, shorter descriptions, a note at the top. Greeting and links to a paid course removed. The user decides on choices. Links to skills that are not included were replaced |

**GSAP itself is not included.** The library has its own free "no charge" licence, which is not an open-source licence: https://gsap.com/standard-license. Its main limit: it may not be used to build a visual animation tool that competes with its owner. Two examples load Three.js (MIT) from a public server.

When skills are copied to an AI tool, setup changes the `name:` line at the top of each `SKILL.md` by adding `omni-`. Nothing else is changed at that moment.

All other agents, skills and examples were written for Omniwright.
