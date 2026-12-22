---
name: catch-up
description: Use when the user invokes Catch Up or asks to catch up on an existing development thread. Status-only questions stay read-only.
---

# Catch Up

Get the user back into flow on an old thread with minimal cognitive load, or
clear it out if the work is no longer needed.

For a summary, advice or a read-only request, inspect the state and give the
brief in step 6 without edits, remote writes or settlement. Follow any narrower
scope and the host's action permissions.

The full Catch Up workflow includes closing this thread's own PRs/issues, posting
the teammate handoff comment, rebasing with `--force-with-lease`, pushing small
fixes that keep the PR's intent, answering review comments and correcting the
description on our own PR, cleaning up task-started resources, and settling on
Drop. Never merge or close a teammate's PR. Use `leaving-pr-comments` for every
GitHub comment.

## 1. Check if the work is still needed

Fetch latest `origin` and verify against live GitHub and the current default
branch:

- Was our PR already merged or closed?
- Does the problem still exist on the default branch (not fixed, removed, or
  obsoleted by newer architecture)?
- Is a core teammate already further along (merged fix or further-along open
  PR)?
- Has newer merged work overtaken it, **including the user's own PRs**? Search
  what merged since this PR opened, by topic and by the files and tables it
  touches. Similar is not equivalent: name what the newer work doesn't cover.
- Is it paired with another open PR (a stack, a shared file format, "merge
  first" notes)? Judge them together, and don't drop one the other needs.
- Is it still significant enough to deserve the user's attention?

Choose **DROP** only when the evidence is clear that the *goal* is met or gone.
If the goal stands and only our implementation is outdated, or dropping is a
borderline call, choose **CONTINUE**.

## 2A. DROP — close, notify, clean up, settle

1. **Close:** Close this thread's open PR(s) and obsolete issues we opened,
   with a one-line reason. If closing in favor of a teammate's *open* PR, leave
   the shared bug/feature issue open for their PR to close.
2. **Notify:** If closed in favor of a teammate's open PR, comment on their PR
   saying ours (link it) was closed in favor of theirs and asking them to let
   the user know directly if theirs won't merge.
3. **Clean up:** Stop task-started processes and resources (dev servers,
   watchers, tunnels, preview processes, temp databases/branches) strictly by
   recorded handle (task ID, PID after checking its command line, DB/branch
   name) — never by port, process name, or pattern. Leave shared data,
   unhandled items, and user-owned dirty worktree files untouched and note
   them. In T3 Code, call `unwatch_pull_request` if watching.
4. **Settle:** If every close, comment and cleanup succeeded, call `t3_thread_organize`
   with `settle` as your last tool call when in T3 Code, then post a brief
   receipt. On any failure, report the blocker and leave the thread unsettled.

## 2B. CONTINUE — modernize and ELI5

With no PR yet, rebase a clean local branch onto the latest base, leave dirty
edits untouched, and go to the ELI5.

1. **Decide whether it still fits.** Re-read the repo's instructions and
   required checks on the new base; they may have changed since the PR opened.
   Check base changes since divergence for conceptual conflicts (changed APIs,
   invariants, or deleted/moved paths). A clean rebase does not prove the
   implementation still fits.
   - **Still fits**, or **needs small fixes** to follow new rules: go on.
   - **No longer fits, or overtaken:** stop here, even if the code still works.
     Push nothing, leave review comments open, and put the smallest credible
     rewrite in the ELI5. A trial rebase in a disposable worktree is fine when
     it shows the user what keeping the PR would cost.
2. **Rebase locally** onto the freshly fetched base (use a disposable worktree
   if the active one has uncommitted user edits). Verify intent with
   `git range-diff`. Don't push yet: the next step may change the code.
3. **Check it, and fix small things in separate commits:**
   - **People can still reach it.** Trace the path from what a user opens today
     (menu, page, button, command) to the feature, as the role it is for and
     not as an admin. Check that each step is in the version that is live, not
     in a replaced layout, a dead flag branch, or a page nothing links to.
     Passing tests do not show this. Run the app when you can; otherwise trace
     it in the code and say so.
   - **Money, private data or a migration:** read the write path for what
     happens when it stops halfway, runs twice, or meets another write. If it
     is more than a small fix, list it in the ELI5.
   - **Paired PR:** compare the shared contract with the other PR's current
     head. Don't push to its branch unless it is in scope too.
   - **Review comments:** fix the small valid ones.
   - Run focused checks for the touched area.
4. **Push once**, with `--force-with-lease` against the pre-rebase head SHA. Refresh affected PR evidence for the new revision.
5. **Tidy the PR:**
   - Reply to the review comments you fixed and resolve them. Leave anything
     that needs the user's call open, and list it.
   - Correct the description wherever it no longer matches the code, such as
     steps, paths, and migration instructions.
   - **CI:** check that a run exists for the new head, then tell "failed" from
     "never started" by its annotation or log. If it never started (billing, no
     runner, no trigger), give the cause, or say it's unknown, and list the
     checks you ran locally. Don't report it as a code failure or as passing.
6. **ELI5:** Leave the thread unsettled and summarize in plain English so the
   user can scan it in 15 seconds (no commit logs or diff play-by-play):
   - **What this is:** one sentence on the problem and why it still matters.
   - **Where it's at:** PR/issue link, what's built, rebase/rework status, and
     live CI/review state.
   - **What's left:** 1–3 bullets on actual blockers or remaining work,
     including anything important nobody has checked yet (for example, never
     opened in a browser).
   - **Next step:** one concrete action or single decision, recommendation
     first.
