# Omniwright

A ready-made team of AI agents that you add to any software project, new or old.

**Name:** "omni" means everything, a "wright" is a builder.

**Start here: [START.md](START.md)**

## What you get

- **20 agents.** One leader you talk to, and 19 helpers for planning, design, building, animation, search, checking and releasing.
- **145 skills.** 23 are always on. The others wait in 67 packs: 24 topics (animation, 3D, award-style sites, search, chat, payments and more), 36 technologies and 7 industries. The agents switch on only what your wish needs. The full list is in [SKILLS.md](SKILLS.md).
- **Working examples** of interface animation, a scroll story, a 3D scene and a showcase opening, tested in a real browser.
- **An engine** that keeps the team honest: it holds back work that waits for your answer, demands proof, saves progress and can undo.
- **Memory.** Each project remembers its own lessons. Only the owner can add lessons to the shared memory.
- **Works in** Claude Code, Cursor (now called Grok Build) and Google Antigravity.

## How it behaves

1. It asks its questions early and together, each with a suggestion.
2. It never chooses for you. No answer does not mean yes.
3. While one part waits for your answer, it works on everything else. Then it adds your answer and tests both together.
4. "Done" means tested and checked by a different agent.
5. It never releases, spends money, deletes data or pushes to a main branch unless you allowed it.

## The quickest start

1. Put this `omniwright` folder inside your project folder.
2. In the project folder run `python3 omniwright/omni.py setup` (on Windows: `python omniwright\omni.py setup`).
3. Open the project in your AI tool and say **Omniwright health check**.
4. Say what you want to build or change, for example: "Add smooth animation and a 3D product view to this site."

## The team

| Group | Agents |
|---|---|
| Lead | Orchestrator, Clarifier, Memory Keeper, Skill Scout |
| Plan | Product Planner, Architect, UI/UX Designer |
| Build | Frontend, Backend, Database, Mobile, Motion and 3D, Integrations, Search and Growth |
| Check | Verifier, Tester, Security, Compliance |
| Ship | DevOps, Documentation |

## What is in this folder

| Path | What it is |
|---|---|
| `START.md` | Step by step guides |
| `BLUEPRINT.md` | How everything works, and why |
| `omni.py`, `engine/` | The command |
| `core/` | Rules, agents, core skills, templates |
| `packs/` | Skills per technology, topic and industry |
| `SKILLS.md` | All skills, one line each |
| `memory/` | Shared lessons, approved by the owner |
| `project/` | Appears after setup: this project's plan, answers, status and lessons |
| `SKILL-REVIEW.md` | Open-source skills: which are included, which are not yet |
| `THIRD_PARTY.md` | Credits and licences |
| `tests/` | Tests for the engine |

## Status

Version 0.9.5, test version. Try it on a small project or a **copy** of an old one first. What was tested and what was not is listed in [BLUEPRINT.md](BLUEPRINT.md#14-what-is-tested).
