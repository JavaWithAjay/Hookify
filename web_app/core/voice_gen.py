# ==========================================================
# VOICE GENERATOR
# ==========================================================

from gtts import gTTS
import os


class VoiceGenerator:

    def generate(self, script):

        os.makedirs(
            "assets/audio",
            exist_ok=True
        )

        output_file = (
            "assets/audio/voice.mp3"
        )

        tts = gTTS(
            text=script,
            lang="en"
        )

        tts.save(output_file)

        return output_file

# ==========================================================
# END VOICE GENERATOR
# ==========================================================