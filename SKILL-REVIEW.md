# Open-source skills: reviewed and not yet reviewed

Checked on 26 and 29 December 2026. The licence and version come from each repository itself.

**Rule:** a skill goes in only after every one of its files was read, its licence fits and the owner approved it. Being on this page does not mean a skill is safe or good.

## Included

| Skill | Result of the review |
|---|---|
| Anthropic `frontend-design` | Text only, no scripts. Clear advice on visual style. Our own `ui-ux-design` skill covers flows, states and accessibility |
| Supabase `supabase-postgres-best-practices` | Text only, no scripts, links only to GitHub, Supabase and PostgreSQL. Good SQL examples, but written for new tables. Our own `postgresql` skill adds the cautions for live databases and comes first |
| GSAP, 8 official skills | Text only. Correct for version 3.15, except one example and one plugin name, which were corrected and tested in a browser |
| Emil Kowalski, 3 of 17 skills | The strongest ones for daily interface work: transitions, several parts together, gestures. Read completely. Advertising and rules that take the choice away from the user were removed |

## Read, but left out

| Skill | Why |
|---|---|
| Emil Kowalski, the other 14 | Mostly smaller or for one library, and they overlap with ours. Good candidates for later. Not all of their extra files were read |
| `webgpu-claude-skill` for Three.js | The README says MIT, but there is no licence file. Our own 3D skills cover WebGPU from the official Three.js documentation |
| Claude SEO | Very large, with its own scripts, helpers and outside accounts. Our search skills follow Google's own documentation instead |
| Anthropic `webapp-testing` | Its helper script collects server output without reading it, which can freeze a talkative server, and the examples save to folders that do not exist on a normal computer |
| Addy Osmani `accessibility-engineering` | Good, but it depends on other files in its repository. Its script was not reviewed. Main points are covered by our own skills |
| `systematic-debugging` from Superpowers | Good, but it depends on other Superpowers skills. Its extra files were not reviewed. We have our own `debugging` skill |

## Not reviewed yet

Candidates for later. The code of these was **not** read.

| Area | Repository | Version seen | Licence |
|---|---|---|---|
| Workflow | https://github.com/addyosmani/agent-skills | 702dac3 | MIT |
| Workflow | https://github.com/obra/superpowers | 522986d | MIT |
| Workflow | https://github.com/mattpocock/skills | 688f28b | MIT |
| Planning | https://github.com/github/spec-kit | 571736d | MIT |
| Planning | https://github.com/bmad-code-org/BMAD-METHOD | 2047f07 | MIT |
| UI/UX | https://github.com/pbakaus/impeccable | db52426 | Apache-2.0 |
| UI/UX | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 2f9be02 | MIT |
| React | https://github.com/vercel-labs/agent-skills | 18e8440 | README says MIT, but there is no licence file. Ask before copying |
| Backend | https://github.com/wshobson/agents | 6bd8827 | MIT |
| Azure and .NET | https://github.com/microsoft/skills | a50fc3f | MIT |
| MongoDB | https://github.com/mongodb/agent-skills | 8ac2ad5 | Apache-2.0 |
| Redis | https://github.com/redis/agent-skills | 74708da | MIT |
| MySQL | https://github.com/planetscale/database-skills | c8f8149 | MIT |
| ClickHouse | https://github.com/ClickHouse/agent-skills | 2ffc335 | Apache-2.0 |
| Lists of many skills | https://github.com/VoltAgent/awesome-agent-skills | 2026-12-29 | A list only. Each skill has its own licence |
| React Native | https://github.com/expo/skills | 759923e | MIT |
| Android | https://github.com/android/skills | c3391a1 | Apache-2.0 |
| Kotlin | https://github.com/Kotlin/kotlin-agent-skills | 698af2d | Apache-2.0 |
| iOS | https://github.com/twostraws/SwiftUI-Agent-Skill | f2920b6 | MIT |
| iOS | https://github.com/AvdLee/SwiftUI-Agent-Skill | 5d05fea | MIT |
| Flutter | https://github.com/flutter/skills | 4525385 | BSD-3-Clause |
| Testing | https://github.com/petrkindlmann/qa-skills | 8dc687d | MIT |
| Security | https://github.com/trailofbits/skills | c8b8821 | CC-BY-SA-4.0: changed versions must be shared under the same licence |
| Security | https://github.com/OWASP/secure-agent-playbook | 65d4efd | CC-BY-4.0: credit needed |
| Terraform | https://github.com/hashicorp/agent-skills | 5e30fa5 | MPL-2.0: changed files stay under it |
| Monitoring | https://github.com/grafana/skills | dabe5c7 | Apache-2.0 |
| AWS | https://github.com/aws/agent-toolkit-for-aws | 554ab0a | Apache-2.0 |
| Google Cloud | https://github.com/google/skills | 89b3b35 | Apache-2.0 |
| Compliance | https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance | f6442e9 | MIT |
| Compliance | https://github.com/vaquarkhan/compliance-agent-skills | aa8935d | MIT |
| Documentation | https://github.com/TheDivic/technical-writer | e0578a6 | MIT |

## How to add one

In a project, ask the Skill Scout. It downloads the skill outside the project, runs `skill check`, reads every file and shows you the result. After your yes it is added to that project only.

For the core, the owner puts it in `core/skills/` or a pack, adds it to `THIRD_PARTY.md`, runs `python3 omni.py release` and the tests, and commits.
