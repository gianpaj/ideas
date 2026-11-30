# Signed-in walkthrough coverage

Observed on 2026-11-18 UTC in an approved mentor account with both modes
available. Desktop CSS viewport 1440 × 1000. Captures retain the original
2880 × 2000 pixel dimensions. Opaque rectangles cover account identifiers,
request titles, requester identities, and private request descriptions.
Request detail links use a route pattern to omit private request IDs.

| Route or view | Observed state | Evidence | Side effect or limit |
| --- | --- | --- | --- |
| [Mentor dashboard](https://www.codementor.io/m/dashboard) | Mentor mode, Online, Open requests in sidebar | [Open requests](screenshots/01-open-requests.png) | Starting mode and presence recorded |
| [Open requests](https://www.codementor.io/m/dashboard/open-requests?expertise=related) | Sidebar defaults to Related. Rows have type, skills, interest count, age and budget. | [01 Open requests](screenshots/01-open-requests.png) | Read-only navigation. The account's initial list is a sample. |
| Filter panel | Expanded at the same URL. Related or Other expertise, request category, session rate and freelance budget. It showed 15 blocked expertise entries for this account. | [02 Filter panel](screenshots/02-filter-panel.png) | No timezone control in the expanded panel |
| Block expertise editor | Edit opened an editor on the feed URL. Its help text says blocking an expertise hides related requests. | Rendered editor copy | Opened and exited without changing the block list. |
| [Category filter](https://www.codementor.io/m/dashboard/open-requests?expertise=related&request_type=one_on_one) | Selected 1:1 Live Help. The observed request rows narrowed to one. | [03 Category active](screenshots/03-live-help-filter.png) | URL changed immediately. The sponsored Arc card stayed visible. |
| [Rate filter](https://www.codementor.io/m/dashboard/open-requests?expertise=related&request_type=one_on_one&session_rate=120) and [removing Related](https://www.codementor.io/m/dashboard/open-requests?request_type=one_on_one&session_rate=120) | Retained the $120 hourly minimum and 1:1 category. Removing Related broadened the list from one matching row to three. | Verified URL and loaded rows | Sidebar returned to original Related view. Other filter thresholds and the combination rules were not exercised. |
| Live Help detail, `/m/dashboard/open-requests/{request-id}` | Open request with client timezone and offset, hourly budget, troubleshooting category, and expected duration | [04 Live request](screenshots/04-live-request.png) | Read-only navigation. Report & hide was visible. |
| Interest message on the live request | 0/300 empty, 98/300 after typing a test message, 0/300 after clearing and reloading | [05 Draft](screenshots/05-proposal-draft.png), [06 Cleared on reload](screenshots/06-proposal-cleared.png) | The baseline and cleared captures match pixel for pixel. Submit was left untouched. |
| [My Interested Requests](https://www.codementor.io/m/dashboard/open-requests?interested=1) | Separate list of existing requests with a Back to Open Requests control | [07 Interested requests](screenshots/07-interested-requests.png) | Opened after clearing the draft. No new proposal was sent. |
| Freelance detail, `/m/dashboard/open-requests/{request-id}` | Open request with timezone, fixed budget, project overview, delivery date and deliverables. Same interest composer. | [08 Freelance request](screenshots/08-freelance-request.png) | Read-only navigation |
| Long-term detail, `/m/dashboard/open-requests/{request-id}` | Open request with timezone, hourly budget, tutoring category and estimated session length. Same interest composer. | [09 Long-term request](screenshots/09-long-term-request.png) | Read-only navigation |
| [Mentee dashboard](https://www.codementor.io/u/dashboard) | Mentee mode after switching through the sidebar. Post request opened a three-choice dialog on the dashboard. | [10 Request type chooser](screenshots/10-mentee-request-types.png) | Temporarily switched modes. Returned to Mentor and verified Online. |
| [Live help form](https://www.codementor.io/mentorship/new) | Help category, summary, description, and 2–6 tags. Rendered later step lists session type, duration and 15-minute budget. | [11 Mentorship form](screenshots/11-mentorship-form.png) | Opened blank intake. Later-step fields were read in the rendered page. |
| [Freelance form](https://www.codementor.io/freelance-jobs/new) | Work category, project type, summary, description, deliverables and 2–6 tags. Rendered later step lists a deadline and USD budget. | [12 Freelance form](screenshots/12-freelance-form.png) | Opened blank intake. Later-step fields were read in the rendered page. |
| [Code review form](https://www.codementor.io/code-reviews/new) | Review category, summary, description, and 2–6 tags. Rendered later step lists duration, deadline and 15-minute budget. | [13 Code review form](screenshots/13-code-review-form.png) | Opened blank intake. Later-step fields were read in the rendered page. |
| Pro and featured request offers | Rendered third step offers paid upgrades and a limited-access path | Rendered form copy | Offer selection and payment untested |
| Publication, proposal delivery and fulfillment | Submission boundaries reached | [Help Center describes what a client sees](https://support.codementor.io/en/articles/4224769) | A live submission would contact a real client or publish a request. Chat, sessions, escrow and notifications were outside the walkthrough. |

The account returned to Mentor mode with Online status and the original Related feed. The public and
signed-in visits used separate browser tabs. No authentication export was
created.
