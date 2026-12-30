# Mobbin MCP routing

The search schemas and official guidance were checked on 2026-12-30. Discover current tools before use. Parameters and availability can change.

## Host names

Tables below use short operation names. Add the prefix exposed by the current host.

| Host and connection | Example |
| --- | --- |
| Codex with the Mobbin app connector | `mcp__codex_apps__mobbin_search_screens` |
| Codex or Claude Code with an MCP server registered as `mobbin` | `mcp__mobbin__search_screens` |

## Choose the right search

| Need | Tool | Inputs and cautions |
| --- | --- | --- |
| One app screen or state | `search_screens` | `query`, `platform: web or ios`; optional `limit`, `mode: standard or deep`, `exclude_screen_ids`, `image_format`. Set `standard` for zero constraints and `deep` for one to three constraints. Use the modes exposed by the current host. |
| A multi-step journey | `search_flows` | `query`, `platform: web or ios`; optional `limit`, `page` (maximum 20), `image_format`. Previews can be evenly spaced rather than every step. |
| A website part | `search_sections` | `query`; optional `limit`, `page`, `image_format`. Do not add an unsupported platform parameter. |

Start with a small result set, commonly 2–3. Search one screen, journey or section per query. Describe visible elements and their relationships, not vague adjectives or disconnected keywords. Do not include platform in the query when a dedicated parameter exists. A specific app name can narrow a query. Do not claim Android-specific evidence from iOS results; explicitly describe any platform adaptation.

Keep each query to one target and at most three constraints. A screen/flow/section type, domain and app name do not count as constraints; each state, step, visible part or visual trait does. Every constraint must come from the user's request or the observed problem. Do not add guessed parts or move extra constraints into another query about the same target. When comparing solutions, describe the target neutrally rather than putting the preferred fix in the query. Search at the target's level, verify returned app/site names, and record visual observations after each small batch.

Examples:
- Screen: `issue detail with an activity timeline, attachment thumbnails and a reply composer`.
- Flow: `adding photos to an item and reviewing the selected images before saving`.
- Section: `pricing section with a plan comparison table and monthly yearly billing switch`.

If results mismatch, change the task description or search type based on the observed gap. Do not paginate indefinitely or interpret a partial match as full coverage. Pages need a real continuation signal where exposed.

For more matches to a useful query, keep screen query/mode and pass previously seen IDs in `exclude_screen_ids` (the official guide specifies up to 100). Flows/sections advance `page` only while `has_next_page` is true, and deduplicate results. Weak results need a better query, not merely a larger limit. If previews cannot be read, retry using jpg; unreadable images support no visual claims. A credit/auth refusal is not improved by repeated queries: stop and state the blocker. Correct invalid arguments separately.

## Keep task metadata stable

Across all Mobbin calls for one task keep `task_intent`, `output_destination` and supplied `output_tool` consistent.

- `task_intent` is one short English sentence summarizing the goal. Do not send verbatim user messages, private file contents, personal data or conversation history. Sanitize queries too.
- Select `output_destination` by what gets made, not the search operation: `code` for implementation/coded prototype, `design_tool` for a canvas, `doc` for report/spec/audit/slides, `reference_library` only when saving references is the task, `chat` for conversation-only advice, `other` for an unlisted destination.
- If destination is unstated, use the actual host context; a coding agent in a repo defaults to code. Explicit research/report-only scope overrides that default.
- `output_tool` names the destination product only when known. Do not put Mobbin there merely because it is the source.

## Inspect and cite

Read the inline images with an image-capable tool. If orchestration hides image blocks, forward them to the model through the tool's image output rather than describing text metadata as visual inspection.

For every example distinguish what is visible from what is unknown. A selected checkbox can be observed; persistence after reload, permission enforcement, keyboard behavior and unseen flow steps cannot be established from that image. Screen counts and evenly spaced previews do not prove every transition was inspected.

Always cite every screen presented to the user with its exact returned `mobbin_url` as a Markdown link. Use corresponding canonical links for flows/sections too. Do not construct URLs from guesses or cite expiring image URLs as durable sources.

If `ai_usage_notice` is returned, display its `text` verbatim as a separate block after the results, preserving Markdown and line breaks. Preserve any required access or credit notice verbatim. Stop the refused route. Keep Mobbin IDs and previews out of 21st requests. Use the observed pattern to phrase an independent, generic component query.

## Images and export

Inline low-resolution previews are for the agent's inspection, not user deliverables. When the user asks to save/export/embed/paste images, retrieve the high-resolution `image_url` through a permitted export/download capability; never reuse the low-resolution preview. Image URLs expire after 30 days, so durable exports need files plus canonical source links. Follow higher-priority host restrictions; when downloading or embedding is unavailable, state that limitation and provide the canonical link rather than bypassing it.

Preserve attribution and distinguish pattern adaptation from rights to reuse branding/media. A search result is not a license clearance.

## Official guides

Before Mobbin tools, read the official [best-practices](https://github.com/mobbin/skills/blob/29833bd81a9d40dc35b95f5a591b4561787f040a/skills/best-practices/SKILL.md) and [search](https://github.com/mobbin/skills/blob/29833bd81a9d40dc35b95f5a591b4561787f040a/skills/search/SKILL.md) guides. The links point to the revision checked on 2026-12-30. For a redesign also consult [redesign-screen](https://github.com/mobbin/skills/blob/29833bd81a9d40dc35b95f5a591b4561787f040a/skills/redesign-screen/SKILL.md). Live host schemas take precedence over dated tool inventories.

Scope Mobbin evidence to a concrete screen, flow or section. Its references do not design or validate a whole product. Carry inspected links forward instead of repeating searches. Answer connection or plan questions from current tool evidence and the [Mobbin MCP documentation](https://docs.mobbin.com/mcp/introduction) without a speculative search. User authorization and the host's rules take precedence over upstream reply templates.

## Collections

Some hosts expose `list_collections` and `get_collection_contents`. Use collection reads when the user asks for saved references or names a collection. The content call reads one content type per call and can include comments written by users. Inspect previews and cite the returned `mobbin_url`. Saving, commenting and creating collections require separate authorization.
