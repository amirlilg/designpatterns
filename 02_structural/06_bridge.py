import abc

# The Implementation Interface (the "Bridge")
# This defines what our platform-specific code must be able to do.
class PlaybackAPI(abc.ABC):
    @abc.abstractmethod
    def play_media(self, filename: str):
        pass

    @abc.abstractmethod
    def set_volume(self, level: int):
        pass

# Concrete Implementations for each OS
class WindowsAPI(PlaybackAPI):
    def play_media(self, filename: str):
        print(f"Windows DirectShow: Playing '{filename}'")

    def set_volume(self, level: int):
        print(f"Windows DirectShow: Setting volume to {level}%")

class MacOSAPI(PlaybackAPI):
    def play_media(self, filename: str):
        print(f"MacOS AVFoundation: Playing '{filename}'")

    def set_volume(self, level: int):
        print(f"MacOS AVFoundation: Setting volume to {level}%")



# The Abstraction
# It holds a reference to an implementation object (the bridge).
class MediaPlayer:
    def __init__(self, api: PlaybackAPI):
        self._api = api # This is the bridge!

    def play(self, filename: str):
        self._api.play_media(filename)

    def set_volume(self, level: int):
        self._api.set_volume(level)

# Refined Abstractions
# These add more features but still delegate the platform work.
class VideoPlayer(MediaPlayer):
    def enable_subtitles(self, lang: str):
        print(f"Enabling subtitles in '{lang}'")

    # We could even override methods
    def play(self, filename: str):
        print("VideoPlayer: Preparing video buffer...")
        super().play(filename)



# --- Let's run our app on Windows ---
print("--- Running on Windows ---")
windows_api = WindowsAPI()

# Use a basic audio player on Windows
audio_player_win = MediaPlayer(windows_api)
audio_player_win.play("song.mp3")
audio_player_win.set_volume(80)

print("-" * 20)

# Use a video player on Windows
video_player_win = VideoPlayer(windows_api)
video_player_win.play("movie.mp4")
video_player_win.enable_subtitles("English")
video_player_win.set_volume(60)



# --- Now, let's run the SAME app on macOS ---
print("\n--- Running on macOS ---")
macos_api = MacOSAPI()

# Use a video player on macOS by simply swapping the implementation
video_player_mac = VideoPlayer(macos_api)
video_player_mac.play("documentary.mkv")
video_player_mac.set_volume(95)