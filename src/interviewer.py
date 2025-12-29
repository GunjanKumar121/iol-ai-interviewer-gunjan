import os
import json
import yaml
from typing import List, Dict, Any, Optional
from openai import OpenAI

class AIInterviewer:
    def __init__(self, template_path: str):
        self.template = self._load_template(template_path)
        self.client = OpenAI()
        self.conversation_history = []
        self.scores = {dim: {"score": 0, "justification": "", "evidence": []} for dim in self.template['dimensions']}
        self.current_section_index = 0

    def _load_template(self, path: str) -> Dict[str, Any]:
        with open(path, 'r') as f:
            return yaml.safe_load(f)

    def get_next_question(self) -> str:
        """
        Determines the next question based on the interview script and candidate's previous answers.
        """
        sections = self.template.get('sections', [])
        if self.current_section_index >= len(sections):
            return "Thank you for your time. The interview is now complete."
        
        section = sections[self.current_section_index]
        
        # Use LLM to decide if we should ask a follow-up or move to the next section
        prompt = f"""
        You are an expert technical interviewer. 
        Current Section: {section['name']}
        Section Goal: {section['goal']}
        Conversation History: {self.conversation_history[-3:]}
        
        Decide if you should:
        1. Ask a follow-up question to probe deeper into the candidate's last answer.
        2. Move to the next question in this section.
        3. Transition to the next section.

        Return the next question or transition statement.
        """
        
        response = self.client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=[
                {"role": "system", "content": "You are a professional, encouraging, yet rigorous technical interviewer."},
                {"role": "user", "content": prompt}
            ]
        )
        
        question = response.choices[0].message.content
        return question

    def process_answer(self, answer: str):
        """
        Processes the candidate's answer, updates history, and assesses real-time.
        """
        self.conversation_history.append({"role": "candidate", "content": answer})
        self._assess_real_time(answer)

    def _assess_real_time(self, answer: str):
        """
        Updates internal scoring based on the latest answer.
        """
        prompt = f"""
        Analyze the candidate's answer in the context of the interview dimensions:
        Dimensions: {list(self.scores.keys())}
        Answer: {answer}

        Update the scores (1-5) and provide evidence (quotes).
        Return a JSON object with updates for relevant dimensions.
        """
        
        response = self.client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        
        content = response.choices[0].message.content
        if content.startswith("```json"):
            content = content.replace("```json", "").replace("```", "").strip()
        elif content.startswith("```"):
            content = content.replace("```", "").strip()
        updates = json.loads(content)
        for dim, data in updates.items():
            if dim in self.scores:
                self.scores[dim]['score'] = data.get('score', self.scores[dim]['score'])
                self.scores[dim]['evidence'].append(data.get('quote', ''))

    def generate_report(self, candidate_info: Dict[str, str]) -> str:
        """
        Generates the final structured interview report.
        """
        prompt = f"""
        Generate a comprehensive interview report for:
        Candidate: {candidate_info['name']}
        Position: {candidate_info['position']}
        Scores: {json.dumps(self.scores)}
        Transcript: {json.dumps(self.conversation_history)}

        Include:
        - Candidate Summary
        - Overall Recommendation (Strong Hire, Hire, No Hire, Strong No Hire)
        - Dimension Scores with justification
        - Key Strengths and Areas of Concern
        - Notable Quotes
        - Suggested Follow-up Questions
        """
        
        response = self.client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return response.choices[0].message.content

if __name__ == "__main__":
    # Mock usage
    pass
