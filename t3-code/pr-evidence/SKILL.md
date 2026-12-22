---
name: pr-evidence
description: "Use when preparing or updating a pull request, demonstrating a fix, or gathering PR evidence, including before/after recordings. Verify the candidate build and show the observed outcome. Review-only requests use existing evidence unless the user asks for a reproduction."
---

# PR Evidence

Start before editing when a baseline matters. Follow repository instructions for setup, test data, PR format and artifact access. This skill covers validation and drafting. Keep publication, uploads, deployments and external writes within the user's authorization.

## Choose a check that could fail

State what the intended user must be able to do and what must stay true. For bugs, try the same reproduction on the original and changed versions. Use a clean comparison checkout or an existing recorded failure when practical. Protect dirty work. If the baseline is unavailable, say so. Keep the expected result fixed across runs. Investigate a failing check before considering a change to the expectation.

| Change | Collect |
| --- | --- |
| Interaction, animation or multi-step journey | Short recording of the running app and a check of the resulting state, such as a reload, undo or retry |
| Static visual change | Comparable screenshots at affected widths, including the most constrained layout |
| Logic, API or permissions | Failing then passing regression case, plus a boundary or denied case |
| Writes, retries or migrations | Synthetic records before and after, including a relevant duplicate or interruption case |
| Performance | Same workload and environment, repeated samples, units, counts, effect on correctness and how often users encounter it |
| Model behavior | Fixed cases, independent expected outcomes, failures and variability across comparable runs |
| Docs or tooling | Exercise the changed instructions or command in a clean example and inspect the output |

Use the smallest sufficient combination. A successful build alone cannot establish user behavior.

## Verify the right thing

1. Identify the PR head or exact local candidate. Record environment, relevant role, fixture and platform. If testing an uncommitted patch, verify that the final commit contains the tested content. For a preview, match its deployed revision to the candidate via deployment metadata or a build ID. A green build, branch name, staging URL or test file revision alone cannot establish this.
2. Prefer isolated, synthetic fixtures and the actual user entry point. Check for shared staging collisions. Avoid real outbound effects. If safe access or build identity is missing, run other useful checks and mark the affected claim **unverified**. Keep staging observations separate from proof about the PR.
3. For motion, record the shortest legible journey from the starting state through the action to a visible result. Use a project harness, simulator or permitted browser recording tools. Reuse UAT footage only if the recorded build matches the candidate and the clip shows the claimed behavior. When T3 browser work is requested, use the host's preview recording tools following its browser rules. Otherwise use permitted project tooling. Start after sign-in and stop before unrelated activity. Play back or inspect the clip, verify that the action occurred and check a meaningful side effect independently. If recording fails, label any fallback and the missing observation.
4. Distinguish an app failure, bad test, unavailable environment and intermittent outcome. Preserve contrary runs. After a fix or new push, refresh affected checks and remove stale claims. Preserve context on any evidence carried over.

## Present the result

Use the project's PR sections. Put an accessible **Watch demo** link beside the relevant change where allowed, technical detail in the verification log. Share only approved, reviewed, audience-appropriate artifacts. Prefer an authenticated run page over uploading raw media. Exclude real personal data, credentials, session cookies, signed URLs, private logs and browser traces. A local path belongs in the local handoff. Verify any published link resolves to the intended evidence. If no safe destination is available, keep the evidence local and disclose the gap.

For a substantial change, adapt this compact handoff. Omit irrelevant items.

- **Outcome** — Who did what, before and after, with observed results.
- **Tested** — Revision, environment, role, command or scenario ID, and result.
- **Evidence** — Approved clip, screenshots, regression result or benchmark report.
- **Open** — Failed, skipped, flaky or unverified behavior and its consequence.

A check can pass while another claim remains unverified. Never invent a demonstration, imply an unobserved baseline, or describe a mockup as a recording.
