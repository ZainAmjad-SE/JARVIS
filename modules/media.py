import webbrowser
import urllib.parse


# ==========================================
# YouTube
# ==========================================

def search_youtube(query):

    query = query.strip()

    if not query:
        return False

    url = (
        "https://www.youtube.com/results?"
        "search_query="
        + urllib.parse.quote(query)
    )

    webbrowser.open(url)

    return True


# ==========================================
# Spotify
# ==========================================

def play_spotify(query):

    query = query.strip()

    if not query:
        return False

    desktop_uri = (
        "spotify:search:"
        + urllib.parse.quote(query)
    )

    try:

        webbrowser.open(desktop_uri)

    except Exception:

        pass


    return True