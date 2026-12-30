---
name: stylefusion
description: Use when the user asks for StyleFusion (스타일퓨전, 스타일 퓨전), requests StyleGallery and Mobbin together, or combines either with 21st.dev for UI/UX research, mockups, implementation or review. Keep standalone tool requests scoped to that tool.
---

# StyleFusion

Turn “스타일퓨전으로 개선해줘” into a product-specific improvement. Use StyleGallery for design rules, Mobbin for observed flows and 21st.dev for candidate UI, variants and code feedback. Judge the result against the user's task in the actual product.

## Start each invocation

“스타일퓨전” names this workflow. A standalone request for StyleGallery, Mobbin or 21st.dev uses only that provider and its guidance. If the user names a pair without invoking StyleFusion, stay with that pair. Apply source limits to preflight too. A routing suggestion alone cannot widen the request.

Follow the [source check](references/update-policy.md) at the start of each new invocation. Compare current official guidance and live tool schemas with the versions recorded here, read what changed and use the verified version for this run. Report a newer StyleFusion release to the user. Never rewrite the installed skill files yourself. If a check fails, disclose the gap and continue with the last verified material. A follow-up tool call within the same run shares its check.

Inspect the selected screen, supplied image, URL or relevant code. Identify the task, failure, platform, existing tokens and behavior to retain. For a substantial change capture the starting state. Resolve what you can locally. Ask only for missing access or a decision that changes the outcome.

| User intent | Deliverable and stopping point |
| --- | --- |
| 조사, 비교, 추천 | Inspect and rank matches, explain the best fit, link sources. Stop before edits or code retrieval. |
| 시안, 프로토타입, 선택 후 진행 | Make comparable, reviewable directions. Use an authorized 21st Canvas or a local artifact. Stop at the artifact unless implementation was also requested. If the user wants to select first, wait for that choice. |
| 개선, 수정, 구현 | Research, choose a direction, implement the smallest complete change and verify it. Use a local state/layout sketch for larger changes. Continue without an extra selection gate unless the user requested one. |
| QA, 검토 | Reproduce the journey or inspect the requested code. Report location, impact, evidence and a retest case. Stop at findings unless a repair is also requested. For “QA하고 고쳐줘” reproduce first, fix within scope and retest. |

Explicit source limits and user approvals apply before any tool call, including preflight. Respect project AGENTS.md and existing authorization within its scope. Before any external write, private transfer, payment, data change or deployment, follow the user's review and approval process. A design choice cannot authorize saving preferences, using account credits, committing, installing a production dependency or publishing.

## Gather evidence for the same decision

For a design or redesign requested through StyleFusion use all three routes by default. If only a generic UI match led here, stay within the requested sources. Do not look up personal taste or expand to 21st on that basis alone. Do independent reads together where supported. For a narrow check, a supplied selection or a continuation, use only relevant steps and reuse inspected evidence. Never make a search or a write just to fill a checklist.

1. Read the sibling [StyleGallery skill](../stylegallery/SKILL.md) and the narrowest relevant guide. Record the actual path, version and applicable rule. For a missing sibling see [fallbacks](references/fusion-workflow.md#missing-dependency-fallback).
2. Follow [Mobbin routing](references/mobbin-routing.md) and current official best-practices and search guidance. Choose a screen, a flow or a website section. Inspect the actual images. Only describe steps shown.
3. Read [21st routing](references/21st-routing.md) before using 21st. Recall applicable taste once before designing. Search with `find` for the component or section, inspect thumbnails and provenance, and use `show` for requested choices. Route prototypes to `create`. Use `check` only for code that is already public or that the user cleared for 21st in this task. Keep paid AI, copies and saved preferences separate.

Discover live tool names before calling. The prefix depends on the host and on the name the user gave each server. See [host names](references/mobbin-routing.md#host-names) and the StyleGallery [tool routes](../stylegallery/references/tool-routes.md).

If access fails or coverage is weak, identify the gap and proceed with the remaining evidence. A missing tool alone does not establish an authentication failure. Never silently install a server or present partial research as a three-source result.

## Choose and implement

Use the [fusion workflow](references/fusion-workflow.md). Connect each material change to an observed problem, an applicable rule, the pattern worth adapting and an observable acceptance case. Explain why the closest alternative falls short when it changes the decision. Preserve actions and content. Fit the structure to the product's design language, state ownership, stack and accessibility needs.

For requested variants vary a consequential choice such as navigation or edit flow. Hold content, state and viewport constant. Recommend one with a reason. For implementation, reuse local primitives first. Test the failing path, pending/error/retry, interrupted edits and keyboard or IME behavior where relevant. Validate any 21st finding against the actual line and rerun checks after the fix.

## Audit and verify

For a new screen before delivery, or when the user flags AI-made or template-like UI, run an AI-look audit. The optional [Unslop](https://github.com/heydamir/unslop) skill supplies the checklist. If it is installed as the sibling `unslop`, read its `references/signs.md` and use that signs audit only. Run its full redesign process only on request. If it is absent, say the audit was skipped and continue. Do not install it unasked.

Locate each finding. Fix only in-scope items on an implementation request. The product's decided tokens, focus treatment and state feedback win over a checklist suggestion. Check whether the page would still fit if the product name changed.

Verify the actual journey in the user's permitted runtime. Compare the before and after at matched content, viewport and state, then test important boundaries. Use the [exploratory QA guide](../stylegallery/references/ux-qa-har.md) for journey audits. Redact captures and HAR data. Separate static checks, rendered observations, network or persistence evidence and real-device tests. Use the browser the user has approved for web QA, such as the Codex in-app browser. A narrow viewport cannot establish multi-touch or device behavior.

## Deliver

Lead with the result or the most important remaining problem. Cite the guide path/version, exact Mobbin `mobbin_url` and 21st `url` for references actually used. Distinguish recommendations, selected design, local changes and verified behavior. Name skipped or inconclusive checks. Include any required Mobbin notice verbatim as a separate block after results. Stop once the requested decision or artifact is supported and verified within scope.
