# ==========================================================
# GEMINI SCRIPT GENERATOR
# ==========================================================

import google.generativeai as genai


class GeminiScriptGenerator:

    def __init__(self):

        genai.configure(
            api_key="AQ.Ab8RN6KXM7E9MqMe2WgTspCP5iFkrIYek9cAsST922Gqxeeg0A"
        )

        self.model = genai.GenerativeModel(
            "gemini-2.0-flash"
        )

    def generate(self, topic):

        prompt = f"""
Create a YouTube Shorts script.

Topic: {topic}

Rules:
- Hook in first sentence
- Emotional storytelling
- 80-120 words
- Short sentences
- End with CTA
- Return only script
"""

        response = self.model.generate_content(
            prompt
        )

        return response.text

# ==========================================================
# END GEMINI SCRIPT GENERATOR
# ==========================================================