# Start here

Follow the part that fits you, from top to bottom.

- [Before you start](#before-you-start)
- [A. New project](#a-new-project)
- [B. Old project](#b-old-project)
- [C. Working day to day](#c-working-day-to-day)
- [Ask for animation, 3D, search and more](#ask-for-animation-3d-search-and-more)
- [D. Stopped by a limit, sleep or crash](#d-stopped-by-a-limit-sleep-or-crash)
- [E. Undo](#e-undo)
- [F. Working with other developers](#f-working-with-other-developers)
- [G. Update or remove](#g-update-or-remove)
- [H. For the owner of the core repository](#h-for-the-owner-of-the-core-repository)
- [I. Problems and answers](#i-problems-and-answers)

## Before you start

You need three things. Open a terminal and check the first two:

| Need | Check | If it is missing |
|---|---|---|
| Git | `git --version` | https://git-scm.com |
| Python 3.8 or newer | `python3 --version` (Windows: `python --version`) | https://www.python.org. On Windows tick "Add python.exe to PATH" |
| One AI tool | Claude Code, Cursor (Grok Build) or Antigravity | |

Nothing else has to be installed.

> **Windows:** wherever this page says `python3`, type `python`.

**First time?** Practise on a small project or on a copy of an old one, not on something live.

## A. New project

**1. Make a project folder** and go into it.

```
mkdir my-app
cd my-app
```

**2. Put the `omniwright` folder inside it.** Copy it from the zip, or download it with git:

```
git clone <address of the Omniwright repository> omniwright
```

It should look like this:

```
my-app/
  omniwright/
    omni.py
    START.md
    ...
```

**3. Run setup** in `my-app`, not inside `omniwright`:

```
python3 omniwright/omni.py setup
```

It asks a few things. New or old project: choose **new**. Who may see the Omniwright files: **team** keeps the plan and notes in your project's git. **me** keeps them only on this computer.

If you used `git clone`, it also asks whether this is a copy for your project. Say **yes**. The link to the core repository is then removed.

Setup ends with a health check. If a line says PROBLEM, do what it says and run setup again.

**4. Open the project folder in your AI tool.** Open `my-app`, not `omniwright`. If the tool was already open, close and reopen it. If it asks whether you trust this folder, say yes, or the safety checks stay off.

**5. Say:**

> Omniwright health check

It should report no problems, 19 helper agents and the skills.

**6. Say what you want**, in your own words. For example:

> I want an app where people in my town can book a plumber. Customers use a phone, plumbers use a website.

**7. Answer the questions.** They come together, each with a suggestion. You can:

- answer one by one
- say **go** to accept the suggestions you were shown
- skip some. Skipped questions stay open, and only the work that needs them waits

**8. Read the plan and approve it.** Nothing is built before you say yes. Ask for changes until it is right.

**9. Keep the laptop awake and plugged in.** If it sleeps, the agents stop.

**10. Let them work.** You get short updates. When you come back, look at "Waiting for you" first.

## B. Old project

This also fits when you are new to a project that is already running.

**1. Get permission.** For company or client code, first ask whether AI tools may be used on it. The agents will not start before you confirm this.

**2. Work on a copy the first time.** Copy the project folder, or clone it again. Make sure its settings do not point to a live database.

**3. Save your open work.** `git status` should show nothing important. Commit or put it aside.

**4. Put the `omniwright` folder inside the project folder.** Copy only that one folder. Do not copy its contents into the project, and never copy a `.git` folder over the project's own.

```
old-app/
  src/
  package.json
  omniwright/     <- only this is new
```

**5. Run setup** in the project folder:

```
python3 omniwright/omni.py setup
```

Choose **old**. Choose **me** if your team did not agree to these files. It also asks whether AI tools may read this code: answer truthfully. With **me**, git does not see any Omniwright file and no project file is changed.

If the project has no git, setup stops, because nothing could be undone. To create git there, run it again with `--init-git`.

**6. Look at the result.** Setup shows which packs fit. "Also found" are topics like animation or payments that your project uses. They are switched on when that part is worked on. "Kept off" means your version is older than the pack, so the agents will follow the official guide for your version.

**7. Open the project in your AI tool** and say **Omniwright health check**.

**8. Say:**

> Study this project first. Do not change anything.

The agents read the code, write a map of the project, run the existing tests and write down what is already broken.

**9. Read the map** in `omniwright/project/map.md`. Correct what is wrong and answer the questions. As a new developer this is also a good introduction for you.

**10. Start with something small.** For example:

> Fix the wrong total on the invoice page.

They make a separate branch, add tests where they are missing, make the smallest change and compare with the first test run.

**11. Look at the change** before you merge it: `git diff main`

## C. Working day to day

| You want | Say or run |
|---|---|
| See where things stand | "Status", or `python3 omniwright/omni.py status` |
| See open questions | "What do you need from me?" |
| Change your mind | Just say it. The agents show which finished work is affected |
| Add a feature | Describe it. Questions, plan and approval come again, smaller this time |
| Correct the agents | Say what was wrong. It is saved as a lesson |
| Allow a release | "You may release version 1.2 to production." It counts for that release |
| Give a password or key | **Never in the chat.** Put it in your `.env` file or secret manager, and tell the agent only its name |

The same information is always in files: `omniwright/project/people/<you>/status.md`, `spec.md`, `decisions.md` and `details.md` (small choices the agents made).

**Pop-ups.** In Claude Code, setup approves common safe commands. In Cursor and Antigravity you approve them the first time, in the tool. Risky commands always ask. Do not switch off a tool's safety to avoid pop-ups.

## Ask for animation, 3D, search and more

This works in new projects and in old ones, whatever they are built with. In an old project do part B first, so the agents know the code.

**1. Say the wish in your own words.** The agents look which extra skills fit and switch them on. You do not have to know their names.

| You want | Say something like |
|---|---|
| Simple movement | "Make menus, pop-ups and buttons open and close smoothly." |
| Scroll animation | "Tell the story of our product while people scroll." |
| 3D | "Show our product in 3D, people can turn it." |
| Award-style site | "Rebuild the home page as a showcase, in the class of award-winning sites. First show me three ideas." |
| A check of what is there | "Check all animations: smooth on phones, reduced motion, keyboard." |
| Being found | "Look at SEO and AI answers for this site. First only a report." |
| Product features | "Add chat with notifications." "Add booking with reminders." "Add login with passkeys." |
| Server side | "Prepare this for 10 times more users. First measure." |

**2. Choose the level of movement** when asked:

- **Calm:** short and quiet. For shops, banking, health, daily tools
- **Rich:** clearly animated, one or two special moments. For most company sites
- **Showcase:** the page itself is the experience, often with 3D. It takes much more work and loads more

You can mix them: a showcase home page and a calm checkout.

**3. For showcase work, choose the idea first.** You get two or three ideas, then a plan of the scenes, then a rough grey version, and only then the final look. Bring your logo, texts, pictures and, if you have them, 3D models (`.glb`). Agents can build simple shapes from code, not detailed models of real products.

**4. Look at it on your own phone.** Agents can not feel whether it is smooth on a real device.

Want to see what is possible? Open these files in your browser (the 3D ones need internet):

- `packs/topics/motion/skills/motion/examples/interface.html`
- `packs/topics/motion/skills/motion/examples/scroll.html`
- `packs/topics/three-d/skills/three-scene/examples/scene.html`
- `packs/topics/showcase/skills/showcase-build/examples/opening.html`

See or change packs yourself: `python3 omniwright/omni.py packs list`, then `packs add three-d` or `packs remove three-d`.

## D. Stopped by a limit, sleep or crash

Nothing is lost. Progress is saved during each task.

1. Wait until your limit is renewed, or reopen the tool.
2. Say **continue**.
3. The Orchestrator reads its notes, compares them with the real files and goes on.

**Changing tools:** stop in the first one, open the same folder in the other and say **continue**. Never let two tools work on the same project at the same time.

## E. Undo

Each task saves a restore point before it starts.

```
python3 omniwright/omni.py undo --list
python3 omniwright/omni.py undo T-003
```

`undo T-003` puts back only the files of that task. Work by other agents stays. To put back everything: `undo P-004 --all-files`. An undo can itself be undone: the command shows how.

**Not covered:** databases, files that git ignores, password files, and commits you already made (use `git revert`).

## F. Working with other developers

- **me:** only you see Omniwright. Good for a team that does not use it.
- **team:** the `omniwright` folder is committed. Each developer runs setup once on their own computer. Everyone has separate progress notes, and shares the plan, decisions and lessons.

Change it any time: `python3 omniwright/omni.py setup --sharing team` (or `me`).

## G. Update or remove

**Update:** download the new version to another place, then:

```
python3 omniwright/omni.py update --from ../new/omniwright
```

Your plan, answers, notes, lessons and own changes stay. The old version is kept in `omniwright/project/backup-...`.

**Remove**, for example before giving the code to a client:

```
python3 omniwright/omni.py remove
```

This takes out everything setup added. Your own code is not changed. Then delete the `omniwright` folder, or add `--delete-folder` to do it at once. That also deletes the notes and lessons.

**Your own changes** to an agent or skill: copy it from `omniwright/core/` to `omniwright/project/overrides/agents/` or `overrides/skills/`, change it there, and run `python3 omniwright/omni.py build`. Changes inside `core/` are lost with the next update.

## H. For the owner of the core repository

**Put it on GitHub, the first time.** Unzip it somewhere that is **not** inside a project. Make an empty **private** repository on GitHub called `omniwright`, then:

```
cd omniwright
git init -b main
git add .
git commit -m "Omniwright 0.9.5"
git remote add origin <address of your repository>
git push -u origin main
```

**Never run setup in the core repository.** Use a copy in each project. If you try it by mistake, it asks first, and "no" changes nothing.

**Your projects can not change the core.** When a cloned copy is set up, its link to the core is removed.

**Add a lesson from a project:**

1. In the project, look in `omniwright/project/proposals/`. Read each file.
2. In the core repository run: `python3 omni.py lesson accept "<path of that file>"`
3. Run the tests: `python3 tests/test_omniwright.py`
4. Raise the number in `VERSION`, add a line to `CHANGELOG.md`, run `python3 omni.py release`, then commit and push.

**Going public later:** make a **new** repository from a clean copy, because the history of the private one would become visible. Follow the checklist in [BLUEPRINT.md](BLUEPRINT.md#15-what-comes-next). Choose a licence first, see `LICENSE.md`.

## I. Problems and answers

| Problem | What to do |
|---|---|
| `python3` not found | Try `python` or `py`. If none works, install Python and open a new terminal |
| "Not a project folder" | The `omniwright` folder is in Downloads, on the Desktop or in your home folder. Move it into your project |
| "Is this your core repository?" | You are in the core, or in a clone with changes. Use a fresh copy, or `setup --project <path>` |
| Agents or skills are missing in the tool | Close the tool fully, open the **project** folder, trust it. Then run `doctor` and `build` |
| "AI tools may read this code" | Get permission, then run `python3 omniwright/omni.py set ai-allowed yes` |
| "The user has not approved the plan yet" | Read the plan and say yes, or say what to change |
| "Everything left needs an answer" | Answer the questions under "Waiting for you" |
| A task is parked | It failed three times. Read the note in the status, help or decide, then say "try it again" |
| "Looks like a password" when committing | Take the value out and use an environment setting. If it was ever pushed, replace the key |
| A command is blocked | Read the reason. If you really want it, run it yourself in your own terminal |
| "Many skills are on" | Say "turn off packs we do not need now", or use `packs remove` |
| An agent does not know a new skill | Close and reopen the tool. New skills and packs are read at the start |
| It asks too much | Say "you decide about X" for that topic. It is recorded for that topic only |
| It built something you did not choose | Say so. It is undone or changed, and saved as a lesson |
| The notes and the code disagree | Say "compare the notes with the code and correct them" |
| Too slow or expensive | Say "small task, use the smallest team", and turn off packs you do not need |
| Strange behaviour after changing files in `core/` | `doctor` lists them. Run an update from a fresh copy |

Still stuck? Run `python3 omniwright/omni.py doctor` and give its answer to the agent.
