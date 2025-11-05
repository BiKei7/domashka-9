# Подсистемы мультимедиа-центра

class TV:
    def on(self):
        print("TV is ON")

    def off(self):
        print("TV is OFF")

    def set_channel(self, channel):
        print(f"TV channel set to {channel}")


class AudioSystem:
    def on(self):
        print("Audio System is ON")

    def off(self):
        print("Audio System is OFF")

    def set_volume(self, level):
        print(f"Volume set to {level}")


class DVDPlayer:
    def play(self):
        print("DVD is PLAYING")

    def pause(self):
        print("DVD is PAUSED")

    def stop(self):
        print("DVD stopped")


class GameConsole:
    def on(self):
        print("Game Console is ON")

    def play_game(self, game_name):
        print(f"Playing game: {game_name}")


#  ФАСАД 

class HomeTheaterFacade:
    def __init__(self, tv, audio, dvd, console):
        self.tv = tv
        self.audio = audio
        self.dvd = dvd
        self.console = console

    def watch_movie(self):
        print("\n Starting movie mode ")
        self.tv.on()
        self.audio.on()
        self.audio.set_volume(15)
        self.dvd.play()

    def stop_movie(self):
        print("\n Stopping movie ")
        self.dvd.stop()
        self.audio.off()
        self.tv.off()

    def play_game(self, game_name):
        print("\n Starting game mode ")
        self.console.on()
        self.tv.on()
        self.audio.on()
        self.audio.set_volume(20)
        self.console.play_game(game_name)

    def listen_music(self):
        print("\n Music mode ")
        self.tv.on()
        self.audio.on()
        self.audio.set_volume(10)


#  Клиентский код 

if __name__ == "__main__":
    tv = TV()
    audio = AudioSystem()
    dvd = DVDPlayer()
    console = GameConsole()

    theater = HomeTheaterFacade(tv, audio, dvd, console)

    theater.watch_movie()
    theater.stop_movie()
    theater.play_game("FIFA 25")
    theater.listen_music()
