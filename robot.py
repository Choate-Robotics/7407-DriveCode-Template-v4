#!/usr/bin/env python3
#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import commands2
from phoenix6 import HootAutoReplay, HootReplay

from robotcontainer import RobotContainer
from utils.alliance_flip_util import get_alliance

from ntcore import NetworkTableInstance
from wpilib import Timer
from utils.local_logger import start_logging


class MyRobot(commands2.TimedCommandRobot):
    """
    Command v2 robots are encouraged to inherit from TimedCommandRobot, which
    has an implementation of robot_periodic which runs the scheduler for you
    """

    def __init__(self) -> None:
        """
        This function is run when the robot is first started up and should be used for any
        initialization code.
        """
        super().__init__()
        start_logging()

        self._replay = HootReplay("./logs/example.hoot")

        # Robot loop timing
        self.nt_inst = NetworkTableInstance.get_default()
        self.time_table = self.nt_inst.get_table("Timing")
        self.time_pub = self.time_table.get_double_topic("Loop time").publish()
        self.time = Timer.get_monotonic_timestamp()

        self._autonomous_command: commands2.Command | None = None
        # Instantiate our RobotContainer.  This will perform all our button bindings, and put our
        # autonomous chooser on the dashboard.
        self._container = RobotContainer()

        # log and replay timestamp and Driver Station data
        self._time_and_ds_replay = (
            HootAutoReplay()
            .with_timestamp_replay()
            .with_driver_station_replay()
            .with_joystick_replay()
        )
        self.add_periodic(self._time_and_ds_replay.update, self.DEFAULT_PERIOD, -0.001)

    def robot_periodic(self) -> None:
        current_time = Timer.get_monotonic_timestamp()
        self.time_pub.set(current_time - self.time)
        self.time = current_time

    def disabled_init(self) -> None:
        pass

    def disabled_periodic(self) -> None:
        pass

    def disabled_exit(self) -> None:
        pass

    def autonomous_init(self) -> None:
        # This autonomous runs the autonomous command selected by your RobotContainer class.
        self.auto = self._container.get_autonomous_command()

        # Reset the robot's pose if the autonomous routine has a starting pose.
        if self.auto.start_pose is not None:
            # TODO: Apply alliance flipping once the 2027 field is available.
            # starting_pose = get_alliance(auto.start_pose)
            starting_pose = self.auto.start_pose

            self._container.drivetrain.reset_pose(starting_pose)
            
        if self.auto:
            commands2.CommandScheduler.get_instance().schedule(
                self.auto.command
            )

    def autonomous_periodic(self) -> None:
        pass

    def autonomous_exit(self) -> None:
        pass

    def teleop_init(self) -> None:
        # This makes sure that the autonomous stops running when teleop starts running.
        if self._autonomous_command:
            commands2.CommandScheduler.get_instance().cancel(self._autonomous_command)

    def teleop_periodic(self) -> None:
        pass

    def teleop_exit(self) -> None:
        pass

    def utility_init(self) -> None:
        # Cancels all running commands at the start of test mode
        commands2.CommandScheduler.get_instance().cancel_all()

    def utility_periodic(self) -> None:
        pass

    def utility_exit(self) -> None:
        pass
