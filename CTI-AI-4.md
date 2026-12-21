# CTI-AI-4 Approval for a specific task

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

## Rule

The policy owner must approve the particular use of AI before the team relies on it. The approval covers a task, a specific system and its settings, the information it can handle, the people who can use it and the people who can receive the results. An approval for one team or task does not transfer automatically to another.

## Why it matters

An AI tool may extract publication dates accurately yet confuse those dates with the dates of the events described. A team that wants a reading list and a team building an incident timeline need different proof that the tool can do the work. An incorrect timeline can also change whom a reader holds responsible.

## How to apply it

**4.1** **Describe the task and its limits.** The analyst names the consumer, the decision, the question to answer and the deadline. Describe what goes in, what comes out, what AI contributes and what a person will verify. State where the output stops. Include embedded features such as automatic summaries in a search tool.

Write a short example of a permitted request and a similar request outside the proposed approval. Define the languages, source types, volume and time period covered by the tests. Describe what the team will do if the tool is unavailable or the request falls outside those limits.

**4.2** **Identify likely mistakes and consequences.** Apply the highest review category in the [policy](policy/AI-Use-Policy.md#1-scope-and-decisions) that fits the proposed work. For each credible mistake, identify who could be affected, how the team would notice, who could prevent harm and what uncertainty would remain. Consider both a wrong answer and an answer the system never shows anyone.

| Possible mistake | Consequence | Check and owner |
| --- | --- | --- |
| The system ranks a correction below repeated stories. | A reader receives a claim the publisher withdrew. | The analyst searches for updates independently and samples material left out. |
| A translation loses a word that signals doubt. | A possible event becomes a confirmed event. | A qualified language reviewer checks the passage in context. |
| A summary combines details from two audiences. | A reader could infer a protected relationship. | The analyst checks the combination and the release authority confirms the audience. |
| An old version of a report feeds several new products. | The same mistake survives in later assessments. | The system owner shows how to find dependent products and stop reuse. |

**4.3** **Verify the system and provider arrangements.** The system owner traces the information from entry to removal. Check the actual account, settings and service terms. Include connected search, file storage, activity logs, human support access and any other provider that receives information. Ask the relevant security, privacy, records and legal contacts to resolve questions in their areas.

- Identify the service, model or feature, version where visible, configuration and date checked. If a provider conceals a version, document what is observable and how the team will detect meaningful changes.
- Check who can read each source, which sources the tool can retrieve, where copies are processed or kept, how long they remain and whether anyone can reuse them for training. Record the terms or written assurance supporting each answer. Confirm how the provider reports changes and who checks for changes that arrive without notice.
- Verify that the proposed use can run with only the necessary access. Limit collection to permitted read-only sources and keep drafts separate from issued intelligence and systems that take action.
- Confirm how to stop use, recover required records and continue manually if access, terms or service availability change. Apply the same questions to locally operated tools and their connected services.

If an unresolved question could affect permission, protection or validation, leave the affected use out of scope. A vendor demonstration alone cannot settle whether the local workflow is suitable.

**4.4** **Set acceptance criteria in advance.** The policy owner and analyst agree on what success looks like before reviewing results. The system owner records the measures, the minimum evidence needed to reach a decision and which failures require an immediate stop. Set separate criteria for the AI draft and for the result after human review.

| Decision to make | What to specify before the test |
| --- | --- |
| What counts as correct? | Name the facts, qualifications and source links that must survive. Specify when “unknown” is the right answer. |
| What could be missed? | Make a list of essential items independently. Count how many are missing out of all that should appear, including items excluded by ranking. |
| What must never pass? | Include exposure outside the permitted audience, loss of a required review or unauthorized action. A good average cannot offset any of these. |
| What would make the task worthwhile? | Specify the improvement sought and the maximum acceptable burden of verification, correction and delay. |
| What would leave the decision open? | Identify missing cases, unresolved disagreements or inadequate coverage that would prevent approval. |

Choose numerical limits only where the team can explain why they fit the decision. State the unit counted and show the total. A small trial can establish that a particular mistake occurred. A clean trial cannot establish that it will never occur.

**4.5** **Compare with current practice.** Use [CTI-AI-6](CTI-AI-6.md) to test the entire proposed workflow with authorized material. Use a separately authorized evaluation setting before operational approval. Compare equivalent cases with the current method, including the time to verify, correct and prepare a usable result. If there is no current method, use an independently prepared reference answer and the consumer’s stated needs.

Check the hardest cases separately. A strong result on short reports cannot establish performance on long reports or in a language absent from the trial. Explain any disadvantage that remains even when the proposed use meets the acceptance criteria.

**4.6** **Decide and record approval.** The policy owner reviews the evaluation, [control assessment](appendices/appendix_b_assessment_checklist.md), unresolved risks, safeguards and fallback plan. Approve only a tested scope that meets the criteria. Where a smaller use is defensible, show that it can be kept separate and that it passed its own tests. Otherwise withhold approval and name what would justify another review.

The policy owner signs the decision. Record the reasons, exact limits, start date and an expiry no later than one year after approval. Give users an accessible way to check the current decision. A successful evaluation alone grants no permission to work with operational information. Each product still requires its own review.

**4.7** **Reconsider changes and end use.** The system owner checks proposed changes against the approved scope. A change is material if it could alter what the system sees, what it produces, who can receive it or how a person can detect and correct a mistake. Examples include a different model, new source collection, revised sorting instructions, a new audience, different storage terms or removal of a human check.

Hold the affected use until the team has evaluated the change and the policy owner has approved the revised scope in writing. Pause immediately if a material change has already taken effect. Record reasons for treating a change as minor. Review performance before renewal and stop when approval expires. On retirement, remove access, stop scheduled work, account for copies and preserve or dispose of records under the applicable schedule and any holds.

## What to keep

Use the [approved use record](policy/Implementation-Records.md#approved-use-record) and link its [evaluation record](policy/Implementation-Records.md#evaluation-record). Include the proposed boundaries, provider evidence, dated acceptance criteria, results, remaining concerns, decision, responsible people, review dates and later changes. Keep rejected proposals distinguishable from active approvals. Store sensitive details only in the authorized location.

## How to check it

Pick a recent product. Ask the analyst to identify the approval in force when the work occurred. Compare the actual task, data, system settings and audience with that approval. Find the evaluation supporting the most difficult part of the task. Check that the acceptance criteria predate the results. Ask how the team would proceed today if the approved feature disappeared. An expired or mismatched approval requires an immediate hold on the affected use.

## Worked example

*Fictional exercise.* A team proposes extracting event dates from public notices. Its trial requires the reviewed timeline to distinguish an event date from a publication date in every test case. It also requires a reviewer to finish before the morning briefing.

Of 20 notices, four have no event date. The AI draft substitutes publication dates in three. A reviewer catches two of those errors. The reviewed timeline still contains one unsupported event date. The team finishes early, but the policy owner withholds approval. The system owner proposes separate date fields and a visible “event date unknown” option. The team must test the revised process on both the failures and fresh notices before seeking another decision.

## Related guidance

- [Authorization and data handling](policy/AI-Use-Policy.md#2-authorization-and-data-handling)
- [CTI-AI-1 on who can authorize a use](CTI-AI-1.md)
- [CTI-AI-5 on source handling](CTI-AI-5.md)
- [CTI-AI-6 on testing and ongoing review](CTI-AI-6.md)
- [Assessment checklist](appendices/appendix_b_assessment_checklist.md) and [reference mapping](examples/framework_mappings.md)
