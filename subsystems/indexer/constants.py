from phoenix6 import configs, signals, CANBus

indexer_motor_id = 22
tower_motor_id = 21

indexer_speed = 0.8
tower_speed = 30
tower_duty_cycle = 1

CANBus_port = CANBus("can_s0")

indexer_config = configs.TalonFXConfiguration().with_motor_output(
    configs.MotorOutputConfigs()
    .with_neutral_mode(signals.NeutralModeValue.COAST)
    .with_inverted(signals.InvertedValue.CLOCKWISE_POSITIVE)
).with_current_limits(
    configs.CurrentLimitsConfigs()
    .with_stator_current_limit(60)
)

tower_config = configs.TalonFXConfiguration().with_motor_output(
    configs.MotorOutputConfigs()
    .with_neutral_mode(signals.NeutralModeValue.COAST)
    .with_inverted(signals.InvertedValue.CLOCKWISE_POSITIVE)
).with_feedback(
     configs.FeedbackConfigs()
     .with_feedback_sensor_source(signals.FeedbackSensorSourceValue.ROTOR_SENSOR)
     .with_sensor_to_mechanism_ratio(3) 
).with_slot0(
    configs.Slot0Configs()
    .with_k_p(17)
    .with_k_i(0)
    .with_k_d(0)
    .with_k_s(10)
    .with_k_v(0.22)
    .with_k_a(0)
).with_current_limits(
    configs.CurrentLimitsConfigs()
    .with_stator_current_limit(60)
)