knowledge_base = [

    {
        "rule": "R1",
        "conditions": ["fan_not_working", "temperature_high"],
        "conclusion": "Possible Fan Malfunction"
    },

    {
        "rule": "R2",
        "conditions": ["power_high", "voltage_abnormal"],
        "conclusion": "Possible Electrical Overload"
    },

    {
        "rule": "R3",
        "conditions": ["smoke_detected"],
        "conclusion": "Smoke/Fire Warning"
    },

    {
        "rule": "R4",
        "conditions": ["temperature_high", "fan_working"],
        "conclusion": "Possible Cooling Problem"
    },

    {
        "rule": "R5",
        "conditions": ["all_sensors_normal"],
        "conclusion": "No Fault Indicated"
    },
    {
        "rule": "R6",
        "conditions": ["fan_not_working", "power_high"],
        "conclusion": "Possible Fan or Electrical Fault"
    },
    {
        "rule": "R8",
        "conditions": ["fan_not_working", "fan_sound_not_detected"],
        "conclusion": "Fan Operation Problem"
    },
    {
        "rule": "R9",
        "conditions": ["fan_sound_detected"],
        "conclusion": "Fan Sound Detected"
}

]
