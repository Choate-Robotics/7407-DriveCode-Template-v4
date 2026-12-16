from typing import TYPE_CHECKING

from phoenix6.swerve import requests
from commands2 import SequentialCommandGroup

from .auto_routine import AutoRoutine

if TYPE_CHECKING:
    from robotcontainer import RobotContainer


def auto(robot_container: "RobotContainer") -> AutoRoutine:
    drivetrain = robot_container.drivetrain
    drive = requests.RobotCentric()
    brake = requests.SwerveDriveBrake()

    command = SequentialCommandGroup(
        # Drive forward at 0.5 m/s for two seconds.
        drivetrain.apply_request(
            lambda: drive.with_velocity_x(0.5)
            .with_velocity_y(0)
            .with_rotational_rate(0)
        ).with_timeout(2.0),

        # Stop and hold the drivetrain for the rest of autonomous.
        drivetrain.apply_request(lambda: brake),
    )

    return AutoRoutine(command)