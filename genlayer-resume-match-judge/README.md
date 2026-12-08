# ResumeMatchJudge — GenLayer Intelligent Contract

An on-chain hiring panel built on GenLayer. A candidate submits a resume
summary and a job description; a panel of AI validators scores the match
(0–100) against a fixed rubric, returns a verdict band
(interview / maybe / pass) with short reasoning, and reaches consensus on
the band through the Equivalence Principle. Candidates can appeal once per
evaluation with additional evidence, and the panel re-judges the fuller
record.

## Why an Intelligent Contract

Resume screening is subjective: the same resume can honestly be scored
differently by different screeners, and a single screener can be biased or
careless. A deterministic contract cannot read a resume at all. An
Intelligent Contract lets several independent AI validators judge the same
evidence and settle on one auditable verdict, with the reasoning stored
on-chain.

## Interface

- `evaluate_match(candidate, resume, job)` — run the panel, store the verdict.
- `appeal(candidate, resume, job, appeal_note)` — re-judge with added evidence.
- `get_last_verdict()` — read the latest candidate, score, verdict, reasoning.

## Rubric

Required skills 40 · Experience depth 30 · Quantified achievements 20 ·
Communication clarity 10. Bands: 75+ interview, 50–74 maybe, under 50 pass.

## Test cases

1. Strong match: backend engineer resume with quantified results vs backend JD → expect interview.
2. Weak match: sales resume vs backend JD → expect pass.
3. Borderline: junior developer with relevant projects but thin experience → expect maybe; appeal with project evidence should be re-judged.

Built by rayxxdd0690 for the GenLayer Portal Builder program (Season 2).

## Deployment (GenLayer Studio testnet, chain 61999)

- Contract address: 0xf6217F703f30a44c22e9ff2EB7B27aD59Ecb2055
- Deployment tx: 0xf42615f7a9cf4de5cad462023df5e6700f87468659e504b21ca900f763a3e4b8
- Explorer: https://explorer-studio.genlayer.com/address/0xf6217F703f30a44c22e9ff2EB7B27aD59Ecb2055

## Live test results (2026-12-08)

1. Strong match (Li Wei, backend engineer vs Senior Backend Engineer JD): **score 95, verdict `interview`** — full skills/achievements credit, minor deduction for unstated architectural scope.
2. Weak match (Wang Fang, retail sales vs same JD): **score 8, verdict `pass`** — skills 0/40, experience 0/30, achievements 0/20 (unquantified), clarity 8/10.

Both verdicts were produced by validator consensus on Studio testnet and read back via `get_last_verdict`.
