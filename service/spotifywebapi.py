
from dotenv import load_dotenv
load_dotenv()

import requests
import os

# Función para obtener el token de Spotify
def get_spotify_token():
    SPOTIFY_ID = os.getenv("SPOTIFY_ID")
    SPOTIFY_SECRET = os.getenv("SPOTIFY_SECRET")

    if not SPOTIFY_ID or not SPOTIFY_SECRET:
        print("Error: SPOTIFY_ID o SPOTIFY_SECRET no están configurados en las variables de entorno.")
        return None

    TOKEN_URL = "https://accounts.spotify.com/api/token"
    HEADERS = {"Content-Type": "application/x-www-form-urlencoded"}
    DATA = {"grant_type": "client_credentials",
                "client_id": SPOTIFY_ID,
                "client_secret": SPOTIFY_SECRET}
    
    auth_token = requests.post(TOKEN_URL, headers=HEADERS, data=DATA)
    if auth_token.status_code != 200:
        print("Error al obtener el token de Spotify:", auth_token.json())
        return None
    
    
    access_token = auth_token.json()['access_token']
    TOKEN_HEADERS = {"Authorization": f"Bearer {access_token}"}
    return TOKEN_HEADERS

