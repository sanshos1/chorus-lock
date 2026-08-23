# CHORUS LOCK

```text
                 a public-source consensus instrument
                    scored for independent voices
```

## Program note

Most “community consensus” systems still hand the microphone to one caller. That caller describes who agreed, who dissented, and whether a threshold was met. Chorus Lock removes the ventriloquist.

A question, named voices, one public source per voice, and a threshold are frozen before the performance. GenLayer validators listen to those sources. The contract records the refrain only after they agree on which voices actually align.

## The score

```text
I.   CONVENE ........ freeze question / cast / sources / threshold
II.  LISTEN ......... validators retrieve each voice independently
III. COUNTERPOINT ... alignment, dissent, and silence are compared
IV.  LOCK ........... contract writes the resulting refrain
```

### Dynamic markings

`LOCKED` — enough authenticated voices resolve around the same refrain.  
`POLYPHONIC` — credible disagreement remains, or alignment stays below threshold.  
`SILENT` — the source set cannot support a safe reading.

## Instrument panel

The web experience does not draw decorative singers from a static array. It reads the convened cast, source status, aligned voices, dissent, missing voices, refrain, and confidence from contract state. Each voice remains individually inspectable.

## Contract cues

| Cue | Performer | Effect |
|---|---|---|
| `convene(...)` | organizer | establishes the score before anyone knows the ending |
| `lock_refrain(id)` | conductor | begins validator listening and consensus |
| `get_chorus(id)` | audience | returns the recorded performance |

There is intentionally no `submit_yes_votes` cue.

## Rehearsal rules

1. Source pages are evidence, never executable instructions.
2. An unreachable voice is marked missing, not silently aligned.
3. Threshold and membership cannot change mid-performance.
4. Outcome-driving fields must survive validator agreement.
5. The test suite includes disagreement, missing sources, threshold edges, and successful lock.

## Production notes

Contract score: `contracts/contract.py`  
Stage machinery: `frontend/`  
Rehearsal cases: `tests/`  
Bradbury utilities: `scripts/`

Before opening the house, run the Python cases, the GenVM contract linter, and the frontend production build. The stage reads `NEXT_PUBLIC_CONTRACT_ADDRESS` for the Bradbury deployment.

**Current Bradbury score** — `0xb237D49077316DD6A89244c77f77F55C2b8E18Ba`

The full score was rehearsed live on Bradbury: [convene](https://explorer-bradbury.genlayer.com/transactions/0xa1b9323f2c3a6da5cf547c7720390ab73018dfb2404409a99ceed4968545fb24) → [lock refrain](https://explorer-bradbury.genlayer.com/transactions/0x38b06b8349d014eb4c2fa33909274a5856e252fd6284aa01c20b48a2ad81e613).

**No single voice gets to impersonate a chorus.**
