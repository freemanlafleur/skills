# Skills for T3 Code

Take a change from an idea to a human merge decision. Pick one workflow, or combine them when a task needs more than one.

> Use Crew to fix the draft-reset bug. Record the failing and fixed interactions with synthetic data. Get a Second Opinion on the final diff. Open a PR and take it to Full Stop.

For a smaller task, “fix this and open a PR” is enough for PR Evidence to apply. It asks for proof appropriate to the change. You can also request a demonstration without publishing anything.

## Install or update

From a trusted checkout, run **`python3 install.py`** with Python 3.9 or later. No package installation or network access is needed. Run the same command after pulling updates. It installs the files from your current checkout, so review the branch and local changes first.

```sh
git clone https://github.com/freemanlafleur/skills.git
cd skills
python3 install.py --dry-run
python3 install.py
python3 install.py --check
```

The default targets are `~/.agents/skills` for Codex, `~/.claude/skills` for Claude, and `~/.gemini/config/skills` for Antigravity. These match the T3 setup this library was built for. Use a fresh turn or session to discover changes. Provider access, model availability, browser access and repo-specific setup still depend on the host.

- `python3 install.py --provider claude council second-opinion` installs just those two skills for Claude. Repeat `--provider` for multiple targets.
- `--dry-run` previews changes. `--check` compares installed files with the checkout and exits nonzero on differences. Both leave the installation unchanged.
- Local edits block updates before installation. Review conflicts first. `python3 install.py --replace crew crew` explicitly replaces conflicting Crew files and limits the install to Crew. Add a provider filter to narrow this further.
- Replaced files are backed up under `~/.local/state/t3-skills/backups` by provider and skill. The installer records file hashes in `installed.json` alongside that directory. It copies the contents of recognized legacy links into regular files. To recover an earlier file, copy its backup back to the corresponding provider directory. Local edits remain protected on the next update.
- The installer only manages the listed files. Unrelated skills, project files, provider settings and global instructions stay intact.

## Choose a workflow

| Request | What happens |
| --- | --- |
| [Delusional Prompting](t3-code/delusional-prompting/SKILL.md) | Find ambitious experiments with a measurable rejection condition. Discovery is read-only. |
| [Crew check](t3-code/crew/SKILL.md) | Preview team options, capacity and bottlenecks without launching workers. |
| [Use Crew](t3-code/crew/SKILL.md) | Assign independently verifiable outcomes, then check the integrated result. |
| [Second Opinion](t3-code/second-opinion/SKILL.md) | Get one blind independent review and compare conclusions. |
| [Basic Council or Council](t3-code/council/SKILL.md) | Resolve disagreements across model families. Advice stays read-only. Authorized fixes get a bounded recheck. |
| [PR Evidence](t3-code/pr-evidence/SKILL.md) | Collect a recording, screenshots, tests or measurements tied to the actual candidate. |
| [Full Stop](t3-code/full-stop/SKILL.md) | Take the requested work through its permitted review and PR steps. Leave the merge to a person. |
| [PR Sweep](t3-code/pr-sweep/SKILL.md) | Rank PRs by benefit and shipping risk. Recommend what to fix, hold or drop without changing PRs. |
| [Dependency Sweep](dependency-sweep/SKILL.md) | Assess package updates. Maintenance and autonomous modes require explicit selection. |
| [Catch Up](t3-code/catch-up/SKILL.md) | Resume an old thread or retire superseded work. Read the scope before invoking cleanup. |
| [Leaving PR Comments](t3-code/leaving-pr-comments/SKILL.md) | Attribute and check authorized GitHub comments. |

## Project setup

Keep the project's synthetic fixture, test roles, launch commands, build identification and approved artifact destination in the repository's own instructions. Have each agent entry point link to the same procedure. Keep credentials out of these files. A shared staging recording proves only what ran there. Verify the deployed revision before citing it as PR evidence.

## Verify changes

Run `python3 -B -m unittest discover -s tests -v`. The tests use disposable homes and synthetic quota data. Use the [behavior checks](tests/scenarios.md) for decisions that need an agent. When adding a workflow, update the installer's skill list and include any extra runtime files.
