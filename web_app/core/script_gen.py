import json
import os

class ScriptGenerator:

    def generate(self, topic):

        os.makedirs("assets/scripts", exist_ok=True)

        script = {
            "topic": topic,
            "scenes": [
                {
                    "text": f"3 amazing facts about {topic}"
                },
                {
                    "text": f"The truth about {topic}"
                },
                {
                    "text": f"This will shock you about {topic}"
                },
                {
                    "text": f"Follow for more facts like {topic}"
                }
            ]
        }

        with open("assets/scripts/latest_script.json", "w") as f:
            json.dump(script, f, indent=2)

        return script