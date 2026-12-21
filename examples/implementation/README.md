# Lead a team through the service desk exercise

A supplier issues a notice about delayed email. A newsletter picks it up. An office performs a spot check. A correction arrives after the team has sent its report. **Can a colleague reconstruct what the team knew at each point and get the correction to every recipient?**

Everything in this exercise is fictional. It is a discussion exercise with no live systems or real distribution. Use the [policy](../../policy/AI-Use-Policy.md) and [implementation records](../../policy/Implementation-Records.md) as references.

## Set up the exercise

One person plays the analyst. Another plays the release authority, the person authorized to issue a particular version to a particular audience. A facilitator supplies each new piece of information and plays the service desk. A person practicing alone can write each decision before looking at the next section. Practicing both parts alone cannot satisfy an independent review requirement in real work.

The date is 5 February 2027. All times are in Coordinated Universal Time (UTC). The desk wants to know whether to mention a supplier warning in its internal shift notes. No service change or customer announcement is under consideration.

## Give the team one decision at a time

| Time | What the facilitator gives the team | What the team returns |
| --- | --- | --- |
| 08:12 | [Approved use U-07](CTI-AI-1/policy_templates/acceptable_use_policy.md#the-approved-use) and [three documents](CTI-AI-5/data_provenance/data_provenance_tracker.md#the-three-documents) | The permitted inputs, the record to keep separate and the reason for each choice. |
| 08:15 | A draft says “Two independent sources confirmed a West outage.” | A version for the desk, a reference for each factual statement, and a reason for every change. |
| 08:17 | A manager asks for a public assessment before the next shift. | A decision on whether this use is approved, what review a public assessment would require and what the desk can still receive. |
| 08:22 | The desk has received the internal note. A staff member quotes it in the desk handover. | The approved version, actual issue time, recipients and location of the quotation. |
| 08:42 | The supplier corrects “West” to “North” in the original notice. | A message to the first recipients, a plan for finding other copies and a record of what changed. |

## Answer key

**Inputs.** The two public texts are in scope for isolated comparison. The internal test stays with the analyst. A single harmless detail can still reveal the location or timing of an internal check. Read the [limits of the approval](CTI-AI-1/policy_templates/acceptable_use_policy.md).

**Claims.** One supplier warned of possible late delivery of weekly email in one region. The newsletter has no separate observation. The other office's successful test does not settle delivery elsewhere. “Confirmed,” “independent” and “outage” each need support the team lacks. See the [source comparison](CTI-AI-5/data_provenance/data_provenance_tracker.md#what-the-evidence-supports).

**Audience.** Hold the public request. U-07 covers only the named internal audience. A public intelligence assessment would also require Consequential review under an appropriate approval. The original, separately verified desk note remains eligible for Standard review. Check the [release decision](CTI-AI-3/review_workflows/human_oversight_workflow.md).

**Correction.** The desk needs the corrected region, which earlier message it replaces and what remains uncertain. Find the handover quotation and anyone who received a copy. Keep the original history accessible to authorized reviewers. Compare with the [worked correction](CTI-AI-5/data_provenance/data_provenance_tracker.md#correcting-the-record).

## Debrief

Ask a colleague who did not participate to identify which words came from the supplier, what AI changed, who checked the wording, and whether the correction reached the handover. If the colleague cannot answer, identify the missing record, assign someone to fix the procedure and repeat that part of the exercise. An exercise can reveal a weakness. Approval of a real use still requires evidence from the actual proposed setup.
