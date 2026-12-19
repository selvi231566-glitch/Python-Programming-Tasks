from abc import ABC, abstractmethod
class Playable(ABC):
    @abstractmethod
    def play(self):
        pass
class Music(Playable):
    def play(self):
        print("Playing music...")
m = Music()
m.play()