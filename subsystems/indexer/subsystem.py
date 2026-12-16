from constants import *
import ntcore
from phoenix6 import hardware, controls #StatusSignal, , configs, , signals 
import commands2
from utils.phoenix_utils import apply_config


class Indexer(commands2.Subsystem):
    def __init__(self):
        super().__init__()

        # Set initial settings
        self.control_duty_cycle = controls.DutyCycleOut(0) # voltage sent to motor
        # 0 is Proportion of supply voltage to apply in fractional units between -1 and +1
        self.control_velocity = controls.VelocityTorqueCurrentFOC(0) # target velocity 

        # Indexer Attributes
        self.indexer_running = False
        self.indexer_reversed = False
        self.is_running = False
        self.reversed = False
        print(self.indexer_running)

        # Connect motors 
        self.indexer_motor = hardware.TalonFX( indexer_motor_id, canbus )
        self.tower_motor = hardware.TalonFX( tower_motor_id,canbus )

        # Apply configs
        apply_config(self.indexer_motor, indexer_config) 
        apply_config(self.tower_motor, tower_config) # replace with indexer configs? in constants

        # Run table initialization method
        self.setup_table()

# ---------------------------- RUN AND STOP ----------------------------
    def run_indexer(self):
        self.indexer_motor.set_control(
            self.control_duty_cycle.with_output(indexer_speed)
        )
        self.is_running = True
        self.reversed = False

    def run_tower(self):
        self.tower_motor.set_control(
            self.control_duty_cycle.with_output(tower_speed)
        )
        self.is_running = True
        self.reversed = False

    def run_indexer_tower_reverse(self):
        self.indexer_motor.set_control(
            self.control_duty_cycle.with_output(-indexer_speed)
        )
        self.tower_motor.set_control(
            self.control_duty_cycle.with_output(tower_speed)
        )
        self.is_running = True
        self.reversed = True

    def stop_indexer(self):
        self.indexer_motor.set_control(
            self.control_duty_cycle.with_output(0)
        )
        self.is_running = False
        self.reversed = False

    def stop_tower(self):
        self.tower_motor.set_control(
            self.control_duty_cycle.with_output(0)
        )
        self.is_running = False
        self.reversed = False

# ---------------------------- GETTERS ----------------------------
    # Returns the motor's supply current 
    # Motor methods are from https://api.ctr-electronics.com/phoenix6/latest/python/autoapi/phoenix6/hardware/core/core_talon_fx/index.html
    def get_motor_current(self, motor) -> float:
        return motor.get_supply_current().value 

    # Return the motor velocity (mechanism rotations per second) in [-512,512]
    def get_motor_velocity(self, motor) -> float:
        return motor.get_velocity().value

    # Return the motor rotor velocity in [-512,512]
    def get_motor_rotor_velocity(self,motor) -> float:
        return motor.get_rotor_velocity().value
    
# ---------------------------- TABLE METHODS ----------------------------
    def setup_table(self):
        # Initialize the table
        self.table = ntcore.NetworkTable()
        self.table.get_instance().get_default().get_table("indexer")

        # Boolean topics
        self.indexer_running_pub = self.table.get_boolean_topic("indexer running").publish()
        self.indexer_reversed_pub = self.table.get_boolean_topic("indexer reversed").publish()

        # Floating point num topics 
        self.tower_motor_current_pub = self.table.get_float_topic("tower motor current").publish()
        self.indexer_motor_current_pub = self.table.get_float_topic("indexer motor current").publish()

        self.indexer_motor_velocity_pub = self.table.get_float_topic("indexer motor velocity").publish()
        self.tower_motor_velocity_pub = self.table.get_float_topic("tower motor velocity").publish()

        self.indexer_motor_rotor_velocity_pub = self.table.get_float_topic("indexer motor rotor velocity").publish()
        self.tower_motor_rotor_velocity_pub = self.table.get_float_topic("tower motor rotor velocity").publish()

    # Method for updating network table 
    def update_table(self):
        # Update boolean variables ---------------------
        self.indexer_running_pub.set(self.indexer_running)
        self.indexer_reversed_pub.set(self.indexer_reversed)

        # Update float variables ---------------------
        self.tower_motor_current_pub.set(self.get_motor_current(self.tower_motor))
        self.indexer_motor_current_pub.set(self.get_motor_current(self.indexer_motor))

        self.tower_motor_velocity_pub.set(self.get_motor_velocity(self.tower_motor))
        self.indexer_motor_velocity_pub.set(self.get_motor_velocity(self.indexer_motor))

        self.tower_motor_rotor_velocity_pub.set(self.get_motor_rotor_velocity(self.tower_motor))
        self.indexer_motor_rotor_velocity_pub.set(self.get_motor_rotor_velocity(self.indexer_motor))

    # Runs every 20ms
    def periodic(self):
        self.update_table()
# ---------------------------- ----------------------------
'''if __name__ == "__main__":
    indexer = Indexer()'''