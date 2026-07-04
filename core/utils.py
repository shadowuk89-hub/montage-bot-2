import re

def get_youtube_id(url: str):
    patterns = [
        r"v=([a-zA-Z0-9_-]{11})",
        r"youtu\.be/([a-zA-Z0-9_-]{11})",
        r"shorts/([a-zA-Z0-9_-]{11})",
    ]

    for p in patterns:
        match = re.search(p, url)
        if match:
            return match.group(1)
    return None


def get_thumb(url: str):
    vid = get_youtube_id(url)
    if not vid:
        return None
    return f"https://img.youtube.com/vi/{vid}/maxresdefault.jpg"
