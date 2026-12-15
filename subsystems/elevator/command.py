import commands2

from .constants import *
from .subsystem import Elevator

class SetElevator(commands2.Command):

    def __init__(self, subsystem: Elevator, position: float):
        super().__init__()
        self.subsystem = subsystem
        self.position = position
        self.add_requirements(self.subsystem)

    def initialize(self) -> None:
        self.subsystem.set_position(self.position)

    def execute(self) -> None:
        pass

    def isFinished(self) -> None:
        return False

    def end(self, interrupted) -> None:
        self.subsystem.stop_elevator()

    

