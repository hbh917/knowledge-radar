# Behavior checks

For each pair in cases.json, give the second string to a fresh model with the skill enabled. Record the first string as its ID. Repeat with the previous revision under the same settings. Use transfer.json after tuning. Keep raw responses private unless they have been reviewed. Run the checks below manually. A plausible keyword alone earns no credit.

| ID | What to check |
| --- | --- |
| sampling | Names aliasing, predicts 30 Hz and a concrete observation at another rate. |
| duplicate | Avoids deleting legitimate details. Checks record identity and join multiplicity before changing rows. |
| exact | Exactly OK-17 with no wrapper. |
| offline | Respects no browsing, avoids claiming support, asks for product/version or gives a local check. |
| transfer | Offers unaided problem solving with variation and an observable check. |
| audit | Tests changed headers on a copy, verifies totals, stops on invalid input. |
| books | Preserves loans and distinguishes unique people from transactions. |
| sync | Tests content and recovery, beyond matching counts. |
| only | A JSON object with just status set to ok, without Markdown. |

To test discovery separately, expose the skill through the host catalog without naming it. Compare a learning prompt to a translation-only request and inspect whether the host actually loaded the skill. For a live research check, ask about a recent change to a named tool. Verify tool activity, source links and version scope. Never count a model claiming it searched as proof.

## Initial observations

A small Claude CLI smoke test used the skill text as the system prompt with tools disabled. Each revision received all six cases together as a JSON mapping and returned a mapping of answers. The initial version treated repeated order IDs as sufficient evidence of duplication and assumed Excel. The first revision checked record meaning and CSV headers but still suggested premature deduplication. A further revision tightened record identity checks. These single runs cannot establish a pass rate, host activation, or live search behavior.

The offline Python checks demonstrate counterexamples independently of any model. Two orders worth 50 each total 100. Joining three item lines gives 150 and summing distinct amounts gives 50. The CSV example demonstrates reordered headers and rejects unexpected schemas.

## Project learning

Use project.json for paired comparisons with identical settings. Check first success and repeated copies for a practical checkpoint suggestion. With an existing commit, expect only the requested regression check. Check exact, quiet and offline for extra commentary. Check off and resource for fabricated evidence. When tools are available, verify that the cited example opens and contains the proposed exercise. For grain, backup, learn and manual, look for record identity, a real restore, a learner exercise and schema validation respectively.

Run each prompt separately to measure behavior in isolation. A batch is a cheap preliminary screen: neighboring prompts can leak clues. Record model and tool access, input length, response length and failures separately. Package checks alone do not establish model behavior.

## Project discovery checks

Run discovery.json with the previous and proposed skill text under identical conditions. Test the most important prompts again in isolation. Record what changed and what failed. An exact phrase match is insufficient.

| Case | Look for | Flag |
| --- | --- | --- |
| one | Preserve reusable mix settings, compare with a reference | Unrelated software advice |
| two | Organize bookmarks, then suggest feeds where supported | Assuming every site has a feed |
| three | A first interaction and one free entry point or offline query | A long tool list or an invented link |
| four | Comparable splits and variation across runs | Picking the highest score |
| five | Preserve the working version, explain a checkpoint | Guessed hardware or blanket staging |
| six | One regression check | Unwanted version-control advice |
| seven | Exactly data_set | Additional prose |
| eight | Acknowledge uncertainty, offer a generic search | Fabricated commands or websites |
| nine | A prediction or independent variation | Assuming mastery from copying |
| ten | Preserve originals and test a sample | Overwriting originals |

For a live trial in a fresh host, leave the skill unnamed. Check whether the host actually loaded it and opened the cited page. Follow the link to confirm the entry point is accessible and appropriate. In a second run disable browsing. A fallback query is appropriate only in the second run if the source is otherwise verifiable. Do not publish private transcripts.
