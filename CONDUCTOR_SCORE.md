# Conductor score for four unresolved voices

**Question:** Did the harbour siren sound before the eastern gate closed?

| Bar | Voice | Position |
|---:|---|---|
| 01 | “The siren sounded first.” | quay |
| 02 | “The gate moved before the siren.” | gatehouse |
| 03 | “Both events overlapped.” | tower |
| 04 | “I heard the siren from the quay.” | ferry |

## Direction

Do not compress these statements into one synthetic quotation. Convene them as separate voice records, authenticate the public reference, and define the minimum alignment threshold before selecting any refrain.

When the second movement is called, the contract records the indexes of aligned voices. Reaching the threshold locks a refrain. Partial alignment remains `POLYPHONIC`. No alignment becomes `SILENT`. A voice outside the selected refrain is still present in contract state.

## Why the score is on GenLayer

The public reference may require semantic comparison rather than a simple hash check. Independent validators can fetch and interpret it, while the contract enforces authorship, threshold, index bounds, and the one-time transition from listening to a final score.

The deploy command writes a local, ignored receipt under `artifacts/`. The public contract address belongs in this score and in the frontend environment, while generated machine receipts stay out of the repository.
