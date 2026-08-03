# Language Tower — runnable demos

Live: **https://imderekearnhart.github.io/language-tower-demos/**

A language system built from raw machine operations upward, in which every word
earns its meaning as an executable proof — and which refuses, out loud, whenever
it cannot.

| page | what it does |
|---|---|
| [`refute.html`](refute.html) | State any rule over nine spatial predicates. The machine searches **all 16,516,096 configurations** for a counterexample — exhaustively, not sampled. It reports when your rule survives, too. |
| [`containment.html`](containment.html) | The refutation that started this: a frozen spec claimed "inside implies near". It was false. Drag the shapes and check the integer arithmetic. |
| [`walls.html`](walls.html) | "The walls are closing in" resolved by a falsification tournament against measured world state, with a receipt showing where proof ends and interpretation begins. |

## What these are, and what they are not

These pages reimplement the same integer rules in JavaScript so you can check
them without trusting the author. **They are not the sealed system.** The real
verification runs every program on two independently written machines whose
entire memory must match, checked against a separately written oracle.

That is what makes the original results trustworthy. These pages are what make
them *checkable*. Those are different claims.

Refuted claims are preserved in the sealed releases rather than deleted.

— [@Imderekearnhart](https://x.com/Imderekearnhart)
