import sys
import os
from interviewer import AIInterviewer
from speech import SpeechProcessor

def run_mock_interview():
    print("--- Starting AI-Assisted Interview ---")
    
    template_path = "templates/backend-engineer.yaml"
    interviewer = AIInterviewer(template_path)
    speech = SpeechProcessor()
    
    candidate_info = {
        "name": "John Doe",
        "position": "Senior Backend Engineer"
    }

    # Mocking a 3-turn conversation
    mock_answers = [
        "I built a distributed task queue that handled 10k requests per second using Redis and Go.",
        "I would use a sliding window algorithm with Redis to track requests per user.",
        "Optimistic locking assumes no conflict and checks at commit, while pessimistic locking locks the record upfront."
    ]

    for i in range(3):
        # 1. Get next question
        question = interviewer.get_next_question()
        print(f"AI: {question}")
        
        # 2. Simulate candidate answer (in real life, this would be audio -> STT)
        answer = mock_answers[i]
        print(f"Candidate: {answer}")
        
        # 3. Process answer
        interviewer.process_answer(answer)
        interviewer.conversation_history.append({"role": "assistant", "content": question})

    # 4. Generate Report
    print("\n--- Generating Interview Report ---")
    report = interviewer.generate_report(candidate_info)
    
    report_path = f"reports/{candidate_info['name'].replace(' ', '_')}_report.md"
    with open(report_path, "w") as f:
        f.write(report)
    
    print(f"Report saved to {report_path}")
    print("\nReport Preview:")
    print(report[:500] + "...")

if __name__ == "__main__":
    run_mock_interview()
