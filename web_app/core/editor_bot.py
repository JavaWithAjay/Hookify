import os
import sys
import moviepy.editor as mp

def create_video():

    visuals_dir = os.path.join("assets", "visuals")
    audio_path = os.path.join("assets", "audio", "voiceover.mp3")

    if not os.path.exists(visuals_dir):
        print("❌ Visuals folder nahi mila")
        return False

    visuals = sorted([
        f for f in os.listdir(visuals_dir)
        if f.endswith(".mp4")
    ])

    if not visuals:
        print("❌ Koi visual nahi mila")
        return False

    print(f"✅ {len(visuals)} clips found")

    clips = []

    for visual in visuals:

        path = os.path.join(visuals_dir, visual)

        try:
            clip = mp.VideoFileClip(path)
            clips.append(clip)
        except:
            print(f"⚠️ Clip skip: {visual}")

    if not clips:
        print("❌ No valid clips")
        return False

    final = mp.concatenate_videoclips(clips)

    if os.path.exists(audio_path):

        audio = mp.AudioFileClip(audio_path)

        if final.duration > audio.duration:
            final = final.subclip(0, audio.duration)

        final = final.set_audio(audio)

    output = "final_video.mp4"

    final.write_videofile(
        output,
        codec="libx264",
        audio_codec="aac",
        fps=24
    )

    print("✅ Final video created")

    for c in clips:
        c.close()

    return True