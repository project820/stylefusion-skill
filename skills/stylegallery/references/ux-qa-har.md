# Exploratory UX QA and HAR

This procedure adapts the StyleGallery author's public [QA post](https://www.threads.com/@iyen.io/post/Dd0qRiUmn4b) and [project-specific follow-up](https://www.threads.com/@iyen.io/post/Dd02OWvGjAy). It complements StyleGallery guides. It does not authorize implementation or production mutations.

## Prepare and map

Inspect known environment/account information before asking for missing essentials. Record target build/environment, test date/timezone, browser, actual viewport/zoom, QA role/access, baseline network and induced conditions. Begin actual HAR capture before login when supported; record gaps otherwise.

Explore rendered screens through ordinary UI paths: click, type, scroll, observe. DOM/accessibility trees assist but do not replace visual inspection. Do not skip journeys through API/DB calls or guessed URLs; testing a discovered deep link is separate. Use tools within documented capabilities.

Create both a screen inventory and J01-style journey map. Each journey records purpose, entry, actions/branches, observable successful end state, prerequisites/data and coverage status. Include subordinate menus, cancellation, back and re-entry.

Start at a normal desktop size, then check narrower desktop; include mobile when supported or material. Record actual dimensions rather than asserting generic responsive coverage.

## Three passes

1. Observe whether a first-time user can identify location, status, important information, actions and consequences. Record where inference or memory is required.
2. Complete journeys through before-action, acknowledgement, processing, success/failure and revisit. Verify durable results when relevant, not just clicks.
3. Exercise mistakes/interruption/recovery within scope: empty/invalid/long input, cancel/Esc/back, unsaved departure, reload, duplicate submission, search/filter reset, long content, failed media and retry. Include IME Enter and focus/keyboard paths.

Check visibility, truthful loading, layout stability, action hierarchy, empty/error distinctions, validation, recovery, save/confirm meanings, navigation context, wording, responsive accessibility and perceived performance. Record observed layout movement and its consequence; do not invent CLS or pixel measurements. Repeated requests alone are not UX defects.

Add project-specific omissions found during the run: ownership, revisions, concurrent saves, attachment limits, persistence scope or expiry where relevant. Time tests use an authorized isolated clock fixture/test environment; the author's clock example does not authorize changing the host clock. Offline/slow/session-failure cases require safe supported controls. Separate induced from natural failures and restore temporary conditions.

## Evidence and test boundaries

- Map journey start/end times to real HAR filenames. Record relevant request time, method, path, status and duration when available. Do not subtract unsynchronized client/server clocks.
- Export and inspect actual HAR structure/request intervals before claiming success. Mark missing segments; a network summary is not a HAR.
- Name screenshots by journey/issue and capture meaningful before/after states. Use trace/video for transient behavior when available; one still image cannot fully prove temporal behavior.
- Connect screen observations to requests; 2xx alone does not prove correct UI completion.
- Redact secrets/PII from headers, URLs/query strings and request/response bodies, as well as screenshots/traces. Keep raw HAR files, traces and screenshots outside the repository with restricted access. Never commit them.
- State tool limitations plainly; never fabricate artifacts or relabel summaries as captures.

Use identifiable QA-owned data; preserve others' work. External messages, payments, publication or permission changes need specific authorization or isolated test equivalents. Report a blocked last step as blocked, not completed. List created, cleaned and retained data when finishing.

## Issue records

Each UX-001-style record includes classification, severity, journey/location, conditions, actual reproduction steps, observed result, expected experience, concrete impact, reproducibility, evidence paths/timestamps, separately labelled cause hypothesis, proposed improvement and observable acceptance criteria.

P0 means serious actual/imminent harm: stop the risky action and report. P1 blocks a core journey with little workaround. P2 causes meaningful confusion, delay or repeated effort. P3 covers smaller readability/consistency defects. Do not set an issue-count quota or disguise taste as a defect. Group repeated instances of one cause; preserve different failure causes. Do not describe inferred user reactions as observed interviews.

Link substantive recommendations to actually read StyleGallery paths/versions and explain relevance. If no applicable guide was found, label local reasoning instead of attaching an unrelated citation.

## Final report

1. Explain the largest barriers; distinguish functional failures from difficult-but-functional journeys.
2. Provide screen/journey inventory and coverage for normal completion, pending, empty, validation/error/retry, cancel/back/leave, reload/re-entry, narrow/mobile and evidence.
3. Provide severity/journey issue summary and detailed findings.
4. Explain repeated UX patterns supported by multiple observations.
5. List unverified scope and concrete access/data/tool/reproduction limits.
6. Link actual evidence and journey mappings, then QA cleanup and residual work.

Use the four StyleGallery verdicts: pass, fail, unverified and not applicable. Record partial or blocked checks as unverified with the reason. Do not equate untested with inapplicable. Finish when core journeys/important branches have observed end states, or bound remaining work explicitly. A passing build or scan does not certify all journeys or accessibility.
