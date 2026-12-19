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
