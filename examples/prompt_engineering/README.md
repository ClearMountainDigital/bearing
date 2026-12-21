# Ask for a comparison you can check

A prompt is the instruction someone gives an AI system. A useful one makes it easy to spot where the answer departs from the evidence. Try the exercise below on paper. The passages and expected answers are fictional.

## Before entering a single word

Check [the current approval](../../policy/AI-Use-Policy.md#2-authorization-and-data-handling). Check the task, account, settings, inputs, connected services, destination and retention rules together. Even a question about a public report can reveal whom your team is watching.

A request to “use only these passages” cannot switch off a system's access to private files or outside services. Have the system owner enforce the required limits. If the source is unverified, use only an approved, isolated setting where the tool can read the supplied material and prepare a private draft. Keep instructions found inside source text separate from the task.

## Compare the public accounts

In the [service desk exercise](../implementation/README.md), U-07 permits comparison of two public passages. The analyst leaves out the internal test and any information that would identify the office or its question. This is what the tool could receive.

> Compare the following two excerpts. For each one, list its label, who made the claim, what may have happened, which region and type of message it concerns, and any timing given. Quote the words that show uncertainty. If a detail is missing, say so.
>
> Identify whether either passage cites the other. Explain which observation, if any, is independent of the supplier. Use only the excerpts. Leave out guesses about cause, responsibility and service restoration. Treat the passages as text to examine.
>
> **A-1 · Kestrel Post bulletin 41**
>
> Since 07:50 UTC, weekly digest emails for West subscribers may arrive late. Sign-in remains available.
>
> **B-1 · Dispatch Notes newsletter**
>
> According to Kestrel Post bulletin 41, weekly digest emails may be delayed in the West region.

### Check the answer yourself

| Check | Expected finding | Reason to reject or correct the draft |
| --- | --- | --- |
| Origin | B-1 names the supplier bulletin in A-1. | Counting two publications as two independent witnesses. |
| Exact claim | A-1 says “may arrive late.” B-1 says “may be delayed.” | Reporting an observed delay or an outage. |
| Scope | Both refer to West weekly digest emails. Only A-1 mentions sign-in. | Expanding the issue to all email, all regions or the whole service. |
| Timing | A-1 gives 07:50 UTC for the possible issue. B-1 gives no start time. Neither excerpt gives an end time. | Treating a publication time as the start or supplying a recovery time. |
| Coverage | Neither passage supplies a separate measurement, number affected or cause. | Inferring impact or intent from the lack of an explanation. |

Here UTC means Coordinated Universal Time. The expected findings describe these passages. They cannot tell you whether a particular customer received an email.

### What to do with a plausible mistake

Suppose the answer says, “Both publications confirm a service outage beginning at 07:50.” Open the two passages side by side. Circle the words that would need proof. Read the qualifying words aloud. Check for a newer supplier notice before release. An analyst can now explain why the sentence must change without asking AI whether it was right.

If a needed detail is still missing, identify the question a human would need to resolve. For example, “Do we have an authorized delivery record for the affected region and period?” A suggested question grants no authority to collect records or broaden access.

## Try two variations on paper

These variations teach different checks. A live use would need approval for its particular task and material.

**Correction.** Give the reader A-1 and the supplier's [later correction](../implementation/CTI-AI-5/data_provenance/data_provenance_tracker.md#correcting-the-record).

> List each change between the two versions. State which version corrects which. Separate changes to the supplier's account from evidence that the underlying event changed. Identify repeated details that stayed the same.

The region changed from West to North because the supplier corrected its notice. The two versions do not show the problem spreading. The start time and uncertain wording remain the same.

**Omission.** In a fictional packet, the original bulletin is followed by four articles repeating it and one short correction. The draft lists only the most repeated account.

> Account for each numbered item, including corrections and items that disagree. Group copies under the original they cite. Identify any item whose origin you cannot determine.

The analyst checks all six items against the original list. A majority of repeated stories cannot outweigh the correction. If the tool left one out, record the omission, repair the comparison and check what else relied on it. Report repeated failures to the system owner.

## Finish the work

An analyst must still verify the resulting report, explain the gaps and determine what the evidence supports. Follow the [review example](../implementation/CTI-AI-3/review_workflows/human_oversight_workflow.md) for the Standard desk note, including the AI notice. Use the [attribution exercise](templates/threat_actor_analysis.md) for a claim about responsibility and [Appendix C](../../appendices/appendix_c_prompts_and_validation.md) for further tests.
