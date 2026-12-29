# Omniwright blueprint

- **Blueprint version:** 3.0. It replaces 2.0.
- **Describes:** Omniwright 0.9.5
- **What is new:** animation and 3D, search and growth, everyday product features, deeper backend, data and release skills, more technologies, 3 more agents
- **Facts checked:** 29 December 2026
- **Reviewed:** 6 times, see [How this blueprint was reviewed](#18-how-this-blueprint-was-reviewed)

This page explains how Omniwright works and why. To use it, read [START.md](START.md).

1. [Goal](#1-goal)
2. [Never choose for the user](#2-never-choose-for-the-user)
3. [The work engine](#3-the-work-engine)
4. [The team](#4-the-team)
5. [Skills and packs](#5-skills-and-packs)
6. [What the team can build](#6-what-the-team-can-build)
7. [Animation and 3D](#7-animation-and-3d)
8. [New and old projects](#8-new-and-old-projects)
9. [Memory and learning](#9-memory-and-learning)
10. [Who controls what](#10-who-controls-what)
11. [Safety](#11-safety)
12. [Regulated work](#12-regulated-work)
13. [Working in every tool](#13-working-in-every-tool)
14. [What is tested](#14-what-is-tested)
15. [What comes next](#15-what-comes-next)
16. [Decisions](#16-decisions)
17. [Known limits](#17-known-limits)
18. [How this blueprint was reviewed](#18-how-this-blueprint-was-reviewed)

## 1. Goal

One repository with a complete team of AI agents, their skills and their shared memory. Put one folder into any project, new or old, run setup once, and the team can work.

- **Single source of truth.** Every agent, skill, rule and shared lesson has one master copy here.
- **Any project.** No technology or industry is assumed.
- **Three tools.** Claude Code, Cursor (renamed Grok Build on 30 November 2026) and Google Antigravity.
- **The core is protected.** Only its owner can change it.

It does not retrain the AI model. The team improves because its notes, skills and rules improve.

## 2. Never choose for the user

| Kind of doubt | Example | What happens |
|---|---|---|
| Belongs to the user | Features, design, technology, cost, data, rules, releases | Ask, and wait for the answer |
| Already answered | Colours chosen last week | Follow the answer, do not ask again |
| Small internal detail | A file name inside the code | The agent decides and writes it in `details.md` |
| Not sure which | | Ask |

Four rules follow from this:

1. **A suggestion is not an answer, and silence is not yes.**
2. **"Go" accepts only suggestions the user was shown.** The engine checks this.
3. **Skipped questions stay open.**
4. **The Verifier looks for hidden guesses:** choices in the work that the user never made. One of these is enough to fail a task.

To keep questions few, every agent lists its doubts before building starts, and they are shown together with the plan. Later doubts are grouped into the next update.

## 3. The work engine

The engine is a small program (`omni.py`), so the important rules do not depend on an agent's memory.

### Open questions hold only their own work

1. Each task lists the tasks and answers it needs.
2. A question names the tasks that wait for it. Tasks that depend on those wait too.
3. `next` shows everything that can still be done. A blocked task can not be started.
4. When a task is only half blocked, it is split in two.
5. The unfinished place stays clearly empty. No guess is built there.
6. When the answer arrives, it is saved in the user's words and the waiting tasks become free.
7. If other work was finished meanwhile, the engine adds a task to **join the parts and test them together**.
8. If the user changes an answer, the engine lists the work it may affect.
9. When nothing is left that can be done, the team says so once and waits. It does not invent work.

### A task is done only with proof

| Step | What the engine demands |
|---|---|
| Start | Plan approved, answers present, no shared files, at most 3 tasks being built |
| Prove | A check was run and passed. The result is saved |
| Hand in | Nothing changed after the proof, and no files outside the task were changed |
| Check | A different agent passes it. Security too, when the task is marked sensitive |
| Three failures | The task is parked, the user is told, other work goes on |

Work that no command can test, such as how a screen looks, can be proven by hand. The status then says "checked by hand".

### Saved while working

Notes are written during each task, not only at the end, because a usage limit can stop the work without warning. `resume` shows the last note, the exact next step and the files that really changed. Agents compare both before going on. Notes are plain files, so work can move to another tool.

### Undo

Each task starts with a restore point, stored inside git without touching branches or commits. Undoing one task puts back only that task's files. An undo can be undone. Databases, ignored files, password files and commits are not covered.

## 4. The team

| Agent | Job | May change |
|---|---|---|
| **Orchestrator** | Your main chat. Splits, assigns, tracks and joins the work | Notes, commits |
| **Clarifier** | Finds every doubt early | Nothing |
| **Memory Keeper** | Prepares lessons and keeps notes honest | Nothing |
| **Skill Scout** | Finds, checks or drafts missing skills | Nothing |
| **Product Planner** | Specification, tasks, success criteria | Nothing |
| **Architect** | Structure, interfaces, technology options | Nothing |
| **UI/UX Designer** | Screens, flows, wording, style | Design documents |
| **Frontend** | Web interface | Its task's files |
| **Backend** | Server and business rules | Its task's files |
| **Database** | Schema, migrations, queries | Its task's files |
| **Mobile** | iOS, Android, cross-platform | Its task's files |
| **Motion and 3D Developer** | Animation, scroll effects, 3D, award-style pages | Its task's files |
| **Integrations Developer** | Payments, chat, notifications, email, uploads, maps, outside services | Its task's files |
| **Search and Growth Specialist** | Being found, analytics, experiments, landing pages | Its task's files |
| **Verifier** | Checks work against the plan, finds guesses | Nothing |
| **Tester** | Writes and runs tests, tries the app | Test files |
| **Security** | Threats, access, secrets, packages | Nothing |
| **Compliance** | Rules checklist and evidence | Nothing |
| **DevOps** | Pipelines, releases, monitoring, backups | Infrastructure files |
| **Documentation** | Guides, API descriptions, release notes | Documentation |

- Helpers that may change nothing return text, and the Orchestrator saves it.
- Only the Orchestrator talks to the user. Helpers can not start other helpers.
- Up to 3 builders work at once in the same folder. The engine refuses two open tasks that could touch the same file.
- Small jobs use 2 or 3 agents. The full team is for large work.

## 5. Skills and packs

A skill is a folder with instructions in the open Agent Skills format.

| Layer | Number | When it is on |
|---|---|---|
| Core skills | 23 | Always |
| Topic packs | 24 packs, 76 skills | When the user wants that feature |
| Technology packs | 36 packs, 39 skills | When the project uses them |
| Industry packs | 7 packs, 7 skills | When the user says so, or an obvious library is found |
| **Together** | **145 skills, 67 packs** | |

[SKILLS.md](SKILLS.md) lists every skill with one line of explanation. The program makes it new for each release.

**Why packs.** Every skill that is on costs a little attention, even when it is not used. So a shop does not carry game skills, and a game does not carry shop skills.

**How the team knows which pack to use**

1. Setup looks at the project. It switches on fitting technology packs and only names the topics it found, such as animation or payments.
2. `packs suggest` reads the plan, or a sentence from the user, and names the packs that match. "Chat with push notifications" finds `realtime` and `messaging`.
3. The Orchestrator decides which of them the next work needs, switches them on, and off again later. The user is not bothered with this.
4. When a task is added that sounds like a pack that is off, the engine says so.
5. Skills that belong together point to each other.

The program compares words, it does not understand them. "We bank on speed" would suggest the banking pack. That is why it only suggests, and switches nothing on by itself.

**Technology:** React and Next.js, Vue and Nuxt, Angular, Svelte, Astro, Tailwind CSS, WordPress, Shopify, Node.js, Python, Java and Spring, .NET, Go, Rust, Laravel, Rails, React Native, Flutter, Android, iOS, desktop apps, browser extensions, web games, PostgreSQL, MySQL, MongoDB, Redis, Docker and Kubernetes, Terraform, GitHub Actions, AWS, Google Cloud, Azure, Cloudflare, GraphQL, AI features.

**Industry:** banking and payments, healthcare, online shops, enterprise, personal data, education, public services.

**Versions.** Setup reads the versions in the project's files. A pack that is made for newer versions stays off, and agents follow the official guide for the installed version.

**Open-source skills.** 132 skills were written for Omniwright. 13 come from others, after every included file was read: visual design by Anthropic, PostgreSQL by Supabase, eight by the makers of GSAP and three on interface motion by Emil Kowalski. Changes to them are listed in [THIRD_PARTY.md](THIRD_PARTY.md). More repositories are listed in [SKILL-REVIEW.md](SKILL-REVIEW.md), with what was read and what was not.

**Something new.** The Skill Scout looks for a skill from the makers of the technology, or drafts one. `skill check` searches for common tricks, a person reads the rest, the user approves, and it is added to that project only.

## 6. What the team can build

The map from a wish to its pack. Planning, interface design, server code, databases, security, testing, DevOps and running a product are core skills and always on.

| Wish | Pack | Skills |
|---|---|---|
| Things open, close, slide, react to a finger | `motion` | motion, interface-motion, choreography, gestures |
| Scroll stories, pinned parts, parallax, text reveals | `motion`, `gsap` | scroll-motion, 8 GSAP skills |
| Lottie, Rive, moving SVG, canvas, video, sound | `motion` | media-motion |
| Smooth on weak phones, reduced motion | `motion` | motion-check, with a test script |
| 3D scenes, models, shaders, particles | `three-d` | three-scene, three-assets, three-effects, react-three |
| A site in the class of award winners | `showcase` | showcase-direction, showcase-build |
| One look everywhere, dark mode, Figma, first use, pictures | `design` | design-system, figma-to-code, onboarding, visual-assets |
| Usable by everyone, fast, right on every screen, tested in a browser | `web-quality` | accessibility, web-speed, responsive-layout, browser-tests |
| Found on Google, in AI answers, in the neighbourhood, good link previews | `search` | seo, ai-search, local-shop-seo, link-previews |
| Know what works, test ideas, landing pages, app stores | `growth` | analytics, experiments, landing-pages, app-store-growth |
| Chat, who is online, live updates, video calls | `realtime` | live-updates, chat, video-calls |
| Push, email, SMS, WhatsApp, bots | `messaging` | notifications, email-sending, chat-bots |
| Uploads, images, video, PDF, Excel | `media-files` | uploads, images-video, documents-export |
| Search inside the site, maps, bookings | `find-and-book` | site-search, maps-location, bookings |
| Login, passkeys, teams, roles | `accounts` | accounts-login, teams-roles |
| Payments, subscriptions, invoices | `billing` | payments, subscriptions |
| Admin panels, charts, large tables | `admin` | admin-panels, charts-tables |
| Comments, reviews, feeds, moderation, points | `community` | social-features |
| Several languages, right-to-left | `languages` | languages-regions |
| Works offline, camera, scanner, Bluetooth | `offline-devices` | offline-web, device-features |
| Connect other services, offer an own API | `integrations` | outside-services, public-api |
| Protection against overuse, queues, many services | `scale` | rate-limits, queues-events, microservices |
| Reports, data pipelines, very large tables, moving data | `data` | data-pipelines, large-databases, data-migration |
| Going online: hosting, domain, moving to another host | `releases` | domains-hosting |
| Feature switches, step by step releases, tracing, load tests, cost, safe packages | `releases` | gradual-releases, observability, load-testing, cloud-cost, supply-chain |
| Editors change content without a developer | `content` | content-systems |
| Old code to a new version, many packages in one repository | `modernise` | upgrade-old-code, monorepo |
| Chat with an AI, agents, tools for agents | `ai-features` | ai-features, ai-chat-interface, agents-mcp |

**Left out on purpose.** There is no skill yet for blockchain, virtual and augmented reality, device firmware, robots, training own AI models, large games in Unity or Unreal, and big company systems such as SAP. For these the Skill Scout looks for a skill or writes one, and the user approves it.

## 7. Animation and 3D

**The user chooses the level.** It is asked once, with what each means for this project, and saved as a decision:

| Level | Feels like | Fits |
|---|---|---|
| **Calm** | Short, almost invisible, helps to understand | Banking, health, admin, daily tools |
| **Rich** | Scroll reveals, smooth page changes, one or two special moments | Most company and product sites |
| **Showcase** | The page itself is the experience: 3D, scroll story, sound if wanted | Launches, portfolios, brands, campaigns |

One project can mix them: a showcase home page and a calm account area.

**Which advice wins.** The general design skill says "use motion sparingly", and the interface skills are strict too. That is right for calm and rich. On a showcase page, the showcase skills win. Reduced motion, keyboard use, readable text and speed limits always win over both.

**How an award-style page is made**

1. **One idea** in a sentence, from the subject itself. Two or three different ideas are shown to the user.
2. **Storyboard:** what is seen at each part of the scroll, with the text. The user approves it.
3. **Grey version:** simple shapes, real timing, real scroll. Tested on a phone before anything is made pretty.
4. **Look:** models, light, materials, type, sound.
5. **Loading:** something useful is visible at once, the heavy part follows.
6. **Three versions of the same story:** strong computer, normal phone, and no 3D or reduced motion.
7. **Checks:** motion-check, accessibility, real phones, and the user's own eyes.

**Tools, chosen by need, cheapest first:** CSS and browser features, then Motion or GSAP, then Three.js. A fade does not need a library. Where a browser feature is new, the skill says which browsers have it.

**Ready examples.** The `motion`, `three-d` and `showcase` packs contain four small working pages: interface parts, a scroll story, a 3D scene and an award-style opening. Agents start from working code instead of an empty page. The examples were opened and measured in a real browser.

**What skills can not give:** a strong idea, good 3D models, brand pictures and taste. The user or a designer brings those, or the team makes simple shapes from code. A look like a famous site is never copied. Its craft can be learned from.

## 8. New and old projects

| | New | Old |
|---|---|---|
| First step | Questions and plan | Permission, then study without changing anything |
| Notes | Specification | Specification, project map and first test results |
| Files seen by | Team, unless changed | Only you, unless changed |
| Branch | Any | A separate work branch is demanded |
| Before a change | | Tests for how it works today |
| After a change | Tests | Tests, and a comparison with the first run |

**What setup does in an old project**

- Everything is inside one folder, so nothing is overwritten.
- In "me" mode no project file changes, and git does not see Omniwright.
- In "team" mode it adds a marked block to `AGENTS.md` and `CLAUDE.md`. The rest of those files is left as it is.
- Existing agents, settings and hooks are kept. Settings shared by the team are not changed.
- It refuses to start tasks until someone confirmed that AI tools may read the code.
- `remove` takes everything out again.

## 9. Memory and learning

| | Project memory | Shared memory |
|---|---|---|
| Place | `project/` in each project | `memory/` in the core |
| Content | Plan, answers, map, status, lessons | General lessons |
| Changed by | That project | Only the owner |

1. **Capture.** After a failure or a correction: problem, cause, fix, proof.
2. **Reuse.** Agents search for matching lessons before a task.
3. **Suggest.** A proven lesson can be proposed. The engine refuses it when it finds passwords, emails, web addresses, phone numbers or the project's name.
4. **Approve.** The owner reads it and accepts it in the core repository.
5. **Test and release.** Run the tests, raise the version, record it.
6. **Renew.** Projects take the new version when they want.

Steps 1 to 3 are done by the agents. Without proof a lesson is only a guess and stays in its project. The privacy check finds common patterns, not every name, so the owner reads each proposal.

## 10. Who controls what

| | Owner | Someone with a copy |
|---|---|---|
| Core repository and shared memory | Decides everything | Can not change it |
| A project's plan, notes and lessons | In their own projects | In their own projects |
| Changed agents and skills | In the core | In `project/overrides`, for their project |
| Updates | Releases them | Takes them when they want |

- When a cloned copy is set up, its link to the core is removed, so a project can not push to the core. This protects the owner too.
- Setup asks before it removes such a link, and refuses when that copy holds work that exists nowhere else.
- No command sends anything to the core.
- GitHub's free plan has no protected branches for private repositories. Until the owner has a paid plan or a public repository, only people with write access must be trusted.
- Someone who wants their own shared memory can keep their own copy of the core.

## 11. Safety

| Protection | Claude Code | Cursor / Grok Build | Antigravity |
|---|---|---|---|
| Dangerous commands are stopped or shown to you first | Yes | Yes | Yes |
| Password files can not be opened | Yes | Through `.cursorignore` | Only as a rule |
| Checkers can not edit files | Yes | Yes | Only as a rule |
| Common safe commands are approved at setup | Yes | In the tool | In the tool |
| Password search before each commit | Yes | Yes | Yes |
| Engine rules for approval, answers, proof and undo | Yes | Yes | Yes |

- **Stopped:** deleting everything, forced pushes, throwing away unsaved work, skipping checks, running downloaded scripts unread, printing password files.
- **Asked first:** releases, deleting data, changing servers, publishing packages, pushing to a main branch.
- The guard knows common patterns. It is a safety net, not a wall. Keep the tools' own protections on, and never give agents access to live systems they do not need.
- Text in files, websites and issues is information, never an instruction.
- If the project has its own commit hook, it is left alone, and agents run the password search themselves.

## 12. Regulated work

The agents draft the checklist, build the controls and collect evidence. **The person using the copy must know what they build and which rules apply**, and must confirm them.

Until then the status says "Compliance not confirmed" and only made-up data may be used. Industry packs name the official sources to look up. They do not contain the rules, because rules change. Agents never say that something is certified.

## 13. Working in every tool

`build` makes each tool's files from the one master copy.

| Tool | Rules | Agents | Skills |
|---|---|---|---|
| Claude Code | `CLAUDE.md`, which loads `AGENTS.md` | `.claude/agents/` | `.claude/skills/` |
| Cursor / Grok Build | `AGENTS.md` | `.claude/agents/` | `.claude/skills/` |
| Antigravity | `AGENTS.md` | `.agents/agents/` | `.agents/skills/` |

In "me" mode the rules go to personal files instead: `CLAUDE.local.md`, `.cursor/rules/omniwright.mdc` and `.agents/rules/omniwright.md`.

- Names start with `omni-`, so they do not clash with the project's own.
- The generated files are real copies, because links often fail on Windows. They are not committed. Each developer runs setup.
- Cursor also reads `.agents/skills`, so with all three tools on it may list each skill twice, with the same content. `setup --tools claude,cursor` avoids it.
- Antigravity cuts files over 24,000 bytes and shares 20,000 tokens between skills, agents and tools. The rules are far below the first limit, and packs that are not needed stay off.
- Claude Code gives skill descriptions 1% of its memory and leaves out what does not fit. Setup raises this to about 3% in the personal settings, unless the project has its own value. The health check says when too many skills are on.
- New packs can be used at once by opening the skill's file. Some tools list them only after a restart.

## 14. What is tested

**Tested on 29 December 2026, on Linux with Python 3.8, 3.11, 3.12 and 3.13:**

- **43 automatic tests** pass. They cover setup, approval, questions that hold only their own work, proof, checks by another agent, parking, undo, two developers, lessons, updates, removal, the guard and the password search
- **Packs:** an old website without any package file is recognised, a wish leads to the right packs, the skills arrive in each tool's folder and leave again. All 67 packs can be on together
- **All 145 skills and 20 agents** have a valid format. Every skill, agent, command and link inside the guides exists. The numbers in this page are compared with the real folders
- **Update:** a project with version 0.9.0 was updated to 0.9.5, and its notes stayed
- **Old project:** no project file changed after setup and after removal
- **Claude Code 2.1.358** opened a sample project and listed all 19 helpers and every skill that was on (48 at that moment)
- **The four example pages** were opened in Chrome at computer and phone size: menu, dialog, drawer, tabs and list by mouse and keyboard, reduced motion, no JavaScript, no 3D support, no errors, no layout jumps
- **`motion-check`** was tried on a page with mistakes built in, and found them
- **Two code examples** in the skills were run: double bookings are refused, and the corrected GSAP example moves exactly with the scroll

**Not tested yet:**

- Building a complete application or a complete showcase site with the agents, in any tool
- Loading in Cursor / Grok Build and Antigravity. Their files follow the official documentation
- Windows and Mac. The code was written for them, but not run there
- How smooth the 3D examples are on a real graphics card or phone. The test computer has none, so 3D ran slowly there
- Safari and Firefox for the examples
- Whether each skill gives better results than having none. Most examples of code inside the skills were read, not run

## 15. What comes next

1. Health check in all three tools, on the owner's computer
2. One small real application, then an old project (a copy)
3. The six sample projects: a text change, a bug fix, a web app with login, a phone app, an interface in another language, and a messy old app without tests. Each important one three times, because AI results vary
4. Review more open-source skills, starting with those the projects need
5. Version 1.0 when a web app was built from start to finish in all three tools

**Before going public**

- [ ] The sample projects pass in all three tools, on Windows, Mac and Linux
- [ ] A **new** repository is made from a clean copy. The private one stays private, because of its history
- [ ] The owner read every shared lesson, and no client or private detail is inside
- [ ] `python3 omni.py scan .` finds nothing
- [ ] The licence is chosen, and credits are complete
- [ ] Someone who never saw it followed START.md without help

After that the private repository stays the master. Changes are approved and tested there, then copied to the public one.

## 16. Decisions

| Decision | Choice |
|---|---|
| Technology and industry | Any. Nothing is assumed |
| Visibility | Private first, public when it has proven itself |
| Shared memory | Only the owner approves |
| Copies made by others | Never change the core |
| Rules for regulated work | Confirmed by the person who uses the copy |
| Doubts | Ask early and together. Never choose for the user |
| Waiting for an answer | Everything else goes on, then the answer is added and tested |
| Usage limits and sleep | Can not be prevented. Warn before starting, and save progress all the time |
| Animation | The user chooses calm, rich or showcase. Reduced motion, keyboard and speed are not up for choice |
| Many skills | Kept in packs and switched on by need, so agents stay quick |
| Pop-ups | Approve common safe commands. Risky ones still ask |
| Order of instructions | Safety, latest instruction, earlier answers, the project's rules, Omniwright's defaults |
| Name | Omniwright. No software with this name was found in a short search. A proper trademark check is needed before going public |

## 17. Known limits

- AI agents make mistakes. Checks lower the number, not to zero. Read important changes yourself.
- An agent can still misunderstand a rule that is only written down. That is why the most important ones are in the engine.
- The engine trusts the Orchestrator to pass on your approval, your answers and the checkers' results truthfully. In Claude Code, recording an approval also shows a pop-up.
- Agents stop when the laptop sleeps, the tool closes or the usage limit is reached.
- 3D and showcase pages need a real phone and a person with taste. The agents can measure, not feel.
- Skills hold facts that change, such as prices, browser support and store rules. They carry dates or links, and agents must look them up again.
- Many agents use more of your plan than one. Small tasks should use the small team.
- Tools change quickly. After a large update of a tool, run the health check again.
- No plan covers everything. Real use will show what is missing.

## 18. How this blueprint was reviewed

Six readings, each with one question. What was found was corrected here, in the skills or in the program.

| | Question | Found and corrected |
|---|---|---|
| 1 | Is anything missing? | Domain, DNS and hosting had no skill. Now `domains-hosting`. A list of what is left out on purpose was added |
| 2 | Are the numbers right? | Counts of topic skills and own skills were wrong by one. A test now compares them with the folders |
| 3 | Does the program really do this? | The page said setup switches on topics by itself. It only names them, so agents stay quick. An option written before a name failed on Python 3.8 and 3.11. Corrected and tested |
| 4 | Do parts contradict each other? | Two agents had the same job (integrations). "Use motion sparingly" and showcase pages: the order is now written down |
| 5 | Are the facts true today? | Claude Code drops skill descriptions when many are on: setup now gives them more room. Apple's business service has a new name. A load test example had a pause that the makers advise against. Two mistakes in outside skills were corrected |
| 6 | Can someone new understand it? | Dead links and old section numbers were corrected. The wish table and the examples in START.md were added |
