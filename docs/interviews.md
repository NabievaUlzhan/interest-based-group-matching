# User Interviews

> **Status, December 2026:** round one has four student interviews (P1–P4). Round two, requested by the supervisor, has three of four planned interviews: two organizers (P5, P6) and one first-year student who moved from another city (P8). The interview with a person who moved from another country (P7) has not been conducted yet. Round-two results are in Section 7.

## 1. Research Purpose

The purpose of the interviews is to explore how university students meet new people, discover communities, and participate in offline activities based on shared interests. The findings are intended to help identify user needs and inform the requirements for the proposed platform, which aims to connect students with compatible groups and support the organization of offline social activities.

The interviews focus on students' experiences of meeting people, difficulties finding individuals with similar interests, methods of discovering activities, barriers to participation, and suggestions for improving the process.

## 2. Interview Methodology

The study uses a semi-structured interview format based on five core questions:

1. How did you meet new people when you first started university?
2. Did you experience any difficulties finding friends or people with similar interests?
3. How do you usually find groups, communities, or offline activities?
4. Can you describe a situation when you wanted to join an activity but could not find suitable people?
5. What would make it easier for you to meet people with similar interests and join offline activities?

Four anonymous participant labels (P1–P4) are used to protect privacy. Participant descriptions contain only general information relevant to the research.

The interview summaries should reflect the participants' actual responses. Dates, participant types, and reported experiences must be checked against the original interview notes. Responses may be paraphrased, provided that their original meaning is preserved.

The analysis distinguishes between recurring observations, individual experiences, and proposed design recommendations.

## 3. Interview Summaries

### P1 — First-Year Student

**Date:** 18 October 2026

The participant described meeting people through classes and group assignments. Although these situations provided opportunities to make acquaintances, finding people with similar hobbies remained a challenge. Information about social activities was encountered through different communication channels, making relevant announcements easy to miss.

The participant's experience concerning a gaming event illustrates a potential difficulty in finding companions with similar interests. A centralized activity listing and interest-based group discovery could help users find relevant activities and potential participants.

**Potential design implication:** Interest-based discovery and centralized activity information.

### P2 — Student Interested in Technology

**Date:** 18 October 2026

The participant described meeting people through laboratory classes and academic projects. Finding potential collaborators with similar interests, experience levels, and schedules could be challenging. Information about communities and activities was obtained through messaging platforms, social networks, and personal contacts.

The participant's experience with finding people to prepare for a programming event illustrates the practical difficulties of coordinating individuals with similar goals. In addition to shared interests, potential participants may need compatible schedules and a clear understanding of a group's purpose.

**Potential design implication:** Interest-based group filters, group creation, and clear information about planned activities.

### P3 — Student Interested in Social Activities

**Date:** 21 October 2026

The participant's experience highlighted the uncertainty that can arise when joining activities involving unfamiliar people. Although lectures and university activities provided opportunities to meet others, participating in activities outside an established social circle could be more difficult.

The example of a board-game evening illustrates a potential barrier: a student may be interested in an activity but feel uncertain about attending without friends or knowing the other participants.

**Potential design implication:** Clear event descriptions and accessible information about groups and their activities.

### P4 — Student Interested in Sports and Creative Activities

**Date:** 21 October 2026

The participant described meeting people through classes and shared activities. Finding individuals with similar interests was not always sufficient, as their schedules also needed to match. Information about activities was obtained through friends, social media, and university announcements.

The participant described an interest in attending a board-game evening but found it difficult to gather enough people who were interested and available at the same time. This experience illustrates the challenge of coordinating participants for offline social activities.

**Potential design implication:** Event listings with clear dates, times, and locations, together with functionality for creating activities and finding participants.

## 4. Cross-Interview Analysis

The interview records can be compared to distinguish needs that recur across participants from experiences specific to individuals. The table below summarizes the themes identified in the prepared interview summaries and their potential implications for the platform.

| Theme | Participants to compare | Potential design implication |
|---|---|---|
| Finding people with shared interests | P1, P2, P4 | Interest-based group discovery |
| Discovering activities through different channels | P1, P2, P4 | Centralized activity listings |
| Coordinating schedules and availability | P2, P4 | Clear event dates, times, and locations |
| Feeling comfortable joining unfamiliar groups | P3 | Detailed group and event descriptions |
| Finding enough participants for an activity | P2, P4 | Group and event creation functionality |

The participant assignments in this table are provisional and should be checked against the original interview notes.

### 4.1. Recurring Needs

The comparison should establish whether participants share difficulties in discovering relevant activities, finding people with similar interests, coordinating schedules, or joining unfamiliar groups.

If these themes are supported by the actual responses, they may indicate the following user needs:

1. **Interest-based discovery:** finding groups related to personal interests.
2. **Relevant recommendations:** receiving suggestions for potentially suitable groups.
3. **Centralized activity information:** discovering relevant activities without relying exclusively on multiple communication channels.
4. **Clear event information:** understanding an event's purpose, time, location, and participation conditions.
5. **Activity organization:** creating events and managing participation.

These needs have different levels of evidential support depending on the interview records. Proposed features should not automatically be treated as verified user requirements. Their status must be determined by reviewing the actual responses.

### 4.2. Individual Experiences and Disagreements

Individual experiences should be distinguished from observations shared by several participants. For example, uncertainty about joining an unfamiliar group may be specific to one participant, whereas difficulties coordinating schedules may be reported by multiple participants.

The prepared summaries describe different barriers: P1 focuses on discovering activities and finding companions, P2 emphasizes finding collaborators with compatible goals and schedules, P3 highlights uncertainty about joining unfamiliar social groups, and P4 focuses on coordinating participants for an activity.

These differences are not necessarily disagreements. A disagreement should be recorded only when participants express conflicting preferences or views about the same issue.

The available summaries do not establish whether any actual disagreements occurred. The original responses should therefore be compared before drawing conclusions about conflicting preferences. If no disagreements were identified, this should be reported explicitly.

## 5. Mapping User Needs to Functional Requirements

The following mapping uses the functional requirement IDs from the project's requirements specification. It identifies existing requirements that may address the needs explored in the interviews. The mapping itself does not prove that a need has been validated by participants.

| Potential user need | Related requirement | Proposed verification method |
|---|---|---|
| Find groups related to personal interests | **FR-05 — Browse interest groups** | Verify that users can browse groups and identify those matching their selected interests. |
| Receive relevant group suggestions | **FR-06 — Recommend groups** | Test whether recommendations are generated based on saved user interests. |
| Understand an event before joining | **FR-07 — View event information** | Verify that event information includes the required time, location, capacity, and organizer details. |
| Organize an offline activity | **FR-08 — Create/update own event** | Verify that an authorized organizer can create or update their own event. |
| Join or leave an activity | **FR-09 — Join/leave an event** | Verify that participation status updates correctly and event capacity is not exceeded. |
| Review planned participation | **FR-10 — View my registrations** | Verify that users can view their registrations for upcoming events. |

### 5.1. Evidence Status

The interview findings and design recommendations should be classified as follows:

- **Verified by interviews:** supported by actual participant responses.
- **Recurring observation:** independently reported by multiple participants.
- **Individual observation:** reported by one participant.
- **Assumption:** proposed by the research team but not yet supported by sufficient evidence.
- **Design recommendation:** a proposed solution derived from the analysis.

A requirement may be relevant to the project even if no participant explicitly requested it. In such cases, its justification should be documented separately, for example through project objectives, technical considerations, or the literature review.

## 6. Strength of Evidence and Second Round

Counts below are taken from the round-one summaries in Section 3. They are provisional until a team member compares each summary with the original notes. Round two (Section 7) adds evidence for the last three rows.

| Finding | Support in round one | Strength |
|---|---|---|
| Finding people with similar interests is difficult | 3 of 4 (P1, P2, P4) | Recurring, small sample |
| Information comes through several separate channels | 3 of 4 (P1, P2, P4). Only P1's summary says that announcements are easy to miss | Recurring; harm is less clear |
| Schedules are difficult to match | 2 of 4 (P2, P4) | Recurring, small sample |
| Joining unfamiliar people feels uncertain | 1 of 4 (P3) | Individual observation |
| Recent arrivals in a new city have this problem | Not recorded for any participant | **No evidence in round one.** Round two: P8, who moved from another city (Section 7) |
| Organizers would create groups and events | No organizer interviewed | **No evidence in round one.** Round two: P5 and P6 describe how they organize now; neither was asked about using a new platform |
| People would use a separate platform for this | Not asked directly | **No evidence yet**; not asked in round two either |

### 6.1. Record check for round one

Original notes stay in private team storage. The person who conducted the interview completes this table.

| Participant | Original notes available | Summary matches notes | Checked by, date |
|---|---|---|---|
| P1 | To be confirmed | To be confirmed | — |
| P2 | To be confirmed | To be confirmed | — |
| P3 | To be confirmed | To be confirmed | — |
| P4 | To be confirmed | To be confirmed | — |

If the notes for a participant cannot be found, the summary must not be used as evidence.

### 6.2. Second round

The second round planned 4 new interviews: 2 club or event organizers, 1 person who moved to Astana from another country and 1 first-year student. Three were conducted (Section 7); the interview with a person from another country (P7) remains. Participant types, questions, the note template and decision rules are in the [interview guide](interview-guide.md).

## 7. Second Round (December 2026)

### 7.1. Method

A shortened written version of the questions in the [interview guide](interview-guide.md) was sent through a messenger; the exact questions are listed in the guide under "Questions sent in round two". The question about choosing a group (A3) was not included. Participants answered in Russian: some in text messages and some in voice messages, which the team transcribed into text. Each participant agreed that the answers may be used anonymously in the project report. This differs from the guide, which planned live 15–20 minute conversations: answers in a messenger allow no follow-up questions during the interview, but they keep the participant's own words. The original answers, including voice messages, are kept privately by the team and are not committed to this repository. Names, contacts and the names of student organizations are omitted.

| ID | Participant type | Answers received | Format |
|---|---|---|---|
| P5 | Organizer: team lead of a student organization that runs quizzes, team-building and other student events (about 1.5 years) | December 2026 | Messenger (text or voice) |
| P6 | Organizer: team lead of event volunteers at the university (about 1 year) | December 2026 | Messenger (text or voice) |
| P7 | Moved to Astana from another country | Not conducted; no participant found yet | — |
| P8 | First-year student who moved to Astana from another city in September 2026 | December 2026 | Messenger (text or voice) |

### 7.2. Summaries

#### P8 — First-Year Student, Moved from Another City

The participant moved to Astana about four months ago. He recently wanted to go ice skating and suggested it to classmates. They agreed at first, but one had a deadline, one went home for the weekend and one did not reply. He did not go alone, so he did not go at all. A beginner volleyball session was missed for the same reason. He named the main reason directly: there was nobody to go with.

He finds activities through the stream's Telegram chat, Instagram accounts such as a city events page, and university mailings. In the general chat there are so many messages that an event is often over before he reaches it, and he admits that he hardly reads university mailings. He has never gone to an activity where he knew nobody: he expects that everyone else already knows each other and he would stand alone. In his home city he had friends to go out with; in Astana he does not have such a circle yet. What works now is an invitation from classmates: if someone is already going, he will go too. He added that it would help to see who else is going.

#### P5 — Organizer of Student Events

The participant has led a student organization for about 1.5 years. The last event was a quiz for teams of five to six people in a university classroom. It was announced in the organization's Telegram chat and forwarded by group leaders to stream chats. Registration was through a Google Form where a person could name a team or write that they were looking for one.

About 50 people registered and about 35 came. Attendance is checked manually against the form at the entrance; some people cancel at the last moment and some do not come and do not write. Most effort goes into gathering people, reminding them, and answering the same private questions: where, at what time, and whether one can come alone without a team. People who come alone are assigned to teams on the spot by the organizer. A Telegram registration bot was tried and abandoned because nobody could maintain it. New people mostly learn about events from friends or stream chats; according to the organizer, they worry that everyone else will come with their own company. He suggested that people without a team could find teammates before the event.

#### P6 — Organizer of Event Volunteers

The participant has led university event volunteers for about a year. For the last event, a conference, 20 volunteers were needed. Requests are posted in the volunteers' Telegram chat, and the first people to reply are selected. More than 40 people applied, so there were not enough places, and almost everyone selected came (one or two did not). Students are motivated because volunteering gives points for the social GPA. Most effort goes into assigning tasks and recording who actually worked so that points are counted. No other tools were tried: the chat works. New people find the chat through friends or curators, and the organizer sees no problem with attracting new people.

### 7.3. Results by Assumption

✅ supports with a real example; ❌ contradicts; ⚪ no evidence.

| Assumption | P8 | Round one | Organizers | Result |
|---|---|---|---|---|
| A1. People miss offline activities because they cannot find suitable company | ✅ skating and volleyball missed; "nobody to go with" named as the main reason | P1, P2, P4 | P5: some people come alone and need a team | Supported: 4 of 5 students. The strongest evidence so far |
| A2. Information about groups and activities is hard to find | ✅ events lost in a busy chat; mailings not read | P1, P2, P4 | P5 ✅ several chats plus a form, manual work; P6 ❌ one chat is enough | Supported for students (4 of 5). For organizers it depends on the activity |
| A3. Shared interests matter when choosing a group | ⚪ not asked in round two | Not recorded | ⚪ | No evidence yet. Must be tested in the recommendation evaluation |
| A4. Uncertainty about strangers stops people from attending | ✅ never goes where he knows nobody | P3 | P5 ✅ newcomers ask whether they can come alone; P6 ❌ no problem with new people | Partly supported: 2 of 5 students, and one organizer reports it |

**Organizers.** P5 confirms the problem from the organizer's side: several channels, manual registration, about 30% of registered people did not come, and newcomers are uncertain about coming alone. P6 contradicts it: one chat is enough and demand exceeds places. The difference is explained by motivation: P6's volunteers receive social GPA points, while P5's events are voluntary leisure. This suggests that the platform is more relevant to voluntary interest-based activities than to activities with external rewards.

### 7.4. Implications

| Finding | Effect on the project |
|---|---|
| Users go when they know that someone else is going (P8), and newcomers fear coming alone (P5, P8) | Consider showing the number of registered participants on an event page (FR-07). Showing names needs a privacy decision (NFR-04) |
| Some people register as "looking for a team" (P5) | Consider an option to mark "coming alone / looking for company" at registration. Needs a scope decision |
| About 50 registered, about 35 came (P5) | Supports a clear registration status and an easy cancellation (FR-09, FR-10). Reminders remain outside the MVP |
| One chat already works for volunteers (P6) | Volunteering with social GPA points is not a target use case. Record existing chats as the current process in the comparison |
| No interview with a person from another country yet | The claim about international newcomers remains unsupported |

### 7.5. Limitations of Round Two

Three participants, two of them organizers, add evidence but do not show how common the problem is. Answers in a messenger did not allow follow-up questions, and the question about choosing a group (A3) was not asked. P8 moved from another city in Kazakhstan, not from another country. Round-one summaries are still to be checked against the original notes (Section 6.1).

## 8. Limitations

The study is exploratory. It includes seven participants: five students (P1–P4, P8) and two organizers (P5, P6). They cannot represent the experiences of the entire student population, and no person who moved from another country has been interviewed yet.

The reliability of the findings depends on the accuracy and completeness of the interview records. Summaries written in the researcher's own words are acceptable when they preserve the participants' intended meaning.

Recurring observations must be distinguished from individual experiences. A problem reported by one participant should not be presented as a general student need without additional evidence.

Similarly, assumptions and proposed features must not be presented as verified findings. The available summaries do not independently establish whether disagreements occurred or whether every proposed feature is necessary.

These limitations should be considered when interpreting the results and translating them into functional requirements.

## 9. Conclusion

The interviews explore how university students meet people with similar interests, discover offline activities, coordinate schedules, and participate in social groups. The analysis considers both recurring challenges and individual experiences that may affect students' willingness or ability to join activities.

Round two strengthens the evidence that students miss activities because they have no company (A1) and that information is scattered (A2), and shows that one organizer does not have these problems (P6). The findings can inform the evaluation of existing functional requirements, including group discovery (FR-05), group recommendations (FR-06), event information (FR-07), event creation (FR-08), event participation (FR-09), and registration management (FR-10).
