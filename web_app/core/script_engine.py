# ==========================================================
# SCRIPT ENGINE
# ==========================================================

import random


class ScriptEngine:

    def generate(self, topic):

        hooks = [

            f"Did you know the hidden truth about {topic}?",

            f"This shocking story about {topic} changed everything.",

            f"Nobody expected this to happen with {topic}.",

            f"The internet is talking about {topic}.",

            f"This fact about {topic} will surprise you."
        ]

        body = [

            f"{topic} became one of the most discussed topics online.",

            f"Millions of people have watched videos related to {topic}.",

            f"This story creates strong emotions and curiosity.",

            f"Many creators use topics like {topic} to go viral.",

            f"The truth behind {topic} is more interesting than people think."
        ]

        ending = [

            "Follow for more viral stories.",

            "Subscribe for more amazing content.",

            "More unbelievable facts coming soon.",

            "Stay curious and keep learning.",

            "See you in the next video."
        ]

        return f"""

{random.choice(hooks)}

{random.choice(body)}

{random.choice(ending)}

""".strip()

# ==========================================================
# END SCRIPT ENGINE
# ==========================================================