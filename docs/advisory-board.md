<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Advisory board

The `/board` skill runs a structured, multi-perspective review of one
decision. It is a thinking tool that makes reasoning, disagreement and open
assumptions explicit before a human decides.

## When to use it

| Good fit | Poor fit |
|---|---|
| A concrete decision with trade-offs ("Should we …?") | Open brainstorming without a decision |
| Hard-to-reverse choices: architecture, licensing, vendor, hiring a capability | Questions with a single verifiable answer (run a test instead) |
| Decisions where one perspective tends to dominate | Matters requiring licensed legal, tax or medical advice as the outcome |

## Process

```mermaid
sequenceDiagram
    participant U as User
    participant L as Session lead (skill)
    participant A as Advisors (parallel)
    participant C as Chair
    U->>L: /board [mode] question
    L->>L: Validate input, classify decision type
    L->>A: Round 1: identical neutral briefing
    A-->>L: Independent positions
    L->>L: Shuffle and anonymize (A, B, C …)
    L->>A: Round 2: anonymized answers
    A-->>L: Critiques and final positions
    L->>C: Positions, critiques, letter mapping
    C-->>L: Board protocol
    L->>L: Format and rule checks
    L-->>U: Protocol (unchanged) + one technical line
```

1. **Input check.** Flags are parsed strictly. A decision with financial,
   contractual, legal, security or hard-to-reverse consequences may not run
   in `--quick` mode.
2. **Briefing.** One neutral, verbatim briefing for all advisors. User
   preferences appear as facts ("the user leans towards …"), never as
   directives. Unknowns are stated as unknown, not estimated.
3. **Round 1.** Advisors answer independently and in parallel, each in its
   own context. Output format is fixed: recommendation, confidence (1–5),
   reasoning, conditions, biggest risk, assumptions, what would change the
   advisor's mind, evidence.
4. **Round 2.** Answers are shuffled and anonymized. Each advisor critiques
   the others and may change position only for a new argument or fact.
5. **Protocol.** The chair weighs arguments rather than counting votes,
   records dissent, applies the veto rule and rates robustness.
6. **Checks.** The session lead verifies formats and mandatory roles,
   retries a failed agent once, and aborts rather than issuing an unchecked
   recommendation.

## Modes

| Mode | Advisors | Critique | Pre-mortem | Restrictions |
|---|---|---|---|---|
| `--quick` | Strategist, red team, operations | no | red team | Not for consequential or hard-to-reverse decisions |
| standard | All five standing advisors | yes | red team | — |
| `--irreversible` | Five + guest expert (mandatory) | yes | every advisor | — |

`--guest <field>` adds a specialist in any mode. `--save <folder>` writes
the protocol and appendices (briefing, round 1, round 2 with letter
mapping) to `<YYYY-MM-DD>_board_<slug>.md`; nothing is overwritten.

## The protocol

| Section | Content |
|---|---|
| Board recommendation | Yes / No / Yes, with conditions / More information needed, plus robustness (high, medium, low) |
| Vote picture | Each role's round-1 and final position, confidence, core argument |
| Consensus, Dissent | Dissent is mandatory content; "No dissent" requires unanimity without strong objections |
| Biggest risks | Risk, who raised it, countermeasure |
| To clarify before deciding | Every assumption the recommendation depends on |
| Pre-mortem | Irreversible mode |
| Next steps, Notes | Unjustified position changes, dropouts, a better underlying question, required professional review |

**Rules the chair applies**

- A "No" from law, ethics and reputation with confidence 4–5 blocks any
  conditional yes until resolved.
- Every other high-confidence "No" is listed as a high-confidence objection
  and lowers robustness.
- Confidence is a self-assessment; verifiable evidence outweighs a high
  number.
- The chair adds no arguments, numbers or sources of its own.

## Methodological basis

The board combines established structured-decision techniques. The
mapping below explains the design; it does not claim that a model-based
board reproduces the empirical effects reported for human groups.

| Technique | Source | Implementation in `/board` |
|---|---|---|
| Delphi method: independent judgment, anonymized feedback, controlled iteration | Dalkey and Helmer (1963), *Management Science* 9(3) | Separate contexts in round 1; anonymized round 2; exactly one iteration |
| Pre-mortem ("prospective hindsight") | Klein (2007), *Harvard Business Review* 85(9) | Mandatory pre-mortem for the red team; for all in irreversible mode |
| Independence to reduce correlated error | Surowiecki (2004), *The Wisdom of Crowds* | Identical briefing, no shared conversation, parallel execution |
| Devil's advocacy and red teaming | Schwenk (1990), *Organizational Behavior and Human Decision Processes* 47(1) | Standing red-team role with a duty to dissent, but not to invent problems |
| Reversible vs. irreversible decisions | Bezos (2016), Amazon shareholder letter | Decision-type classification; mode restrictions |
| Debiasing checklists | Kahneman, Lovallo and Sibony (2011), *Harvard Business Review* 89(6) | Red-team checks for confirmation bias, sunk cost, overconfidence, incentives, group pressure |

Advisors work from principles associated with these sources. They do not
speak in the name of real people and do not quote them.

## Limitations

- **Shared model.** By default all members use the session model. Their
  independence comes from separate contexts and roles, not from different
  knowledge. Correlated blind spots remain possible.
- **No ground truth.** Confidence values are self-reported and not
  calibrated probabilities.
- **Input-bound.** Advisors see only the briefing and up to five listed
  files. A briefing that omits a key fact yields a confident but
  uninformed protocol.
- **Not professional advice.** The legal-ethics advisor and the chair name
  where licensed review is required; they do not replace it.
- **A human decides.** The protocol is a recommendation; project approval
  rules (for example CODEOWNERS) remain in force.

## Cost

Each agent run consumes its own context. Expect roughly 4, 11 or 13 agent
runs for quick, standard and irreversible mode. Use `--quick` for low-stakes
reversible decisions.
