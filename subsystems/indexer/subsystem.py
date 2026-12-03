from indexer.constants import *
from commands2 import Subsystem
import ntcore
from phoenix6 import hardware, controls,CANBus

class IndexerSubsystem(Subsystem):
    def __init__(self):
        super().__init__()
        self.indexer_motor = hardware.TalonFX(indexer_motor_id, CANbus_indexer_port) #fix later
        self.tower_motor = hardware.TalonFX(tower_motor_id, CANbus_indexer_port)
        self.control_duty_cycle = controls.DutyCycleOut(0)
        self.control_velocity = controls.VelocityTorqueCurrentFOC(0)
        self.is_running = False
        self.reversed = False

        self.table = ntcore.NetworkTable()
        self.table.get_instance().get_default().get_table("indexer")
        self.indexer_running_pub = self.table.get_boolean_topic("indexer running").publish()
        self.indexer_reversed_pub = self.table.get_boolean_topic("indexer reversed").publish()
        self.tower_motor_current_pub = self.table.get_boolean_topic("tower motor current").publish()
        self.indexer_motor_current_pub = self.table.get_boolean_topic("indexer motor current").publish()
        self.tower_motor_velocity_pub = self.table.get_boolean_topic("tower motor velocity").publish()
        self.indexer_motor_velocity_pub = self.table.get_boolean_topic("indexer motor velocity").publish()

def run_indexer(self) -> None:
    self.is_running = True
    self.reversed = False
    self.indexer_motor.set_control(self.control_duty_cycle.with_output(index_speed))
    self.tower_motor.set_control(self.control_duty_cycle.with_output(index_speed))

def reverse_indexer(self) -> None:
    self.reversed = True
    self.is_running = True
    self.indexer_motor.set_control(self.control_duty_cycle.with_output(-index_speed))
    self.tower_motor.set_control(self.control_duty_cycle.with_output(-index_speed))

def stop_both_motor(self) -> None:
    self.reversed = False
    self.is_running = False
    self.indexer_motor.set_control(self.control_duty_cycle.with_output(0))
    self.tower_motor.set_control(self.control_duty_cycle.with_output(0))

def get_indexer_motor_current(self) -> float:
    return self.indexer_motor.get_supply_current.value()

def get_tower_motor_current(self) -> float:
    return self.tower_motor.get_supply_current.value()

def get_indexer_motor_velocity(self) -> float:
    return self.indexer_motor.get_rotor_velocity.value()

def get_tower_motor_velocity(self) -> float:
    return self.tower_motor.get_rotor_velocity.value()


#Network table stuff
def update_table(self) -> None:
    """
    updates network tables
    """

    self.indexer_running_pub.set(self.indexer_running)
    self.indexer_reversed_pub.set(self.indexer_reversed)
    self.tower_motor_current_pub.set(self.get_tower_motor_current())
    self.indexer_motor_current_pub.set(self.get_indexer_motor_current())
    self.indexer_motor_velocity_pub.set(self.get_indexer_motor_velocity())
    self.tower_motor_velocity_pub.set(self.get_tower_motor_velocity())

def periodic(self):
    """
    runs periodically
    """
    self.update_table()
