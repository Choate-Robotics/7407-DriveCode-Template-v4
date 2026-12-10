import commands2
from .constants import *
from .subsystem import Indexer

class RunIndexer(commands2.Command):
    """ 
    Runs the indexer
    """
    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.addRequirements(self.subsystem)   

    def initialize(self) -> None:
        self.subsystem.run_indexer() # run_indexer runs both indexer and tower motors
    
    def execute(self) -> None:
        pass
    
    def isFinished(self) -> bool:
        return False

    def end(self, interrupted:bool) -> None:
        self.subsystem.stop_indexer() # stop_indexer stops both indexer and tower motors

class RunIndexerReversed(commands2.Command):
    """ 
    Runs the indexer in REVERSE
    """
    def __init__(self, subsystem: Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.addRequirements(self.subsystem)   

    def initialize(self) -> None:
        self.subsystem.run_indexer_tower_reverse() # runs both indexer and tower motors with -speed
    
    def execute(self) -> None:
        pass
    
    def isFinished(self) -> bool:
        return False

    def end(self, interrupted:bool) -> None:
        self.subsystem.stop_indexer() # stop_indexer stops both indexer and tower motors

class RunTower(commands2.Command):
    """
    Runs just the TOWER
    """
    def __init__(self, subsystem:Indexer):
        super().__init__()
        self.subsystem = subsystem
        self.addRequirements(self.subsystem)   

    def initialize(self) -> None:
        self.subsystem.run_tower() # runs only tower with -speed
        
    def execute(self) -> None:
        pass
    
    def isFinished(self) -> bool:
        return False

    def end(self, interrupted:bool) -> None:
        self.subsystem.stop_tower() 
    