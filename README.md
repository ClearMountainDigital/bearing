# ![Bearing](docs/assets/bearing.png)

<p align="center"><strong>AI Use in Intelligence</strong></p>
<p align="center">Center for Cyber Intelligence · Working draft 2.0.0-draft.1 · 21 December 2026</p>

**Bearing helps intelligence teams decide when they can use AI, how to check its work and who can approve a briefing.** It includes a model policy, seven practical controls and a checklist for testing them.

[**Open the full working draft**](https://github.com/ClearMountainDigital/bearing/tree/draft/intelligence-ai-use-policy) · [Read the policy](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/policy/AI-Use-Policy.md)

Imagine you’re writing the morning brief. An AI assistant reads a shift log and writes, “Twelve employees lost access to their accounts overnight.”

The log shows twelve failed sign-ins. Were there twelve people? Did anyone lose access? Would you send that sentence to the director?

The analyst and the person approving the brief can use three questions to decide what to send.

- **Is this use approved?** Confirm that the tool can process staff logs as well as public reports.
- **What does the evidence show?** Count distinct accounts and attempts separately. Find out what happened next.
- **What could happen next?** A routine update and a recommendation to suspend someone’s account need different levels of review.

[Quick start](#quick-start) · [The morning brief](#what-reaches-the-director) · [Policy](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/policy/AI-Use-Policy.md) · [Analyst checklist](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/policy/Analyst-Checklist.md) · [Seven controls](#the-seven-controls) · [Team adoption](#bring-bearing-into-a-team)

## Quick start

You can try the framework on paper. You don’t need an AI account, live records or any software.

1. **Read the [three short documents](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/examples/implementation/CTI-AI-5/data_provenance/data_provenance_tracker.md#the-three-documents).** A supplier posts a notice, a newsletter repeats it and one office runs its own check. Decide what the team can say about a possible delay.
2. **Look up [what the team can put into AI](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/examples/implementation/CTI-AI-1/policy_templates/acceptable_use_policy.md#the-approved-use).** One document has to stay out. Can the analyst still use it?
3. **Write a brief update.** Compare it with [what the service desk received](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/examples/implementation/CTI-AI-3/review_workflows/human_oversight_workflow.md#the-issued-update). Check the wording, who approved it and how the team described the AI contribution.
4. **Handle the [correction](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/examples/implementation/CTI-AI-5/data_provenance/data_provenance_tracker.md#correcting-the-record).** The supplier named the wrong region. A colleague has quoted the first note in the desk handover. Find both copies and decide who needs to hear from you.

[Run the exercise with a team](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/examples/implementation/README.md) or [follow a longer assessment across reporting periods](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/examples/Intelligence-Products.md).

## What reaches the director

Return to the fictional morning brief. Assume the team has written approval for this specific use of its protected workspace. The original log shows twelve attempts across two accounts. The analyst checks the later entries and finds a successful sign-in on each. The log does not identify the people behind the attempts.

> **Morning brief · Internal operations · Information cutoff 12 May 2027 at 07:00 UTC**
>
> Two accounts recorded twelve failed sign-ins overnight. Both accounts later recorded a successful sign-in. The records we reviewed cannot establish who made the attempts or whether anyone lost access.
>
> AI grouped the entries and drafted a summary. An analyst verified the counts and sequence against the shift log.

The analyst removes the unsupported claim about twelve employees before the director sees the brief. The director now knows what the log establishes and what remains open. The service desk can check for access complaints. If the question changes to whether a named employee caused the activity, **hold the allegation**. A second reviewer cannot supply missing evidence.

[How to verify a judgment](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/policy/AI-Use-Policy.md#3-evidence-and-judgment) · [What to keep](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/policy/Implementation-Records.md#product-review-record) · [How to handle a disputed attribution](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/examples/prompt_engineering/templates/threat_actor_analysis.md)

## Who can approve the work

Start with an authorized use. Choose the highest review that fits the **whole decision**, even when AI played a small part.

| Review | Example | Who checks it |
| --- | --- | --- |
| **Editorial** | Correct spelling in ordinary shift notes. | Compare the versions and use the existing release process. |
| **Standard** | Summarize the sign-in log for the morning brief. | An analyst verifies the evidence. A person authorized to issue the brief approves its text and audience. One person may hold both roles. |
| **Consequential** | Identify someone as a threat or inform a decision to cut off access. | A second qualified person examines the evidence and other explanations. Someone other than the author authorizes release. The reviewer may do that if designated. |

No level of review permits invented evidence, unauthorized collection or an AI system deciding who should face action. The person who can issue intelligence and the person who can act on it have separate responsibilities.

Read the [full policy](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/policy/AI-Use-Policy.md) for public assessments, urgent warnings, personal information, disclosure and corrections.

## The seven controls

A control is a rule with instructions for carrying it out and a way to tell whether it worked. Every control includes a worked example. The controls keep their original numbers so teams can match earlier records to this edition.

| Control | Question it answers |
| --- | --- |
| [1 · Governance and authorization](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CTI-AI-1.md) | Who can approve a use, stop it or allow it to resume? |
| [2 · Ethical use and protection of people](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CTI-AI-2.md) | Could the work expose a person, misidentify them or treat them unfairly? |
| [3 · Human verification and release](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CTI-AI-3.md) | Can the analyst defend the finding, and who may send it? |
| [4 · Approval for a specific task](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CTI-AI-4.md) | What does the team need to demonstrate before using this system for this job? |
| [5 · Source handling and evidence](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CTI-AI-5.md) | What did the original source say, and what did AI change or leave out? |
| [6 · Testing and ongoing review](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CTI-AI-6.md) | Would the team catch an important mistake or notice performance getting worse? |
| [7 · Disclosure and accountability](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CTI-AI-7.md) | What should recipients know about AI assistance, and how will corrections reach them? |

## Bring Bearing into a team

**This draft has no authority on its own.** An organization adopts rules, approves specific uses and authorizes each release separately. When law, contracts, handling rules or customer instructions apply, resolve those requirements with the responsible authority before work starts.

| Start with | What to do |
| --- | --- |
| [How the framework works](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/Whitepaper.md) | Follow an intelligence question from planning through delivery, feedback and revision. Use the [glossary](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/appendices/appendix_a_glossary.md) for unfamiliar terms. |
| [Five record forms](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/policy/Implementation-Records.md) | Name the responsible people and write down the permitted task, evidence, review and correction decisions in your protected system. |
| [Practice cases](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/appendices/appendix_c_prompts_and_validation.md) | Agree on what a correct result looks like before testing. Include a case where the right answer is to stop. |
| [Assessment checklist](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/appendices/appendix_b_assessment_checklist.md) | Check every applicable step. Record missing evidence, who will fix the problem and the result of the next test. |
| [Source comparisons](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/examples/framework_mappings.md) | See which ideas came from [published guidance](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/appendices/appendix_d_resources.md) and which rules are Bearing proposals. |

## About this revision

See [what changed](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CHANGELOG.md) and [which decisions remain open](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/issues.md) before adopting the draft.

AI assisted with drafting, review and artwork. The examples are fictional. No adoption, independent certification or endorsement by a government agency is claimed.

[Suggest a correction](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/CONTRIBUTE.md) · [Writing guide](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/DOCUMENTATION_STANDARDS.md) · [Review plan](https://github.com/ClearMountainDigital/bearing/blob/draft/intelligence-ai-use-policy/ROADMAP.md) · [License](LICENSE.md)

Bearing builds on the original work of Chris Cooley and the Center for Cyber Intelligence. The repository carries the [CC BY-NC-ND 4.0 license](https://creativecommons.org/licenses/by-nc-nd/4.0/). Check the license and obtain any needed permissions before distributing changes or using the material commercially. Keep real intelligence and private records out of this repository.
