from generated.tuner_constants import TunerConstants
from wpimath.units import rotations_to_radians

deadband = 0.05  # deadband for controller inputs
curve = 2  # curve exponent for controller inputs

max_speed = (
    1.0 * TunerConstants.speed_at_12_volts
)  # speed_at_12_volts desired top speed
max_angular_rate = rotations_to_radians(
    0.75
)  # 3/4 of a rotation per second max angular velocity

translation_deadband_min = 0.125
translation_deadband_max = 0.925