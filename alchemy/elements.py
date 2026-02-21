

class Element:

    def __init__(self, name) -> None:
        self.name = name

    def create(self) -> str:
        return f"{self.name} element created"


def create_fire() -> str:
    return Element("Fire").create()


def create_water() -> str:
    return Element("Water").create()

def create_earth() -> str:
    return Element("Earth").create()

def create_air() -> str:
    return Element("Air").create()
