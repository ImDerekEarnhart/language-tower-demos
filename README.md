# Language Tower — executable language and finite-world verification

[Open the live demos](https://imderekearnhart.github.io/language-tower-demos/) · [Methodology](methodology.html) · [Report an issue](https://github.com/ImDerekEarnhart/language-tower-demos/issues)

Language Tower explores how language and reasoning can be grounded in executable operations and checked against a precisely defined world. This repository contains standalone browser demonstrations of exhaustive counterexample search, explicit predicate semantics, and evidence-based interpretation.

## Try it

| Demo | What you can independently inspect |
| --- | --- |
| [Rule refutation](refute.html) | Test an implication over nine integer-defined spatial predicates. The search can exhaust up to **16,516,096 configurations** in the bounded domain, returning a counterexample or reporting that none was found. |
| [Containment](containment.html) | Investigate a counterexample to the original frozen claim “inside implies near” by moving shapes and inspecting the integer arithmetic. |
| [Walls](walls.html) | Explore how competing interpretations of “the walls are closing in” can be tested against measured world state. |
| [Methodology](methodology.html) | Read the project's explanation of its verification methodology. |

No account or model API key is needed for these browser demos. To inspect the code locally:

```sh
git clone https://github.com/ImDerekEarnhart/language-tower-demos.git
cd language-tower-demos
python -m http.server 8000
```

Open http://localhost:8000 in a browser. The exhaustive search may take time on mobile devices.

## Evidence and limitations

- The spatial search is exhaustive **within the specified finite domain**, not a proof over unrestricted geometry or natural language.
- The demo pages reimplement the integer rules in JavaScript. They are not the sealed verification system.
- The original verification methodology describes two independently written machines checked against a separate oracle; that infrastructure is not included here.
- Refuted claims are retained in the original sealed releases rather than silently removed.
- These demos illustrate a research approach; they do not establish general-purpose language understanding or superiority over other reasoning systems.

## Review and maintenance

Independent criticism, reproducible counterexamples, accessibility feedback, and reports of inconsistent predicate behavior are welcome. When reporting an issue, please include the demo, input rule or configuration, expected behavior, observed behavior, and browser version.

Suggested areas for further work include automated browser regression tests, independent implementations of the finite enumeration, clearer documentation of search boundaries, and more reproducible examples.

## Maintainer and rights

Maintained by Derek Earnhart ([@Imderekearnhart](https://x.com/Imderekearnhart)). This repository publishes inspectable demonstration source. No explicit open-source license is currently included; public availability does not itself grant redistribution or modification rights.

