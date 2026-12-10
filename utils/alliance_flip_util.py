# from utils.field_constants import *
from wpimath import Translation2d, Translation3d, Pose2d, Pose3d, Rotation2d
from wpilib import MatchState, Alliance 
import math
from typing import overload

### Credit to Team 6328 Mechanical Advantage

def should_flip() -> bool:
    alliance = MatchState.get_alliance()
    return alliance == Alliance.RED if alliance is not None else False

def get_x(x: float) -> float:
    # return FIELD_LENGTH - x if should_flip() else x
    return 1

def get_y(y: float) -> float:
    # return FIELD_WIDTH - y if should_flip() else y
    return 1

@overload
def get_alliance(x: Pose2d) -> Pose2d: ...
@overload
def get_alliance(x: Pose3d) -> Pose3d: ...
@overload
def get_alliance(x: Rotation2d) -> Rotation2d: ...
@overload
def get_alliance(x: Translation2d) -> Translation2d: ...
@overload
def get_alliance(x: Translation3d) -> Translation3d: ...

def get_alliance(x):
    if isinstance(x, Pose2d):
        return Pose2d(get_alliance(x.translation()), get_alliance(x.rotation()))

    if isinstance(x, Pose3d):
        return Pose3d(get_alliance(x.translation()), get_alliance(x.rotation()))

    if isinstance(x, Rotation2d):
        return x.rotate_by(Rotation2d.from_degrees(180)) if should_flip() else x

    if isinstance(x, Translation2d):
        return Translation2d(get_x(x.x()), get_y(x.y()))

    if isinstance(x, Translation3d):
        return Translation3d(get_x(x.x()), get_y(x.y()), x.z())

    raise TypeError(f"Unsupported type: {type(x)}")