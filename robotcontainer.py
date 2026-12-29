#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

from commands2.button import CommandXboxController, Trigger
# from commands2.sysid import SysIdRoutine
from phoenix6 import swerve
from wpilib import RobotState
from wpimath import Rotation2d
from wpimath.units import rotations_to_radians

from generated.tuner_constants import TunerConstants
from swerve_telemetry import SwerveTelemetry

from utils import math_utils
from subsystems import *

import autos
import tunables


class RobotContainer:
    """
    This class is where the bulk of the robot should be declared. Since Command-based is a
    "declarative" paradigm, very little robot logic should actually be handled in the :class:`.Robot`
    periodic methods (other than the scheduler calls). Instead, the structure of the robot (including
    subsystems, commands, and button mappings) should be declared here.
    """

    def __init__(self) -> None:

        # Setting up bindings for necessary control of the swerve drive platform
        self._drive = (
            swerve.requests.FieldCentric()
            .with_drive_request_type(
                swerve.SwerveModule.DriveRequestType.OPEN_LOOP_VOLTAGE
            )  # Use open-loop control for drive motors
        )
        self._brake = swerve.requests.SwerveDriveBrake()
        self._point = swerve.requests.PointWheelsAt()
        self._forward_straight = (
            swerve.requests.RobotCentric()
            .with_drive_request_type(
                swerve.SwerveModule.DriveRequestType.OPEN_LOOP_VOLTAGE
            )
        )

        self._logger = SwerveTelemetry(max_speed)

        self.driver_controller = CommandXboxController(0)
        self.operator_controller = CommandXboxController(1)

        self.driver_controller.get_controller().set_left_x_deadband(0.0)
        self.driver_controller.get_controller().set_left_y_deadband(0.0)
        self.driver_controller.get_controller().set_right_x_deadband(0.0)
        self.driver_controller.get_controller().set_right_y_deadband(0.0)

        self.operator_controller.get_controller().set_left_x_deadband(0.0)
        self.operator_controller.get_controller().set_left_y_deadband(0.0)  
        self.operator_controller.get_controller().set_right_x_deadband(0.0)
        self.operator_controller.get_controller().set_right_y_deadband(0.0)

        self.drivetrain = TunerConstants.create_drivetrain()

        # Initialize auto chooser
        self.auto_selection = tunables.Selectable[autos.AutoRoutine]()

        self.auto_selection.add_default("Leave", autos.leave(self))

        tunables.publish("Auto", self.auto_selection)

        # Configure the button bindings
        self.configure_button_bindings()

    def _drive_request(self):
        # Note that X is defined as forward according to WPILib convention,
        # and Y is defined as to the left according to WPILib convention.
        vx, vy = math_utils.radial_curve(
            -self.driver_controller.get_left_y(),
            -self.driver_controller.get_left_x(),
            translation_deadband_min,
            translation_deadband_max,
        )

        return (
            self._drive.with_velocity_x(vx * max_speed)  # Drive forward with negative Y (forward)
            .with_velocity_y(vy * max_speed)  # Drive left with negative X (left)
            .with_rotational_rate(
                math_utils.curve(-self.driver_controller.get_right_x(), deadband, curve) * max_angular_rate
            )  # Drive counterclockwise with negative X (left)
        )

    def configure_button_bindings(self) -> None:
        """
        Use this method to define your button->command mappings. Buttons can be created by
        instantiating a :GenericHID or one of its subclasses (Joystick or XboxController),
        and then passing it to a JoystickButton.
        """

        # Note that X is defined as forward according to WPILib convention,
        # and Y is defined as to the left according to WPILib convention.
        self.drivetrain.set_default_command(
            # Drivetrain will execute this command periodically
            self.drivetrain.apply_request(self._drive_request)
        )

        # Idle while the robot is disabled. This ensures the configured
        # neutral mode is applied to the drive motors while disabled.
        idle = swerve.requests.Idle()
        Trigger(RobotState.is_disabled).while_true(
            self.drivetrain.apply_request(lambda: idle).ignoring_disable(True)
        )

        self.driver_controller.a().while_true(self.drivetrain.apply_request(lambda: self._brake))
        self.driver_controller.b().while_true(
            self.drivetrain.apply_request(
                lambda: self._point.with_module_direction(
                    Rotation2d(-self.driver_controller.get_left_y(), -self.driver_controller.get_left_x())
                )
            )
        )

        self.driver_controller.dpad_up().while_true(
            self.drivetrain.apply_request(
                lambda: self._forward_straight.with_velocity_x(0.5).with_velocity_y(0)
            )
        )
        self.driver_controller.dpad_down().while_true(
            self.drivetrain.apply_request(
                lambda: self._forward_straight.with_velocity_x(-0.5).with_velocity_y(0)
            )
        )

        # Run SysId routines when holding back (view)/start (menu) and X/Y.
        # Note that each routine should be run exactly once in a single log.
        # sys_id_target = CommandSwerveDrivetrain.SysIdTarget.TRANSLATION
        # (self.driver_controller.view() & self.driver_controller.y()).while_true(
        #     self.drivetrain.sys_id_dynamic(
        #         sys_id_target, SysIdRoutine.Direction.FORWARD
        #     )
        # )
        # (self.driver_controller.view() & self.driver_controller.x()).while_true(
        #     self.drivetrain.sys_id_dynamic(
        #         sys_id_target, SysIdRoutine.Direction.REVERSE
        #     )
        # )
        # (self.driver_controller.menu() & self.driver_controller.y()).while_true(
        #     self.drivetrain.sys_id_quasistatic(
        #         sys_id_target, SysIdRoutine.Direction.FORWARD
        #     )
        # )
        # (self.driver_controller.menu() & self.driver_controller.x()).while_true(
        #     self.drivetrain.sys_id_quasistatic(
        #         sys_id_target, SysIdRoutine.Direction.REVERSE
        #     )
        # )

        # reset the field-centric heading on left bumper press
        self.driver_controller.left_bumper().on_true(
            self.drivetrain.run_once(self.drivetrain.seed_field_centric)
        )

        self.drivetrain.register_telemetry(
            lambda state: self._logger.telemeterize(state)
        )

    def get_autonomous_command(self) -> autos.AutoRoutine | None:
        """
        Use this to pass the autonomous command to the main {@link Robot} class.

        :returns: the command to run in autonomous
        """
        return self.auto_selection.get_selected()
