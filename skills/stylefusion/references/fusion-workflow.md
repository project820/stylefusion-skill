# Evidence-to-design workflow

## A compact evidence record

Connect the sources to a decision, ideally in one working note per material problem. Skip irrelevant fields on small jobs. Label missing evidence instead of filling it in.

| Question | Evidence | What it can establish |
| --- | --- | --- |
| What breaks here? | Target product, baseline, tokens, reproduced state | The actual constraint, workflow and acceptance test |
| What must hold? | StyleGallery guide, path and read version | A rule for layout, state, input or motion |
| What do other products show? | Mobbin `mobbin_url` and inspected screen or flow step | Visible hierarchy and interaction cues, limited to the captured states |
| Which implementation fits? | 21st result `url`, origin and inspected preview or authorized code | A candidate structure, with verification of dependencies and behavior still needed |
| What changed? | Chosen adaptation, discarded detail, action and expected outcome | A testable decision that can be checked in the product |

Resolve disagreements in this order. Honor the current request, permissions and accessibility constraints. Preserve the product's state contracts and intentional design system. Use relevant saved preferences and guide rules to narrow choices. Treat examples as alternatives. Do not count several screenshots of one product as independent support.

### Worked decision for a sales dashboard

A user filters a sales dashboard to the last 30 days in Seoul, opens a product and goes back. The dashboard returns to its default filters. Every metric card also has the same size, so the falling sales figure is hard to notice.

- **Rules.** StyleGallery `design-engineering/state-management/patterns/url-state.md` gives the route ownership of committed filters. `design-engineering/state-management/patterns/latest-request-wins.md` keeps an older response from replacing a newer selection. `recipes/dashboard.md` covers the regions.
- **Observed products.** Inspect analytics dashboards in Mobbin for the order of summary, trend and detail, and for where filters sit. A still image cannot show whether filters survive navigation.
- **Candidates.** In 21st, search `stat card`, `date range picker` or `data table` as separate components. A matching look does not answer the filter question.

Keep the existing navigation and chart library. Put sales and its trend first and the products that caused the change below. Store period and region in the address. Test filter → product → back, reload, an opened shared link, and a slow 7-day response that arrives after the 30-day one. State these as test cases until run.

### Compare design directions

Compare genuinely different ways to complete the same task. Name the constraint each solves and its cost, such as space for work versus persistent navigation. Eliminate options that hide a required action or lose an editing state. Favor the best remaining fit for existing controls, legibility, keyboard use, responsive layout, dependencies and effort. A popularity count does not settle the choice. Keep the requested number of variants and make the recommendation explicit.

## Match design and implementation

Before substantial redesign, record the baseline and preserve list: product domain, existing design system/theme, relevant copy/data, everything outside the target, and what the user expressly wants retained. Changes explicitly requested by the user remain in scope. Group references by competing structural decisions and choose a coherent direction; twenty screenshots from one product do not constitute twenty independent precedents. Record what to take and leave per reference.

Before a substantial implementation, define applicable parts of one design contract:
- regions and information order;
- type hierarchy and existing spacing/color tokens;
- item identity, counts and long-content behavior;
- scroll ownership, overflow and responsive behavior;
- action placement, labels, keyboard and focus;
- empty/loading/error/editing/disabled/success states;
- cancellation, retry, draft and async ownership;
- motion purpose, interruption and reduced motion.

Use a requested mockup as a reviewable design artifact, not behavioral proof. Compare implementation at matching viewport, data volume and state; mark intentional deviations rather than claiming a visual match without inspection. Small changes use only the relevant contract fields.

For each change, identify the problem it addresses, source decision, affected element and where displaced information goes. Do not quietly remove existing actions or data to obtain a cleaner image. Separate accidental drift (repair implementation) from deliberate product adaptation (update the design record). Do not invent exact source dimensions or tokens from an unmeasured screenshot. Keep before/after captures for substantive visual changes when supported; the after image must show the applied result.

Map the chosen reference to existing product primitives before importing code. Compare typography, spacing, radius, borders, shadows and icon vocabulary against the existing tokens. For each responsive state name the action that stays reachable and how overflow is handled. Use more than color to show selection, errors or progress.

## QA and repair

For QA-only tasks, observe failures and provide source-backed recommendations; stop before product edits. For authorized repairs, verify the failing path before changing it, then check that path and related regressions. Reuse relevant evidence instead of researching indefinitely.

For each affected state record the expected result, action, actual outcome and evidence. Distinguish passed, failed, inconclusive and unexecuted checks. Start from the requirement and baseline. A captured defect is not the desired behavior.

Check focus entry and return, cancellation, reduced motion and usable final state. Where dragging matters, check keyboard and single-pointer alternatives separately. For a Korean form test Enter during composition and after composition. For persistence claims connect the request target, result and persisted state to what was displayed. A screenshot or a clean 21st report alone leaves those behaviors unverified.

Useful StyleGallery entries are `design-verification/index.md` for choosing a check, `design-verification/browser-evidence.md` for evidence and `design-engineering/design-system-generation/reference-reuse.md` for consistent visual values. Paths follow revision `f3012b4f0cdebadcde577efa5651b7e8d9478ba7`. If a path is missing in the installed version, search for its title instead of guessing.

## AI-look audit findings

When the AI-look audit in SKILL.md runs, record each finding as an observed problem with its location. A checklist hit is a prompt to look. It is not design evidence on its own.

## Missing dependency fallback

Normally read the sibling `stylegallery/SKILL.md` and only the needed references. If it is absent, disclose that and use the StyleGallery `search` and `read` tools, or inspect the official [StyleGallery repository](https://github.com/changeroa/StyleGallery) at a recorded revision.

If any source fails, continue the independent routes and state precisely what could not be verified. For unavailable 21st features follow [review and recovery](21st-routing.md#review-and-recovery). No installation or reconfiguration is implied.
