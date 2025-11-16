from abc import ABC, abstractmethod

class MediaPlayer(ABC):
    @abstractmethod
    def play(self, audio_type, filename):
        pass

class AudioPlayer(MediaPlayer):
    def play(self, audio_type, filename):
        if audio_type == "mp3":
            print(f"Воспроизведение mp3 файла: {filename}")
        else:
            print(f"Не поддерживаемый формат: {audio_type}")

class AdvancedMediaPlayer(ABC):
    @abstractmethod
    def play_vlc(self, filename):
        pass
    
    @abstractmethod
    def play_mp4(self, filename):
        pass

class VlcPlayer(AdvancedMediaPlayer):
    def play_vlc(self, filename):
        print(f"Воспроизведение vlc файла: {filename}")
    
    def play_mp4(self, filename):

        pass

class Mp4Player(AdvancedMediaPlayer):
    def play_vlc(self, filename):

        pass
    
    def play_mp4(self, filename):
        print(f"Воспроизведение mp4 файла: {filename}")


class MediaAdapter(MediaPlayer):
    def __init__(self, audio_type):
        self.advanced_music_player = None
        
        if audio_type == "vlc":
            self.advanced_music_player = VlcPlayer()
        elif audio_type == "mp4":
            self.advanced_music_player = Mp4Player()
    
    def play(self, audio_type, filename):
        if audio_type == "vlc":
            self.advanced_music_player.play_vlc(filename)
        elif audio_type == "mp4":
            self.advanced_music_player.play_mp4(filename)

class EnhancedAudioPlayer(AudioPlayer):
    def __init__(self):
        self.media_adapter = None
    
    def play(self, audio_type, filename):
        if audio_type == "mp3":
            super().play(audio_type, filename)
        elif audio_type in ["vlc", "mp4"]:
            self.media_adapter = MediaAdapter(audio_type)
            self.media_adapter.play(audio_type, filename)
        else:
            print(f"Не поддерживаемый формат: {audio_type}")

class CelsiusThermometer:
    def get_temperature(self):
        return 25 

class FahrenheitThermometer:
    def get_temperature_f(self):
        return 77  

class TemperatureAdapter:
    def __init__(self, fahrenheit_thermometer):
        self.thermometer = fahrenheit_thermometer
    
    def get_temperature(self):
        f_temp = self.thermometer.get_temperature_f()
        c_temp = (f_temp - 32) * 5 / 9
        return round(c_temp, 1)
    