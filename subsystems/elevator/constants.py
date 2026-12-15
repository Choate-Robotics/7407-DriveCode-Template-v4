from phoenix6 import configs, signals, CANBus

NT_ELEVATOR = True

elevator_motor_id = 20
elevator_cancoder_id = 23
elevator_motor_right_id = 24
CANBus_port = CANBus("can_s0")

elevator_speed = 0.8
elevator_duty_cycle = 1

elevator_config = configs.TalonFXConfiguration().with_motor_output(
    configs.MotorOutputConfigs()
    .with_neutral_mode(signals.NeutralModeValue.COAST)
    .with_inverted(signals.InvertedValue.CLOCKWISE_POSITIVE)
).with_current_limits(
    configs.CurrentLimitsConfigs()
    .with_stator_current_limit(60)
).with_motion_magic(
    configs.MotionMagicConfigs()
    .with_motion_magic_cruise_velocity(100)
    .with_motion_magic_acceleration(50)
    .with_motion_magic_jerk(100)
).with_slot0(
    configs.Slot0Configs()
    .with_k_p(17)
    .with_k_i(0)
    .with_k_d(0)
    .with_k_s(10)
    .with_k_v(0.22)
    .with_k_a(0)
    .with_gravity_type(signals.GravityTypeValue.ELEVATOR_STATIC)
    .with_k_g(0)
).with_feedback(
    configs.FeedbackConfigs()
    .with_rotor_to_sensor_ratio(1)
    .with_sensor_to_mechanism_ratio(1)
    .with_feedback_sensor_source(signals.FeedbackSensorSourceValue.FUSED_CANCODER)
    .with_feedback_remote_sensor_id(elevator_cancoder_id)
)