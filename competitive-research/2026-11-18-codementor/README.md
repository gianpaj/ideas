# Codementor teardown

Observed on 2026-11-18 with an approved mentor account that could switch to
mentee mode.

Codementor puts open mentorship and freelance requests in a single mentor feed.
A mentor filters the list, opens a request, and writes a short introduction on
the detail page. The detail shows the client's timezone, but a mentor has to
open the request to see it. The expanded feed filters had no timezone control.
[Open requests](signed-in/screenshots/01-open-requests.png) ·
[Filter panel](signed-in/screenshots/02-filter-panel.png) ·
[Request detail](signed-in/screenshots/04-live-request.png)

## Mentor workflow

1. **Scan Open requests.** Each row shows a title, request type, skill tags,
   interest count, age, and expected budget. Live and long-term requests show
   an hourly rate. Freelance jobs show a project amount. The feed includes a
   refresh control and a separate My Interested Requests view. Some requests
   in the tested account's feed were more than a year old.
2. **Narrow the list.** The sidebar opens the feed with Related selected. The
   filter panel offers Related or Other expertise, 1:1 Live Help, Long-term,
   Freelance Job, minimum session rate, and minimum freelance budget. The
   blocked-expertise editor says blocked skills are excluded from the feed. Selecting 1:1
   Live Help and a $120/hour minimum updated the list and URL immediately.
   Removing Related while keeping the other two filters increased the visible
   matching rows from one to three in this visit.
3. **Read the request.** The detail shows the client's named timezone and UTC
   offset, expected budget and status. The live example showed the kind of help
   and expected session length. The freelance example showed a project
   overview, completion date and deliverables. The long-term example showed
   the kind of help and session length.
4. **Write an interest message.** The inline composer asks for one or two
   sentences about relevant experience or questions. It displays a 50-character
   minimum, a counter out of 300 and a Submit button. The counter reached
   98/300 with a test draft and returned to 0/300 after clearing and reloading.
   Codementor's documentation says clients see interested mentors with their
   messages, and mentors can follow up by direct message.
   [Proposal draft](signed-in/screenshots/05-proposal-draft.png) ·
   [Codementor's interest-message instructions](https://support.codementor.io/en/articles/4224769)

The list is useful for screening by skill and price, but timezone screening
takes an extra click per candidate. The reviewed request details showed a
timezone label and offset. They did not show a weekly availability grid.
[Filter panel](signed-in/screenshots/02-filter-panel.png) ·
[Live request](signed-in/screenshots/04-live-request.png)

## Mentee intake

Post request opens three entries in the signed-in dashboard. Each entry starts
with a description and asks for two to six skill tags. Recommended tags appear
below the tag input. The forms collect the type of work separately from the
technical skills.
[Request type chooser](signed-in/screenshots/10-mentee-request-types.png)

| Entry | Categories visible in the form | Terms shown in the next step |
| --- | --- | --- |
| [Get Live Help](signed-in/screenshots/11-mentorship-form.png) | Troubleshooting, debugging, tutoring, and a free-text option | One-off or long-term, expected duration, budget per 15 minutes |
| [Post a Freelance Job](signed-in/screenshots/12-freelance-form.png) | Web, mobile, desktop, DevOps, or a free-text option. A second field distinguishes new project, existing project, debugging, and assignment. | Completion date and total USD budget. The form displayed a $100 to $4,000 range. |
| [Get Code Reviewed](signed-in/screenshots/13-code-review-form.png) | Coding style, code smell, overall architecture, security audit, and a free-text option | Expected duration, completion date, and budget per 15 minutes |

Code review has its own intake and dashboard section. It was absent from the
Open requests category choices, so its distribution to mentors remains
unverified. The rendered request pages offered paid Pro and featured-request
options alongside a limited-access path. The visit reached the form and read
the displayed later-step fields. It did not progress a request to submission
or exercise the paid options.
[Signed-in coverage](signed-in/coverage.md)

## Requirements for our version

The tracked requirements are a mentor feed with timezone filtering, an external
API and MCP tools for listing and filtering requests and sending proposals, and
mentee MCP tools for submitting correctly categorized requests. Codementor's
intake illustrates three distinct inputs worth tracking when defining our
categories: service type, kind of help, and technical skills. The choice of
timezone versus working-hour overlap and the category taxonomy are open.
[Developer mentorship marketplace](../../developer-mentorship-marketplace/README.md)

## Access and verification

The walkthrough exercised feed navigation, category and rate filtering,
request detail, the unsent proposal draft, My Interested Requests, and the
mentee request chooser. Mentor mode and Online status were restored. Proposal
delivery, matching, notification behavior, request publication and payment
were untested. Codementor API or MCP availability was outside this browser
walkthrough.

[Signed-in coverage and evidence](signed-in/coverage.md) ·
[Public walkthrough](public/coverage.md)
