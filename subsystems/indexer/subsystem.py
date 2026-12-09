from constants import *
#from phoenix6.hardware import CANcoder
import ntcore
from phoenix6 import hardware, controls #StatusSignal, , configs, , signals 
import commands2
from utils.phoenix_util import apply_config

class Indexer(commands2.Subsystem):
    # Hello world
    def __init__(self):
        super().__init__()

        # Set initial settings
        self.control_duty_cycle = controls.DutyCycleOut(0) # voltage sent to motor 
        self.control_velocity = controls.VelocityTorqueCurrentFOC(0) # target velocity 

        # Indexer Attributes
        self.indexer_running = False
        #self.moving = False
        self.indexer_reversed = False

        # Connect motors 
        self.indexer_motor = hardware.TalonFX( indexer_motor_id, canbus )
        # Deprecated: self.indexer _motor: hardware.TalonFX = hardware.TalonFX(indexer_motor_id, "canivore")
        self.tower_motor = hardware.TalonFX( tower_motor_id,canbus )

        # Apply configs
        apply_config(self.indexer_motor, indexer_config) 
        apply_config(self.tower_motor, tower_config) # replace with indexer configs? in constants

        self.setup_table()

    def run_indexer(self):
        self.indexer_motor.set_control(
            self.control_duty_cycle.with_output(indexer_speed)
        )

    def run_indexer_reverse(self):
        self.indexer_motor.set_control(
            self.control_duty_cycle.with_output(-indexer_speed)
        )

    def stop_indexer(self):
        self.indexer_motor.set_control(
            self.control_duty_cycle.with_output(0)
        )

    def setup_table(self):
        self.table = ntcore.NetworkTable()
        self.table.get_instance().get_default().get_table("indexer")
        self.indexer_running_pub = self.table.get_boolean_topic("indexer running").publish()
        self.indexer_reversed_pub = self.table.get_boolean_topic("indexer reversed").publish()
        self.tower_motor_current_pub = self.table.get_boolean_topic("tower motor current").publish()
        self.indexer_motor_current_pub = self.table.get_boolean_topic("indexer motor current").publish()
        self.indexer_motor_velocity_pub = self.table.get_boolean_topic("indexer motor velocity").publish()
        self.tower_motor_velocity_pub = self.table.get_boolean_topic("tower motor velocity").publish()

    def update_table(self):
        self.indexer_running_pub.set(self.indexer_running)
        self.indexer_reversed_pub.set(self.indexer_reversed)

        #self.tower_motor_current_pub.set(self.get_tower_motor_current())
        #self.indexer_motor_current_pub.set(self.get_indexer_motor_current())
        #self.indexer_motor_velocity_pub.set(self.get_indexer_motor_velocity())
        #self.tower_motor_velocity_pub.set(self.get_tower_motor_velocity())

    def periodic(self):
        self.update_table()
    
    #def get_indexer_motor_current(self) -> float:
    #def get_indexer_motor_velocity(self) -> float: