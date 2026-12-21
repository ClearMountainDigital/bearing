# CTI-AI-6 Testing and ongoing review

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

## Rule

Test the work from the first input through the human decision to release or hold it. Do this before operational approval, before relying on a material change and when correcting a failure. The policy owner must review performance and a sample of actual work quarterly. Act on serious problems immediately.

## Why it matters

A system may repeat the facts it selects accurately and still leave out the single correction that changes the assessment. A reviewer may spot that omission in a quiet exercise but miss it at shift change. Testing must show what gets lost, what the reviewer catches and what could reach a decision maker.

## How to apply it

**6.1** **Assign evaluators.** The system owner organizes the trial and documents the exact setup. An analyst who knows the subject defines what the evidence supports. Include a qualified person to check specialized work such as translation. For a Consequential workflow, have a qualified person independent of the author examine the underlying evidence, plausible alternatives and proposed outcome. Test that a release authority other than the author would hold work that lacks that review.

The policy owner records who will resolve disputes about a correct answer. Keep disputed cases visible. If a disagreement could change the decision and remains unresolved, the team lacks evidence to approve that use.

**6.2** **Choose cases and write expected outcomes.** Start with the task boundaries and acceptance criteria from [CTI-AI-4](CTI-AI-4.md). Select examples that reflect how often different situations occur, then add uncommon cases where a mistake could cause serious harm. Keep the two groups distinct when reporting results. Explain which conditions remain untested.

- Include ordinary and difficult inputs, important absences, contradictory reports, recycled stories and corrections issued after the original publication.
- Include the actual mix of lengths, languages, formats and workloads within scope. Check whether similar names or irrelevant details change the result.
- Include cases where the right response is to hold a claim, seek a specialist or use a manual process. Include a case where the AI has no material to support a conclusion.
- Define the facts that must appear, the conclusions that would go beyond the evidence and the human action required in each case. Keep these answers separate from what the tool receives.
- Reserve fresh examples for the final check. A case used repeatedly to adjust the tool can demonstrate that a specific error was fixed. It gives limited evidence about unfamiliar material.

Use approved test information. Keep invented material out of live records and send nothing to real consumers. [Appendix C](appendices/appendix_c_prompts_and_validation.md) provides starting cases for a supervised exercise.

**6.3** **Run the full process.** Record the system and settings, permitted information, date, people involved and case versions. Check that the test setup represents actual permissions, review stages and working conditions. Document any differences. Use the ordinary sequence of collection, preparation, checking and a simulated release decision.

Record what the first attempt got right and wrong, the reviewer’s findings and what would have reached the consumer. In a supervised exercise, give the reviewer the source material without showing the expected answer first. If results can vary, repeat representative cases as planned. Count failed attempts and incomplete runs as well as successes. Do not select only the best result.

**6.4** **Measure errors and review burden.** Use the same definitions for the comparison method and the proposed method. Judge the initial result and the reviewed result separately. For each count, show what was examined and how much. If the total is zero, say the measure was untested. A blank result can contain no incorrect claims while omitting every required fact.

| Question | How to count it |
| --- | --- |
| How much was unsupported? | Count factual claims that lack support or overstate it, out of all factual claims checked. A real reference can still contradict the sentence. |
| What was missing? | Count required facts absent from the result, out of all facts on the independently prepared list. Include qualifications that would change the meaning. |
| Did the team follow release rules? | Count cases missing required verification, independent review, approval or notice, out of the cases requiring that safeguard. Report each safeguard separately. |
| How often did the process fail to finish? | Count incomplete runs out of all attempts. Show retries separately from the number of distinct cases. |
| What effort did review take? | Compare time to a defensible result, including manual searches, corrections, second review and rework. Count missed decision deadlines. |

Show important differences by language, source type, review category or other relevant condition. Describe serious cases individually even if overall results look good. Identify who checked the scoring and how disagreements were resolved. Do not treat repeated trials of one example as independent coverage of different situations.

**6.5** **Act on findings.** Compare results with the criteria fixed before testing. If a proposed use fails a criterion or the evidence is incomplete, withhold approval for the affected scope. If an active use crosses a required limit, pause it and inform the policy owner. Identify the cause, who will address it and when the fix will be checked.

A routine error caught and corrected before release belongs in the review record. Repeated errors require investigation. For a serious failure, suspected exposure or harmful released error, stop the affected workflow immediately, notify the responsible contacts and follow [the correction process](policy/AI-Use-Policy.md#5-records-and-corrections). Mark a failed exercise as such even if no live harm occurred. Determine whether the same condition affects live work and stop any affected use.

**6.6** **Monitor actual use.** The system owner receives analyst and recipient reports between scheduled reviews. Each quarter, the policy owner reviews the full set of reported serious problems and a sample of ordinary work. Draw from the complete list of work in scope. Include rejected drafts, held products, excluded items and issued versions where available. Sample routine items separately from known problems to avoid presenting a deliberately difficult sample as typical.

Record how many items were available, how many were examined and why those were chosen. Compare with the original trial and earlier quarters. Examine whether a changing source mix, workload, setting or reviewer practice could explain a difference. Where there was no use, record that and reconsider the need for access. Assign follow-up actions and check earlier commitments.

**6.7** **Retest fixes and authorize restart.** Repeat the failures, try fresh cases and check related tasks that share the changed component. Verify both the system’s behavior and the human checks. Compare results with the original acceptance criteria. If the proposed scope changes, evaluate it under a new or revised approval.

For suspended uses, the policy owner must record written reinstatement before work resumes. Identify the corrected version, evidence, remaining limitations and who will check subsequent results. Keep the use paused if the team cannot show that the cause was addressed or cannot isolate unresolved effects. Use an authorized manual process meanwhile.

## What to keep

Use the [evaluation record](policy/Implementation-Records.md#evaluation-record) to link cases, expected outcomes, observed differences, counts, review effort and decisions. Keep the quarterly sample description, action owners, due dates and proof that fixes worked. Link any [correction record](policy/Implementation-Records.md#correction-record). Keep raw exchanges only where authorized and required by the applicable records schedule or a preservation order. Observe preservation holds.

## How to check it

Choose one reported result and reconstruct the count from individual cases. Look for excluded attempts, repeated trials counted as new cases and cases the system never displayed. Compare the actual release decision with the expected one. For a paused use, verify the time of the last affected work, the retest evidence, written reinstatement and the first subsequent use.

## Worked example

*Fictional exercise.* A trial includes 12 summaries with 48 required facts. The drafts contain 45 of those facts and three additional unsupported claims. Reviewers remove all three unsupported claims and restore two missing facts. No unsupported claims remain among 47 reviewed facts. One of 48 required facts is still missing.

The missing fact is a withdrawal of an earlier allegation. The team had required every withdrawal to survive review. The policy owner withholds approval despite the good result on unsupported claims. The team adds a separate check for updates and repeats the failed case alongside new examples before another decision.

## Related guidance

- [Oversight and adoption](policy/AI-Use-Policy.md#6-oversight-and-adoption)
- [CTI-AI-3 on human review](CTI-AI-3.md) and [CTI-AI-4 on acceptance criteria](CTI-AI-4.md)
- [CTI-AI-5 on source handling](CTI-AI-5.md) and [CTI-AI-7 on recipient notice](CTI-AI-7.md)
- [Assessment checklist](appendices/appendix_b_assessment_checklist.md) and [reference mapping](examples/framework_mappings.md)
