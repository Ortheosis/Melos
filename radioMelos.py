import vlc
import os
import requests
from rich.console import Console

console = Console()

stations = {
    "Lo-Fi": {
        "Zeno FM LoFi Hip Hop": "http://stream.zeno.fm/f3wvbbqmdg8uv",
        "SomaFM Groove Salad": "https://ice.somafm.com/groovesalad",
        "ChillHop (FluxFM)": "http://streams.fluxfm.de/Chillhop/mp3-320/streams.fluxfm.de/",
    },
    "Jazz": {
        "SomaFM Sonic Universe": "https://ice.somafm.com/sonicuniverse",
        "Classic Jazz": "http://jazz-wr01.ice.infomaniak.ch/jazz-wr01-128.mp3",
        "Jazz Fusion": "http://jazz-radio-fusion.ice.infomaniak.ch/jazz-radio-fusion-128.mp3",
    },
    "Blues": {
        "BluesWave Radio": "http://rosetta.shoutca.st:8389/",
        "Aardvark Blues FM": "http://jazzblues.ice.infomaniak.ch/jazzblues-high.mp3",
    },
    "Rock": {
        "Classic Rock": "http://rosetta.shoutca.st:8352/",
        "Rock Antenne": "http://mp3channels.webradio.antenne.de/rockantenne",
    },
    "Ambient": {
        "SomaFM Drone Zone": "https://ice.somafm.com/dronezone",
        "SomaFM Deep Space One": "https://ice.somafm.com/deepspaceone",
    },
    "Japanese City Pop":{
         "RCast Japan City Pop": "https://play.streamafrica.net/japancitypop",
         "J1 Gold Retro Stream": "http://gold.j1fm.tokyo/",
    }
}

def play_station(url): 
   instance = vlc.Instance()
   player = instance.media_player_new()
   media = instance.media_new(url)
   player.set_media(media)
   player.play()

   return player

def custom_stream():

   try: 
      
      customUrl = input("Please enter custom URL: " )
      response = requests.head(customUrl, timeout=5)

      if response.status_code >= 400:
            console.print("URL returned error code. Check the link and try again.")
            console.input("Press Enter to continue...")
            return
      else:
         player = play_station(customUrl)
         console.print("Now streaming from custom link...")
         console.input("Press Enter to stop...")
         player.stop()
   
   except requests.exceptions.RequestException:
      console.print("Could not reach that URL. Check the link and try again.")
      console.input("Press Enter to continue...")
      return

def main_menu():
   while True:
      os.system('cls' if os.name == 'nt' else 'clear')

      url = None
      station_name = None

      console.print("Welcome to Melos Radio!")

      for i, key in enumerate(stations, start=1):
         console.print(f"{i}. {key}")
      
      try: 
         genreNum = console.input("Pick a genre or input 'c' for custom url': ")

         if genreNum == 'c' or genreNum == 'C':
            custom_stream()
         
         else:

            genreNum = int(genreNum)
            genre = list(stations.keys())[genreNum - 1]

            for i, key in enumerate(stations[genre], start=1):
               console.print(f"{i}. {key}")

            stationNum = int(console.input("Pick a station number: "))

            station_name = list(stations[genre].keys())[stationNum - 1]

            url = stations[genre][station_name]

            player = play_station(url)
            console.print("Now streaming from: " + station_name)
            console.input("Press Enter to stop...")
            player.stop()

      except (IndexError, ValueError):
         console.print("\nInvalid selection. Try again.\n")
         continue

try:
   main_menu()

except KeyboardInterrupt:
   console.print("\nExiting Melos! Goodbye!")