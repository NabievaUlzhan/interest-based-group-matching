# Interview Guide: Second Round

| Document attribute | Value |
|---|---|
| Task | IBS-1 — User interviews |
| Purpose | Strengthen the evidence for the problem, as requested by the supervisor |
| Status | Prepared; no second-round interview has been conducted yet |
| Prepared on | 17 December 2026 |

## 1. What we need to find out

The first round covered four students (P1–P4). It did not record whether any of them had recently moved to a new city, and it included no organizer. The second round tests four assumptions:

| ID | Assumption | Evidence that supports it | Evidence against it |
|---|---|---|---|
| A1 | People miss offline activities because they cannot find suitable company | A specific recent activity was missed for this reason | The reason was time, money or low interest |
| A2 | Information about groups and activities is hard to find | The person searched several channels and still missed something relevant | One existing channel already works well |
| A3 | Shared interests matter when choosing a group | Interests influenced a real past choice | Friends, schedule or location decided it |
| A4 | Uncertainty about strangers stops people from attending | The person cancelled or avoided a real event for this reason | The person attends alone without difficulty |

## 2. Who to interview

Target: **8 new participants**.

| Type | Number | Why |
|---|---:|---|
| Moved to Astana within the last 12 months | 3 | Core audience, not identified in round one |
| First-year students | 2 | Core audience |
| Students who already attend clubs or events | 1 | May show that existing tools are enough |
| Club or event organizers | 2 | Show whether groups and events would be supplied |

Recruit through several clubs, courses or dormitories. Avoid close friends of the team, and do not choose only people who like the idea.

## 3. Rules

- Say that participation is voluntary and that the person may skip any question or stop.
- Ask permission to take notes. Ask separately before recording audio.
- Use an ID (P5, P6, …). Do not write names, contacts or exact addresses in the repository.
- Keep raw notes in private team storage. Commit only anonymized summaries.
- Ask about real past events. Do not describe our platform before the last question.
- Plan 15–20 minutes. One person asks, another takes notes.

## 4. Questions

Interview in the language the participant prefers. Russian wording is provided.

### For students and newcomers

| No. | Question | Вопрос на русском | Tests |
|---:|---|---|---|
| 1 | What do you study or do, and how long have you lived in Astana? | Чем вы занимаетесь и как давно живёте в Астане? | Profile |
| 2 | Tell me about the last time you wanted to do something offline with other people. What happened? | Расскажите о последнем случае, когда вы хотели сходить куда-то или чем-то заняться с другими людьми. Как всё прошло? | A1 |
| 3 | How did you look for people or an activity? Can you show me or list the steps? | Как вы искали людей или мероприятие? Можете показать или перечислить шаги? | A2 |
| 4 | Was there something you wanted to attend but did not? What was the main reason? | Было ли что-то, куда вы хотели пойти, но не пошли? Какая была главная причина? | A1, A4 |
| 5 | Think of the last group or club you joined or rejected. How did you decide? | Вспомните последнюю группу или клуб, куда вы вступили или решили не вступать. Как вы принимали решение? | A3 |
| 6 | Have you gone to an event where you knew nobody? What was it like? If not, why? | Ходили ли вы туда, где никого не знали? Как это было? Если нет, почему? | A4 |
| 7 | What works well in the way you find people or events now? | Что вам нравится в том, как вы сейчас находите людей или мероприятия? | Counter-evidence |
| 8 | Is there anything important I did not ask? | Есть ли что-то важное, о чём я не спросил(а)? | Open |

### For organizers

| No. | Question | Вопрос на русском |
|---:|---|---|
| 1 | Tell me about the last activity you organized. | Расскажите о последнем мероприятии, которое вы организовали. |
| 2 | How did people find out about it and register? | Как люди узнали о нём и как записывались? |
| 3 | How many registered, and how many came? How do you know? | Сколько человек записалось и сколько пришло? Откуда вы это знаете? |
| 4 | What took the most effort? | Что потребовало больше всего усилий? |
| 5 | Have you tried other tools? Why did you keep or leave them? | Пробовали ли вы другие инструменты? Почему остались на них или отказались? |

Useful follow-ups: "Can you give an example?", "What did you do next?", "Why was that important?"

## 5. Note template

Copy this block for each interview. Fill it in on the same day.

```text
ID:                      Date:                 Format: in person / call
Participant type:        Time in Astana:
Interviewer:             Note taker:
Consent to notes: yes/no   Consent to audio: yes/no

Last real situation described:
Steps and tools used:
Main obstacle, in the participant's meaning:
What already works well:
Short quote (only with permission):

A1: supports / against / no evidence. Reason:
A2: supports / against / no evidence. Reason:
A3: supports / against / no evidence. Reason:
A4: supports / against / no evidence. Reason:
Anything unexpected:
```

## 6. Analysis

1. Two team members mark A1–A4 separately from the notes, then discuss differences.
2. Report counts, for example "5 of 8", not percentages. The sample is small.
3. Include evidence against each assumption.
4. Report newcomers, students and organizers separately.

**Decision rule, set before interviewing.** It applies to the six non-organizer interviews:

| Participants supporting the assumption with a real example | Action |
|---|---|
| 4–6 | Keep the assumption as a supported need |
| 2–3 | Keep it as uncertain and test it with the prototype |
| 0–1 | Remove the claim, or reconsider features that depend on it |

These thresholds guide team decisions. They are not statistical proof.

## 7. Completion checklist

- [ ] At least 8 new interviews completed, including 3 newcomers and 2 organizers
- [ ] Original notes kept privately for every participant
- [ ] Anonymized summaries P5–P12 added to `interviews.md`
- [ ] Results for A1–A4 reported, including counter-evidence
- [ ] Problem statement and requirements updated where the evidence changed them
