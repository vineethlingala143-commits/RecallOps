import streamlit as st

from agent import analyze_incident
from memory import save_incident, recall_incidents


st.set_page_config(
    page_title="RecallOps",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 RecallOps")
st.subheader("AI-Powered Incident Intelligence Agent")

st.write(
    "An AI incident assistant that learns from previous "
    "software failures, root causes and resolutions."
)

st.caption("Powered by Groq AI and SQLite Persistent Memory")

st.divider()

# 1. Report a new incident
st.header("1. Report a New Incident")

with st.form("incident_form"):

    service = st.text_input(
        "Service name",
        placeholder="Example: Payment Service"
    )

    description = st.text_area(
        "Describe the incident",
        placeholder="Example: Database connection timeouts occur during peak traffic.",
        height=130
    )

    severity = st.selectbox(
        "Severity",
        ["Low", "Medium", "High", "Critical"]
    )

    analyze_button = st.form_submit_button("Analyse Incident")

if analyze_button:

    if not service.strip() or not description.strip():
        st.warning("Please enter the service and incident details.")

    else:
        with st.spinner("Searching incident memory and analysing..."):
            try:
                result = analyze_incident(
                    service,
                    description,
                    severity
                )

                st.session_state["incident"] = {
                    "service": service,
                    "description": description,
                    "severity": severity
                }

                st.session_state["result"] = result
                st.session_state["saved"] = False

            except Exception as error:
                st.error(f"Analysis failed: {error}")


# 2. AI Analysis
if "result" in st.session_state:

    result = st.session_state["result"]
    incident = st.session_state["incident"]

    st.divider()
    st.header("2. AI Incident Analysis")

    st.markdown(result["analysis"])

    # 3. Persistent memory transparency
    st.divider()
    st.header("3. RecallOps Memory Transparency")

    memories = result["memories"]

    if memories:
        st.success(
            f"Retrieved {len(memories)} previous incident(s) from SQLite memory."
        )

        for number, memory in enumerate(memories, start=1):
            with st.expander(f"Previous Incident {number}"):
                st.write(memory)

        st.subheader("Incident Pattern Reflection")
        st.write(result["reflection"])

    else:
        st.info(
            "No similar incidents were found in RecallOps memory. "
            "Save this incident to build your incident history."
        )

    # 4. Record confirmed outcome
    st.divider()
    st.header("4. Record the Confirmed Outcome")

    st.write(
        "After investigating the incident, record the confirmed "
        "root cause and the result of the resolution."
    )

    if st.session_state.get("saved"):
        st.success("This incident has already been saved.")

    else:
        with st.form("save_incident_form"):

            root_cause = st.text_area("Confirmed root cause")

            resolution = st.text_area("Resolution applied")

            outcome = st.selectbox(
                "Did the resolution work?",
                [
                    "Successful",
                    "Partially successful",
                    "Unsuccessful",
                    "Still under investigation"
                ]
            )

            save_button = st.form_submit_button("Save Incident to RecallOps Memory")

        if save_button:

            if not root_cause.strip() or not resolution.strip():
                st.warning("Enter the confirmed root cause and resolution.")

            else:
                try:
                    save_incident(
                        service=incident["service"],
                        description=incident["description"],
                        root_cause=root_cause,
                        resolution=resolution,
                        outcome=outcome
                    )

                    st.session_state["saved"] = True
                    st.success("Incident saved successfully to SQLite memory!")
                    st.rerun()

                except Exception as error:
                    st.error(f"Could not save incident: {error}")


# 5. Saved incident history
st.divider()
st.header("5. Saved Incident History")

try:
    history = recall_incidents("")

    if history:
        st.success(f"{len(history)} saved incident(s) retrieved.")

        for number, item in enumerate(history, start=1):
            with st.expander(f"Saved Incident {number}"):
                st.write(item)

    else:
        st.info("No incidents saved yet. Record your first incident above.")

except Exception as error:
    st.error(f"Could not load incident history: {error}")


st.divider()

st.caption(
    "RecallOps | Groq AI + SQLite Persistent Incident Memory"
)
