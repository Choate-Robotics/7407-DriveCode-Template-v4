#!/usr/bin/env python3
#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import commands2
from phoenix6 import HootAutoReplay

from typing import override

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

        # Robot loop timing
        self.nt_inst = NetworkTableInstance.get_default()
        self.time_table = self.nt_inst.get_table("Timing")
        self.time_pub = self.time_table.get_double_topic("Loop time").publish()
        self.time = Timer.get_monotonic_timestamp()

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
        self.add_periodic(self._time_and_ds_replay.update, 0.020, -0.001)

    @override
    def robot_periodic(self) -> None:
        current_time = Timer.get_monotonic_timestamp()
        self.time_pub.set(current_time - self.time)
        self.time = current_time

    @override
    def disabled_start(self) -> None:
        pass

    @override
    def disabled_periodic(self) -> None:
        pass

    @override
    def disabled_end(self) -> None:
        pass

    @override
    def autonomous_start(self) -> None:
        # This autonomous runs the autonomous command selected by your RobotContainer class.
        auto = self._container.get_autonomous_command()

        if auto is None:
            return

        # Reset the robot's pose if the autonomous routine has a starting pose.
        if auto.start_pose is not None:
            # TODO: Apply alliance flipping once the 2027 field is available.
            # starting_pose = get_alliance(auto.start_pose)
            starting_pose = auto.start_pose

            self._container.drivetrain.reset_pose(starting_pose)

        commands2.CommandScheduler.get_instance().schedule(auto.command)

    @override
    def autonomous_periodic(self) -> None:
        pass

    @override
    def autonomous_end(self) -> None:
        # This makes sure that the autonomous stops running when teleop starts running.
        commands2.CommandScheduler.get_instance().cancel_all()

    @override
    def teleop_start(self) -> None:
        pass

    @override
    def teleop_periodic(self) -> None:
        pass

    @override
    def teleop_end(self) -> None:
        pass

    @override
    def utility_start(self) -> None:
        # Cancels all running commands at the start of test mode
        commands2.CommandScheduler.get_instance().cancel_all()

    @override
    def utility_periodic(self) -> None:
        pass

    @override
    def utility_end(self) -> None:
        pass
