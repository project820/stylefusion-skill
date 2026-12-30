# Domain routes

Paths are relative to `changeroa/StyleGallery`. They were checked at revision `f3012b4f0cdebadcde577efa5651b7e8d9478ba7` on 2026-12-30. Read them at an identified revision. This summary does not replace their contents.

| Problem | Source route | Boundary |
| --- | --- | --- |
| Alignment, wrapping, grid, overflow, scroll | `layout/index.md` → `guides/decision-tree.md` → selected pattern | Layout is spatial/semantic structure, not a visual design system. |
| Information order, navigation, filters, empty states, errors | `product-design/index.md` → `product-design/evidence-patterns/index.md` | Decide what users learn and do before styling it. |
| Transitions, highlighting, interrupted animation | `product-design/motion/decision-tree.md` → `design-engineering/motion/index.md` → `design-engineering/motion/motion-brief.md` | Define purpose, identity, interruption and reduced motion before timing. |
| State, editing, loading, requests | `design-engineering/index.md` → `design-engineering/decision-tree.md` → `design-engineering/component-contract.md` | Behavior and async ownership precede appearance. |
| Platform adaptation | `platform-guides/index.md` → `platform-guides/adaptation-workflow.md` | Name source platform/version and target; visual imitation is not semantic equivalence. |
| Conflicting vocabulary | `design-terminology/index.md` → `design-terminology/comparison-workflow.md` | Preserve source-specific definitions. |
| Art direction, type, imagery, texture, data display | `visual-design/index.md` → `visual-design/direction-brief.md`; `showcase/README.md` when applicable | Product-specific expression is not reusable Layout policy. Showcase is not a domain. |
| Choosing and judging UI checks | `design-verification/index.md` → selected guide | Start from the question the check must answer. |

## Stateful UX

Start with `design-engineering/state-management/decision-tree.md`. Pattern filenames below live in `design-engineering/state-management/patterns/`.

- Editing/save acknowledgement: `draft-and-baseline.md`, `submitted-snapshot.md`.
- Esc, departure, return: `unsaved-navigation.md`.
- Stale results/errors: `latest-request-wins.md`; duplicate effects: `single-flight.md`.
- Optimistic changes/rollback: `optimistic-overlay.md`; selection: `id-selection.md`.
- URL/navigation/restore: `url-state.md`, `identity-reset.md`, `versioned-restore.md`.
- Conflicting truth sources: `single-owner.md`, `derived-state.md`.

Use `design-verification/state-management/verification.md` for ordering, failure, lifetime, navigation and persistence cases. Model examples do not prove browser integration or server idempotency.

Use `design-engineering/loading-and-feedback.md` to separate acknowledgement, pending work, retained stale content, partial results, accepted success, confirmed failure and unknown write outcome. Do not fabricate progress or assume an unacknowledged write failed safely.

Use `design-engineering/text-input-and-internationalization.md` for composition/selection and `design-engineering/native-interaction-contracts.md` for native events. Drag needs an appropriate click/tap alternative and keyboard path.

## Decision and evidence contracts

Record applicable fields: task, semantics, input/events, state owner, async identity/cancellation, focus recovery, content stress, layout/scroll constraints, presentation and cleanup. Link source claims to path/version and product claims to executed evidence.

Use `quality/gates/design-claim.md`, `quality/gates/accessibility-evidence.md` and `quality/evidence/visual-qa.md`. Screenshots establish rendered states, not usability/accessibility/task completion alone. Distinguish automated, manual and participant evidence; identify known gaps.

Quality and consumer-reference support all seven domains. Use actual consumer records only when selected; do not invent migration records for normal UI improvements.
