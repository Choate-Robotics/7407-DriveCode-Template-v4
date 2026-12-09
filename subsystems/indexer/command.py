import commands2

from .constants import *
from .subsystem import Indexer

class RunIndexer(commands2.Command):

    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.addRequirements(self.subsystem)

    def initialize(self) -> None:
        self.subsystem.run_indexer()
        self.subsystem.run_tower()

    def execute(self) -> None:
        pass

    def isFinished(self) -> None:
        return False

    def end(self, interrupted) -> None:
        self.subsystem.stop_indexer_motor()
        self.subsystem.stop_tower_motor()

class RunIndexerReverser(commands2.Command):

    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.addRequirements(self.subsystem)

    def initialize(self) -> None:
        self.subsystem.run_indexer_reverse()
        self.subsystem.run_tower_reverse()

    def execute(self) -> None:
        pass

    def isFinished(self) -> None:
        return False

    def end(self, interrupted) -> None:
        self.subsystem.stop_indexer_motor()
        self.subsystem.stop_tower_motor()

class StopIndexer(commands2.Command):

    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.addRequirements(self.subsystem)

    def initialize(self) -> None:
        self.subsystem.stop_indexer_motor()
        self.subsystem.stop_tower_motor()

    def execute(self) -> None:
        pass

    def isFinished(self) -> None:
        return True

    def end(self, interrupted) -> None:
        self.subsystem.stop_indexer_motor()
        self.subsystem.stop_tower_motor()