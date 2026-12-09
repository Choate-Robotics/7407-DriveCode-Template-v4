import commands2

from .constants import *
from .subsystem import Indexer

class RunIndexer(commands2.Command):

    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.add_requirements(self.subsystem)

    def initialize(self) -> None:
        self.subsystem.run_indexer()
        self.subsystem.run_tower()

    def execute(self) -> None:
        pass

    def isFinished(self) -> bool:
        return False

    def end(self, interrupted) -> None:
        self.subsystem.stop_indexer()
        self.subsystem.stop_tower()

class RunIndexerReversed(commands2.Command):

    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.add_requirements(self.subsystem)

    def initialize(self) -> None:
        self.subsystem.run_indexer_reverse()
        self.subsystem.run_tower_reverse()

    def execute(self) -> None:
        pass

    def isFinished(self) -> bool:
        return False

    def end(self, interrupted) -> None:
        self.subsystem.stop_indexer()
        self.subsystem.stop_tower()

class StopIndexer(commands2.Command):

    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.add_requirements(self.subsystem)

    def initialize(self) -> None:
        self.subsystem.stop_indexer()
        self.subsystem.stop_tower()

    def execute(self) -> None:
        pass

    def isFinished(self) -> bool:
        return True

    def end(self, interrupted) -> None:
        self.subsystem.stop_indexer()
        self.subsystem.stop_tower()

class RunTower(commands2.Command):

    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.add_requirements(self.subsystem)

    def initialize(self) -> None:
        self.subsystem.run_tower()

    def execute(self) -> None:
        pass

    def isFinished(self) -> bool:
        return False

    def end(self, interrupted) -> None:
        self.subsystem.stop_tower()