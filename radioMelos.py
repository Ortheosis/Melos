import vlc
from rich.console import Console

console = Console()


stations = {
    "Lo-Fi": {
        "LoFi Hip Hop": "http://stream.zeno.fm/f3wvbbqmdg8uv",
   }
}

def play_station(url): 
   instance = vlc.Instance()
   player = instance.media_player_new()
   media = instance.media_new(url)
   player.set_media(media)
   player.play()

   return player

def main_menu():
   console.print("Welcome to Melos Radio!")

   for i, key in enumerate(stations, start=1):
      console.print(f"{i}. {key}")
   
   genreNum = int(console.input("Pick a genre number: "))
   
   genre = list(stations.keys())[genreNum - 1]

   for i, key in enumerate(stations[genre], start=1):
      console.print(f"{i}. {key}")

   stationNum = int(console.input("Pick a station number: "))

   station_name = list(stations[genre].keys())[stationNum - 1]
   
   url = stations[genre][station_name]

   player = play_station(url)
   console.input("Press Enter to stop...")
   player.stop()


main_menu()