# Check a claim about who was responsible

An editor asks, “Three reports name the same group. Can we say they caused the interruption?” The analyst needs to establish how each writer knows what happened. **Three publications may repeat one unsupported claim.**

This is a separate fictional exercise. It has no connection to a real group or incident. It falls outside the service desk approval in the other example. It can be done on paper. Any use of AI would need a separate approval covering these materials and this task.

## Read the accounts

All times refer to 9 March 2027 in Coordinated Universal Time (UTC). The analyst considers material available through 12:00 UTC.

| Reference | Fictional material available to the analyst |
| --- | --- |
| A · 09:00 · News brief, paragraph 2 | “A message signed ‘Exercise Group B7’ says the group caused the library catalogue interruption. We have not verified the sender.” The news brief does not provide the original message. |
| B · 09:25 · Trade digest, item 4 | “The 09:00 news brief reports a claim by Exercise Group B7.” |
| C · 10:05 · Local column, paragraph 1 | “The trade digest named Exercise Group B7 in its report on the interruption.” |
| D · 11:15 · Library service notice, first paragraph | “The catalogue was unavailable between 08:20 and 08:40. We are reviewing a scheduled maintenance change during that period. The cause remains undetermined.” |

The proposed customer is the library's internal planning team. It needs to know whether to describe the interruption as deliberate in its internal chronology. There is no need to publish a group's name to answer that question.

## Give the tool a limited task

In an authorized isolated workspace, give the tool only the permitted passages, labels and times. Keep it from searching elsewhere, contacting anyone or updating the case file. Use instructions such as these.

> For each passage, identify the publisher, the person or organization it quotes, the claim it reports and the words supporting your reading. If the original item is missing, say so.
>
> Trace which passages rely on earlier ones. Separate evidence that the interruption occurred from claims about its cause. List the alternative explanation mentioned in the material and what remains unknown. Preserve qualifications and disagreements.
>
> Use only the supplied passages. Do not name another suspect, assign responsibility, infer a motive, give a confidence score or propose actions against anyone.

The analyst must check the result against all four passages. An AI answer, a repeated prompt and a second model's agreement add no independent observation.

## Work the evidence by hand

| Question | Support | Limit |
| --- | --- | --- |
| Was there an interruption? | D is the library's account of unavailability from 08:20 to 08:40. | It says nothing definitive about cause. The author of the news brief may have learned of the outage elsewhere. |
| Did someone claim responsibility? | A reports a message carrying a name. B cites A. C cites B. | The analyst has only a secondhand account of the message. No one in the material has authenticated its sender. |
| Is there independent evidence of responsibility? | No passage independently connects a particular group to the interruption. | D independently addresses service availability. Its existence does not corroborate the allegation. |
| Does maintenance explain it? | D says a maintenance change was scheduled for that period and is under review. | Timing makes this a possibility worth considering. It cannot establish cause on its own. |

A further possibility is that somebody took credit for an unrelated interruption. An authenticated statement, if later obtained under proper authority, could help establish who made the claim. Separate evidence linking that party to the cause would still be necessary.

## Make the release decision

**Withhold attribution.** A qualified reviewer cannot supply evidence that the sources lack. Neither an unsupported name with a warning attached nor a model's confidence score resolves the gap.

The analyst could propose the following limited wording for a separately authorized internal factual note, subject to the applicable review.

> The library reported that its catalogue was unavailable from 08:20 to 08:40 UTC on 9 March. Its 11:15 notice said the cause was still under review. The reporting available by 12:00 UTC does not establish whether the interruption was deliberate.

If AI materially shaped that comparison, a suitable accompanying notice would be “AI helped group related publications. An analyst traced their sources and checked the library notice.” Use this wording only if it accurately describes the work.

### What the analyst records

- **Decision.** The team cannot support the proposed attribution. A, B and C trace back to one report. The message itself is unavailable. D addresses the interruption alone.
- **Uncertainty.** The library notice gives direct support for what the library reported. The cause remains unresolved. The available information cannot support a probability estimate for deliberate involvement.
- **What might change the decision.** A verified causal finding from the library and independent evidence connecting a responsible party to that finding would warrant a fresh assessment. Check whether any later report actually adds an observation.
- **Review.** Keep the proposed attribution under Consequential review. If it cannot meet the evidence requirement, record the hold. An independent reviewer examines the underlying sources and alternatives before any release asserting responsibility. The release authority cannot be the author.
- **Separate factual note.** Check its own purpose, audience and likely effects. It may follow Standard review only when authorized and free of Consequential features. If it is intended to inform a disruptive action, remains a public assessment or effectively identifies a suspect by implication, retain Consequential review. A person authorized to act must make any resulting decision.

See [evidence and judgment](../../../policy/AI-Use-Policy.md#3-evidence-and-judgment), [protection of people](../../../CTI-AI-2.md), [review and release](../../../CTI-AI-3.md) and the [product review record](../../../policy/Implementation-Records.md#product-review-record).
