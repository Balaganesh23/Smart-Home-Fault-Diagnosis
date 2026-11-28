from visualization import draw_rule_graph        
import streamlit as st
from recommendations import get_recommendations
from forward_chaining import forward_chaining


# Page configuration
st.set_page_config(
    page_title="Smart Home Fault Diagnosis",
    page_icon="🏠",
    layout="wide"
)


# Project title
st.title("🏠 AI-Based Smart Home Fault Diagnosis System")

st.write(
    "An expert system that identifies possible smart-home "
    "faults using Forward Chaining."
)

st.divider()


# Sensor input section
st.header("Sensor Monitoring")

col1, col2 = st.columns(2)

with col1:

    temperature = st.selectbox(
        "Temperature",
        ["Normal", "High"]
    )

    fan = st.selectbox(
        "Fan Status",
        ["Working", "Not Working"]
    )

    power = st.selectbox(
        "Power Consumption",
        ["Normal", "High"]
    )


with col2:

    voltage = st.selectbox(
        "Voltage",
        ["Normal", "Abnormal"]
    )

    smoke = st.selectbox(
        "Smoke Detection",
        ["No", "Yes"]
    )

    fan_sound = st.selectbox(
        "Fan Sound Detection",
        ["Yes", "No"]
)


st.divider()


# Analyze button
if st.button("Analyze Smart Home", type="primary"):

    facts = []

    # Convert sensor readings into facts

    if temperature == "High":
        facts.append("temperature_high")

    if fan == "Working":
        facts.append("fan_working")
    else:
        facts.append("fan_not_working")

    if power == "High":
        facts.append("power_high")

    if voltage == "Abnormal":
        facts.append("voltage_abnormal")

    if smoke == "Yes":
        facts.append("smoke_detected")
        
    if fan_sound == "Yes":
        facts.append("fan_sound_detected")
    else:
        facts.append("fan_sound_not_detected")

    # Check whether all readings are normal

    if (
        temperature == "Normal"
        and fan == "Working"
        and power == "Normal"
        and voltage == "Normal"
        and smoke == "No"
    ):
        facts.append("all_sensors_normal")


    # Apply Forward Chaining

    # Apply Forward Chaining

    conclusions, fired_rules = forward_chaining(facts)
        # Display Rule Execution Visualization
    st.divider()
    st.header("Rule Execution Visualization")

    fig = draw_rule_graph(facts, fired_rules)

    if fig is not None:
        st.pyplot(fig)
    else:
        st.info("No rules were triggered.")
recommendation_results = get_recommendations(conclusions)

# Display results

    st.header("Diagnosis Results")

    if conclusions:
        for result in conclusions:

            if result == "No Fault Indicated":
                st.success(result)
            else:
                st.warning(result)

    else:
        st.info("No matching fault rule was triggered.")


# Display fired rules

    st.subheader("Rules Triggered")

    if fired_rules:
        for rule in fired_rules:
            st.write("✅", rule)
    else:
        st.write("No rules triggered.")


# Display visualization

        st.divider()

        st.header("Rule Execution Visualization")

        fig = draw_rule_graph(facts, fired_rules)

st.subheader("Fault Recommendations")

if recommendation_results:

    for item in recommendation_results:

        st.warning(f"Fault: {item['fault']}")

        st.info(
            f"Recommendation: {item['recommendation']}"
        )

else:
    st.success("No matching fault detected.")
    st.info("Continue monitoring the sensor readings.")

        if fig is not None:
            st.pyplot(fig)
        else:
            st.info("No rules were triggered.")
