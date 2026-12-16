from wpilib import DataLogManager, DriverStation


def start_logging():
    # Start WPILib data logging.
    DataLogManager.start()

    # Record Driver Station data, including joystick inputs.
    DriverStation.start_data_log(DataLogManager.get_log(), True)