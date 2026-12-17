class Processer:
    def __init__(self, model: str) -> None:
        self.model = model

    def __str__(self) -> str:
        return f"{self.model}"

    def show_processor(self) -> None:
        print(f"{self.model}")


class Screen:
    def __init__(self, size: float) -> None:
        self.size = size

    def screen_size(self) -> None:
        print(f"{self.size} method")

    def __str__(self)-> str:
        return f"{self.size}inch"   

class Storage:
    def __init__(self, capacity_tb: float) -> None:
        self.capacity_tb = capacity_tb

    def __str__(self) ->str:
        return f"{self.capacity_tb}tb"

    def storage_size(self) -> None:
        print(str(self))


"""
Replica of has a relation\ Compostion realtion
"""


class Computer:
    def __init__(
        self,
        name: str,
        processer: Processer,
        screen: Screen,
        storage: Storage,
    ) -> None:
        self.name = name
        self.processer = processer
        self.storge = storage
        self.screen = screen

    def build_computer(self) -> None:
        print("*" * 35)
        print(f"Processor: {self.processer}")
        print(f"Brand: {self.name}")
        print(f"Stoarge: {self.storge}")
        print(f"Screen {self.screen}")
        print("*" * 35)



gmaing_processor = Processer("intel")
gmaing_screen = Screen(21.5)
gmaing_storage = Storage(1)

mac_processor = Processer("m5")
mac_screen = Screen(23.5)
mac_storage = Storage(2)

gaming_obj= Computer("Acer gaming",gmaing_processor,gmaing_screen,gmaing_storage)
mac_obj= Computer("Mac ",mac_processor,mac_screen, mac_storage)

computers = {
    "Mac": mac_obj,
    "Gamning": gaming_obj
}

for pc in computers.values():
    pc.build_computer()