
recommendations = {
    "Possible Fan Malfunction":
        "Check the fan power supply, wiring and motor condition. "
        "If the fan still does not work, contact a qualified electrician.",

    "Possible Electrical Overload":
        "Switch off unnecessary electrical appliances. "
        "Check for overloaded circuits and contact a qualified electrician.",

    "Smoke/Fire Warning":
        "Treat this as a potential emergency. Move away from the affected area, "
        "follow fire safety procedures and contact emergency services if needed.",

    "Possible Cooling Problem":
        "Check whether the fan is rotating properly and whether air vents are blocked.",

    "No Fault Indicated":
        "No fault is indicated by the current inputs. Continue monitoring the system.",

    "Possible Fan or Electrical Fault":
        "Check the fan and electrical connections. "
        "Avoid operating damaged equipment until it has been inspected.",

    "Fan Operation Problem":
        "Check the fan switch, power supply and wiring. "
        "Get the motor inspected if the problem continues.",

    "Fan Sound Detected":
        "Sound has been detected. Compare it with the normal operating sound "
        "and investigate unusual noise if present.",

    "Possible Fan Bearing or Mechanical Problem":
        "Switch off the fan if unusual noise persists. "
        "Have the bearings, blades and motor inspected by a technician.",

    "Possible Abnormal Fan Vibration or Mechanical Fault":
        "Switch off the fan if it vibrates excessively. "
        "Check blade balance, mounting and motor condition with a qualified technician."
}


def get_recommendations(conclusions):
    result = []

    for conclusion in conclusions:
        recommendation = recommendations.get(
            conclusion,
            "No specific recommendation available. Consult a qualified technician."
        )

        result.append({
            "fault": conclusion,
            "recommendation": recommendation
        })

    return result
