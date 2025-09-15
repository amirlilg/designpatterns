# Part of the complex subsystem
class Projector:
    def on(self):
        print("Projector is on")
    def off(self):
        print("Projector is off")
    def wide_screen_mode(self):
        print("Projector in widescreen mode (16:9)")

# Part of the complex subsystem
class SoundSystem:
    def on(self):
        print("Sound system is on")
    def off(self):
        print("Sound system is off")
    def set_volume(self, level):
        print(f"Sound system volume set to {level}")
    def set_surround_sound(self):
        print("Surround sound mode activated")

# Part of the complex subsystem
class Screen:
    def down(self):
        print("Theater screen is down")
    def up(self):
        print("Theater screen is up")

# Part of the complex subsystem
class Lights:
    def dim(self, level):
        print(f"Theater lights dimmed to {level}%")
    def on(self):
        print("Theater lights are on")

# WITHOUT A FACADE: Manual, complex process
projector = Projector()
sound = SoundSystem()
screen = Screen()
lights = Lights()

print("Preparing to watch a movie...")
lights.dim(10)
screen.down()
projector.on()
projector.wide_screen_mode()
sound.on()
sound.set_surround_sound()
sound.set_volume(8)
print("\nMovie is ready to play!")


# WITH FACADE: HomeTheaterFacade is our facade for specific tasks that reuqire other tasks:
class HomeTheaterFacade:
    """
    Provides a simplified interface to the home theater subsystem.
    """
    def __init__(self, projector: Projector, sound: SoundSystem, screen: Screen, lights: Lights):
        self.projector = projector
        self.sound = sound
        self.screen = screen
        self.lights = lights

    def watch_movie(self, movie_title: str):
        """A single method to start the movie experience."""
        print(f"Get ready to watch '{movie_title}'... 🍿")
        self.lights.dim(10)
        self.screen.down()
        self.projector.on()
        self.projector.wide_screen_mode()
        self.sound.on()
        self.sound.set_surround_sound()
        self.sound.set_volume(8)
        print("\nMovie is ready to play!")

    def end_movie(self):
        """A single method to shut everything down."""
        print("\nEnding the movie...")
        self.lights.on()
        self.screen.up()
        self.projector.off()
        self.sound.off()
        print("Home theater is shut down.")

# --- Client Code using the Facade ---
# Instantiate the subsystem components
p = Projector()
s = SoundSystem()
sc = Screen()
l = Lights()

# Instantiate the Facade with the components
home_theater = HomeTheaterFacade(p, s, sc, l)

# Use the simplified interface
home_theater.watch_movie("Inception")
home_theater.end_movie()