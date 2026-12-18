# Interest-Based Group Matching and Offline Social Activities

## Project Overview

This project focuses on the development of a web platform that helps people discover communities based on shared interests and find offline social activities to participate in.

The project is motivated by the challenges people may face when entering university, moving to a new city, or trying to build new social connections.

## Problem Statement

Finding people with compatible interests and coordinating face-to-face activities can involve fragmented channels and manual communication. The proposed platform would bring interest profiles, group discovery, explainable suggestions, and event participation into one place. The extent of these difficulties and the usefulness of the proposed solution require user research and evaluation; they are not established findings in this README.

## Project Aim

To design and develop a web platform that supports interest-based group discovery and participation in offline social activities.

## Project Objectives

- Investigate the needs and challenges of potential users.
- Review existing platforms and related research.
- Define the initial functional and non-functional requirements.
- Design the platform architecture and user interface.
- Develop and test the platform based on the finalized requirements.
- Evaluate the platform using appropriate testing and user feedback.
- Develop and evaluate an interest-based group ranking mechanism.
- Integrate the frontend, API, database, and event module, including authentication and authorization controls.

## Target Users

- University students
- People who have recently moved to a new city
- People looking for communities with shared interests
- Organizers of offline social activities

## Expected Outcomes

The intended outcome is an integrated working web prototype with interest-aware group discovery, event creation and editing, and event registration (RSVP). Supporting deliverables should include requirements, architecture and UI documentation, documented tests and evaluation results, and reproducible setup instructions. These are project goals, not a claim that the application or its evaluation is complete.

## Preliminary MVP Scope

The scope below follows the [project proposal](docs/proposal.md) and is **pending supervisor approval**. The final scope will be determined after further research and consultation with the project supervisor.

| Proposed MVP | Excluded from the first prototype |
| --- | --- |
| Web registration, login, and profile management | Native iOS/Android applications |
| Selection and modification of personal interests | Paid ticketing and online payments |
| Group discovery and explainable interest-based ranking | Large-scale machine learning personalization |
| Offline event listing, creation, editing, and RSVP | Real-time chat and video meetings |
| Security controls and test coverage | Third-party identity verification |

The [initial architecture](docs/architecture.md) also describes group joining and event registration/cancellation as separate actions: joining a group does not register the user for an event. Organizer eligibility, private-group approval, leaving groups, waitlists, and cancellation rules still require scope decisions. Prototype examples do not establish final product policies.

## Proposed Technologies

| Component | Proposed Technology / Current Use |
|---|---|
| Frontend | React, TypeScript; Vite proposed as the build tool |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL |
| Data access and migrations | SQLAlchemy, Alembic |
| Authentication | JWT and Argon2 password hashing |
| Group ranking | TF-IDF with cosine similarity; Jaccard as a baseline |
| UI/UX Design | Figma (existing design and clickable prototype linked below) |
| Testing | Pytest, Postman (proposed; no executable test suite on `main`) |
| Version Control | Git and GitHub (in use) |

The application stack is **preliminary**, documented in the [initial architecture](docs/architecture.md) and the [technology comparison](docs/technology-comparison.md). It may be revised during requirements analysis and system design. Application dependencies and versions are not yet pinned in runnable project configuration.

## Team Members

| Team Member | Preliminary Responsibility |
|---|---|
| Arstanbek Fariza — Backend Developer | Database design, REST API, authentication, and group ranking |
| Yerzhan Syndaly — Frontend Developer | React/TypeScript user flows, responsive views, UI/UX design, interest selection, group/event screens, and API integration |
| Nabieva Ulzhan — Full-stack Developer / QA | Event CRUD and RSVP workflow, integration, test planning, automation, and execution |

Interviews, literature analysis, diagrams, documentation, reviews, and supervisor meetings are shared responsibilities. Individual responsibilities follow the preliminary proposal and may be adjusted as the scope and requirements become clearer.

## Current Project Stage

**Stage:** Research, planning, and preliminary system/UI design. Application implementation has not started on `main`.

| Area | Status on 18 December 2026 |
| --- | --- |
| Documentation | The documents listed below are merged into `main`. Merged does not mean approved by the supervisor. |
| Literature review | 14 sources analysed from abstracts and publication records. The full texts have not yet been read. |
| User research | Round one: four student interviews. Round two, requested by the supervisor: two organizers and one first-year student who moved from another city; an interview with a person from another country is still planned. |
| Matching algorithm | TF-IDF with cosine similarity is planned, with Jaccard as the baseline. The evaluation protocol (dataset, relevance ratings, metrics and decision rule) is defined in the evaluation plan, Section 8. No evaluation has been run. |
| UI design | A clickable Figma prototype exists. It uses fictional data and preset transitions. |
| Application | Frontend, backend, database, automated tests, and deployment are not implemented. |

## Project Documentation

| Document | Content |
| --- | --- |
| [Proposal](docs/proposal.md) | Problem, aim, objectives, and MVP scope |
| [User interviews](docs/interviews.md) | Interview method, summaries of two rounds, results by assumption, and limitations |
| [Interview guide](docs/interview-guide.md) | Questions and rules for the second interview round |
| [Literature review](docs/literature-review.md) | Analysis of 14 research sources (abstract level) |
| [Existing systems](docs/existing-systems.md) | Comparison of Meetup, Discord, BFF, and Eventbrite |
| [Technology comparison](docs/technology-comparison.md) | Alternatives and reasons for the proposed stack |
| [Requirements](docs/requirements.md) | Functional and non-functional requirements |
| [User flows](docs/user-flows.md) | Main user journeys and UI requirements |
| [Architecture](docs/architecture.md) | Components, data model, and security design |
| [Evaluation plan](docs/evaluation-plan.md) | Functional tests and matching algorithm evaluation |
| [Risks and milestones](docs/project-management.md) | Risk register and proposed schedule |
| [Prototype documentation](prototype/README.md) | Screen inventory, walkthroughs, and exports |
| [Branching workflow](docs/branching-workflow.md) | Team rules for branches, commits, and reviews |

| Diagram | Editable source | Readable export |
| --- | --- | --- |
| System context | [Mermaid](diagrams/system-context.mmd) | [SVG](diagrams/exports/system-context.svg) |
| Use cases | [Mermaid](diagrams/use-case.mmd) | [SVG](diagrams/exports/use-case.svg) |
| Components | [Mermaid](diagrams/component.mmd) | [SVG](diagrams/exports/component.svg) |
| Entity relationships | [Mermaid](diagrams/er-diagram.mmd) | [SVG](diagrams/exports/er-diagram.svg) |

## Figma Design and Prototype

- [Figma Design — existing editable source](https://www.figma.com/design/rZJZOEB9oiLOJdmFGq1ZS6/Interest-Based-Social-Platform-%E2%80%94-UX-Prototype)
- [Figma Prototype — start at Welcome](https://www.figma.com/proto/rZJZOEB9oiLOJdmFGq1ZS6/Interest-Based-Social-Platform-%E2%80%94-UX-Prototype?node-id=3-186&starting-point-node-id=3%3A186&scaling=scale-down&content-scaling=fixed)
- [Prototype UX documentation, screen inventory, walkthroughs, and desktop exports](prototype/README.md)

The file is titled **Interest-Based Social Platform — UX Prototype**, with **CommonGround** used as a working product name. Both Figma links were opened during README preparation on 24 October 2026. Access remains subject to the file owner's sharing permissions. The prototype uses fictional examples and preset screen transitions; it is a design demonstration, not a runnable application.

## Setup, Run, and Tests

There is no runnable application code, dependency manifest, or executable test suite on this `main` snapshot. **Setup, execution, and testing instructions will be added after implementation**, when the actual prerequisites, configuration, commands, and test environment can be verified. Use the documentation and Figma links above to review the current project artifacts.

## Project Management

GitHub is used for source code management, documentation, and team collaboration. YouTrack is used to manage tasks and monitor project progress.

- [GitHub repository](https://github.com/NabievaUlzhan/interest-based-group-matching)
- [GitHub pull requests](https://github.com/NabievaUlzhan/interest-based-group-matching/pulls)
- [YouTrack — Interest-Based Social Platform project issues](https://interest-based-group-matching.youtrack.cloud/issues/IBS)
- [IBS-12 — S3. Write Project README and Project Documentation Overview](https://interest-based-group-matching.youtrack.cloud/issue/IBS-12)
- Branching workflow: [docs/branching-workflow.md](docs/branching-workflow.md)

## Repository Structure
| Folder | Content |
| --- | --- |
| `docs/` | Project documentation |
| `diagrams/` | Diagram sources and exports |
| `prototype/` | Prototype documentation and screen exports |
| `tests/` | Reserved for automated tests; currently empty |

## Academic Information

- **University:** Astana IT University
- **Program:** Software Engineering
- **Group:** SE-2424
- **Supervisor:** Alshynov Shyngys Kairatuly
