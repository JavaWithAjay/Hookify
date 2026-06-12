# ==========================================================
# VIDEO PIPELINE
# ==========================================================

import random
from web_app.core.gemini_script_generator import GeminiScriptGenerator


class VideoPipeline:

    def __init__(self):

        self.script_generator = GeminiScriptGenerator()

    def generate_video(self, topic):

        topic = topic.strip()

        if self.is_blocked_topic(topic):

            return {
                "topic": topic,
                "script": "This topic is not allowed.",
                "voice": "blocked.mp3",
                "video": "blocked.mp4"
            }

        script = self.script_generator.generate(topic)

        return {
            "topic": topic,
            "script": script,
            "voice": "pending",
            "video": "pending"
        }

    def is_blocked_topic(self, topic):

        blocked_words = [
            "fuck",
            "sex",
            "porn",
            "nude",
            "adult",
            "xxx",
            "rape"
        ]

        topic = topic.lower()

        for word in blocked_words:

            if word in topic:
                return True

        return False

    def generate_script(self, topic):

        hooks = [
            f"Did you know {topic} can change the world?",
            f"This is the hidden truth about {topic}.",
            f"Nobody talks about this reality of {topic}.",
            f"The future of {topic} is shocking.",
            f"This topic might completely change your thinking about {topic}."
        ]

        endings = [
            "Follow for more amazing facts!",
            "More crazy content coming soon!",
            "This can easily become a viral short video.",
            "Stay tuned for more AI generated content!",
            "This topic is highly engaging for short videos."
        ]

        return f"""
{random.choice(hooks)}

{random.choice(endings)}
"""

# ==========================================================
# END VIDEO PIPELINE
# ==========================================================