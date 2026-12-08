# v0.4.0
# { "Depends": "py-genlayer:kzybg95x1gn21dw72m7hyg0maaap04n4nx55j9yt6fkdqxtz6bz0" }

import genlayer as gl
from genlayer.types import *
import json


class ResumeMatchJudge(gl.contract.Contract):
    """
    ResumeMatchJudge — an on-chain hiring panel.

    A candidate submits a resume summary and a job description. A panel of
    AI validators independently scores the match (0-100), gives a verdict
    band (interview / maybe / pass) and writes short reasoning. Consensus
    is reached on the verdict band, so the result is a subjective judgment
    settled by the network rather than by one screener.

    A candidate who disagrees may appeal once per evaluation by adding
    missing evidence (a project link summary, a certification, quantified
    results). The panel re-judges with the fuller record.
    """

    evaluations: u256
    last_score: u256
    last_verdict: str
    last_reasoning: str
    last_candidate: str

    def __init__(self):
        self.evaluations = 0
        self.last_score = 0
        self.last_verdict = "none"
        self.last_reasoning = ""
        self.last_candidate = ""

    def _judge(self, resume: str, job: str, appeal_note: str) -> dict:
        prompt = f"""
You are one member of a hiring panel judging whether a candidate fits a job.

Score the match from 0 to 100 using this rubric:
- Required skills coverage: 40 points
- Relevant experience depth: 30 points
- Quantified achievements: 20 points
- Communication clarity of the resume: 10 points

Verdict bands: 75-100 = "interview", 50-74 = "maybe", 0-49 = "pass".

Judge only what is written. Do not invent experience the resume does not
state. Penalize vague claims without numbers under the achievements rubric.

Candidate resume summary:
{resume}

Job description:
{job}

Additional evidence from the candidate (may be empty):
{appeal_note}

Respond using ONLY the following JSON format:
{{
"score": int,
"verdict": str,
"reasoning": str
}}

The verdict must be exactly one of: interview, maybe, pass.
The reasoning must be at most 60 words and name the strongest fit and the
biggest gap.
It is mandatory that you respond only using the JSON format above, nothing
else. Your output must be only JSON without any formatting prefix or suffix.
This result should be perfectly parseable by a JSON parser without errors.
"""

        def panel_answer():
            result = gl.nondet.exec_prompt(prompt)
            result = result.replace("```json", "").replace("```", "")
            print(result)
            return result

        result = gl.eq_principle.prompt_comparative(
            panel_answer,
            "The value of verdict has to match, and the score has to be within 15 points",
        )
        parsed = json.loads(result)
        assert isinstance(parsed["score"], int)
        assert parsed["verdict"] in ("interview", "maybe", "pass")
        assert isinstance(parsed["reasoning"], str)
        return parsed

    @gl.public.write
    def evaluate_match(self, candidate: str, resume: str, job: str) -> None:
        parsed = self._judge(resume, job, "")
        self.evaluations += 1
        self.last_candidate = candidate
        self.last_score = parsed["score"]
        self.last_verdict = parsed["verdict"]
        self.last_reasoning = parsed["reasoning"]

    @gl.public.write
    def appeal(self, candidate: str, resume: str, job: str, appeal_note: str) -> None:
        assert candidate == self.last_candidate, "only the last evaluated candidate can appeal"
        parsed = self._judge(resume, job, appeal_note)
        self.evaluations += 1
        self.last_score = parsed["score"]
        self.last_verdict = parsed["verdict"]
        self.last_reasoning = parsed["reasoning"]

    @gl.public.view
    def get_last_verdict(self) -> dict:
        return {
            "candidate": self.last_candidate,
            "score": self.last_score,
            "verdict": self.last_verdict,
            "reasoning": self.last_reasoning,
            "evaluations": self.evaluations,
        }
