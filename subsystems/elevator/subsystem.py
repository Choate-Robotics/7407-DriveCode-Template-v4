from .constants import *
from commands2 import Subsystem
from phoenix6 import hardware, controls
import ntcore
from utils.phoenix_utils import apply_config

class Elevator(Subsystem):

    def __init__(self):
        super().__init__()
        self.elevator_motor : hardware.TalonFX = hardware.TalonFX(elevator_motor_id, CANBus_port)
        self.elevator_motor_right : hardware.TalonFX = hardware.TalonFX(elevator_motor_right_id, CANBus_port)

        self.control_duty_cycle = controls.DutyCycleOut(0)
        self.control_velocity = controls.VelocityTorqueCurrentFOC(0)
        self.motion_magic = controls.MotionMagicDutyCycle(0)
        
        self.elevator_config = elevator_config

        self.elevator_running: bool = False
        self.elevator_reversed: bool = False   
        self.elevator_zeroed: bool = False 

        apply_config(self.elevator_motor, self.elevator_config)
        self.elevator_motor_right.set_control(controls.Follower(elevator_motor_id, signals.MotorAlignmentValue.OPPOSED))

        self.table = ntcore.NetworkTableInstance.get_default().get_table("elevator")
        self.elevator_running_pub = self.table.get_boolean_topic("elevator running").publish()
        self.elevator_reversed_pub = self.table.get_boolean_topic("elevator reversed").publish()
        self.elevator_motor_current_pub = self.table.get_double_topic("elevator motor current").publish()
        self.elevator_motor_velocity_pub = self.table.get_double_topic("elevator motor velocity").publish()
        self.elevator_position = self.table.get_double_topic("elevator position").publish()
        self.elevator_zeroed_pub = self.table.get_boolean_topic("elevator zeroed").publish()

    def run_elevator(self):
        self.elevator_motor.set_control(
            self.control_duty_cycle.with_output(elevator_speed)
        )

        self.elevator_running = True
        self.elevator_reversed: bool = False

    def run_elevator_reverse(self):
        self.elevator_motor.set_control(
            self.control_velocity.with_velocity(-elevator_speed)
        )

        self.elevator_running = True
        self.elevator_reversed: bool = True

    def set_position(self, position: float):

        self.elevator_motor.set_control(self.motion_magic.with_position(position))

    def get_position(self) -> float:
        return self.elevator_motor.get_position().value

    def zero_position(self):
        self.elevator_motor.set_position(0)

        self.elevator_zeroed = True

    def stop_elevator(self):
        self.elevator_motor.set_control(
            self.control_duty_cycle.with_output(0)
        )

        self.elevator_running = False
        self.elevator_reversed: bool = False

    def get_elevator_current(self) -> float:
        return self.elevator_motor.get_supply_current().value

    def get_elevator_velocity(self) -> float:
        return self.elevator_motor.get_rotor_velocity().value

    def update_table(self):

        self.elevator_running_pub.set(self.elevator_running)
        self.elevator_reversed_pub.set(self.elevator_reversed)
        self.elevator_motor_current_pub.set(self.get_elevator_current())
        self.elevator_motor_velocity_pub.set(self.get_elevator_velocity())
        self.elevator_position.set(self.get_position())
        self.elevator_zeroed_pub.set(self.elevator_zeroed)

    def periodic(self):
        if NT_ELEVATOR:
            self.update_table()
