import os
import requests

class StockDownloader:

    def download(self):

        os.makedirs("assets/visuals", exist_ok=True)

        url = "https://videos.pexels.com/video-files/855289/855289-hd_1920_1080_25fps.mp4"

        output = "assets/visuals/video1.mp4"

        r = requests.get(url)

        with open(output, "wb") as f:
            f.write(r.content)

        return output