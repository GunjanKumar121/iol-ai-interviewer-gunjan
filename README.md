# IOL AI-Assisted Interviewer

An intelligent assistant designed to conduct technical interviews, assess candidates in real-time, and generate comprehensive evaluation reports.

## Overview

This tool automates the technical screening process by:
1. **Conducting Structured Interviews**: Using configurable templates to guide the conversation.
2. **Real-time Assessment**: Evaluating candidate responses against specific dimensions (Technical Knowledge, Problem Solving, etc.).
3. **Speech Integration**: Supporting voice-based interactions via STT (Whisper) and TTS (OpenAI TTS).
4. **Automated Reporting**: Generating detailed post-interview reports with scores, evidence, and recommendations.

## Architecture

- **Interviewer Engine**: Manages state, conversation flow, and LLM-based decision making.
- **Speech Module**: Handles audio transcription and voice synthesis.
- **Template System**: YAML-based configuration for different roles and rubrics.
- **Reporting Engine**: Synthesizes the transcript and scores into a professional Markdown report.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install openai PyYAML
   ```
2. **Set Environment Variables**:
   ```bash
   export OPENAI_API_KEY='your-api-key'
   ```
3. **Run a Mock Interview**:
   ```bash
   python src/main.py
   ```

## Configuration

Interview templates are stored in `templates/`. You can define:
- **Dimensions**: What to evaluate (e.g., "System Design").
- **Rubrics**: Scoring criteria (1-5).
- **Sections**: The flow of the interview.

## Deliverables

- `src/`: Core implementation.
- `templates/`: Sample interview templates.
- `reports/`: Generated evaluation reports.
- `tests/`: Unit tests for the assessment logic.
