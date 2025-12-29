import os
from openai import OpenAI

class SpeechProcessor:
    def __init__(self):
        self.client = OpenAI()

    def transcribe(self, audio_file_path: str) -> str:
        """
        Transcribes audio to text using Whisper.
        """
        if not os.path.exists(audio_file_path):
            return "Mock transcription: The candidate said they love Python."
            
        with open(audio_file_path, "rb") as audio_file:
            transcript = self.client.audio.transcriptions.create(
                model="whisper-1", 
                file=audio_file
            )
        return transcript.text

    def speak(self, text: str, output_path: str = "response.mp3"):
        """
        Converts text to speech using OpenAI TTS.
        """
        response = self.client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=text
        )
        response.stream_to_file(output_path)
        print(f"Audio response saved to {output_path}")
