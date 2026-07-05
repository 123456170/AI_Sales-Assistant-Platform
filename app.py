import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta
import random
import textwrap

st.set_page_config(
    page_title="AI Sales Assistant Platform",
    page_icon="📞",
    layout="wide"
)

# -----------------------------
# Sample Data Generation
# -----------------------------
REPS = ["Alam jan", "Gul Khan", "nawaz sharif", "imran khan", "zardari"]
CUSTOMERS = ["Acme Inc.", "Globex Corp", "Initech", "Umbrella Health", "Nova Retail", "BluePeak Logistics"]
INTEGRATIONS = ["Zoom", "Google Meet", "Microsoft Teams"]
CRM_SYSTEMS = ["HubSpot", "Salesforce"]

OBJECTION_LIBRARY = [
    "Price is too high compared to alternatives.",
    "Need to discuss internally before committing.",
    "Current contract with competitor still active.",
    "Integration concerns with existing tech stack.",
    "Unclear ROI and implementation timeline."
]

FOLLOW_UP_LIBRARY = [
    "Send pricing breakdown and discount options.",
    "Share case study from similar customer segment.",
    "Schedule technical deep-dive with solutions engineer.",
    "Provide ROI calculator tailored to customer metrics.",
    "Follow up with procurement requirements checklist."
]

KEY_POINT_LIBRARY = [
    "Customer is evaluating solutions for Q3 rollout.",
    "Primary decision-maker is VP of Sales Operations.",
    "Security and SOC2 compliance are mandatory.",
    "Interested in multi-team adoption across regions.",
    "Wants faster CRM updates and better forecasting."
]

def generate_call_data(n=60):
    rows = []
    now = datetime.now()
    for i in range(n):
        rep = random.choice(REPS)
        customer = random.choice(CUSTOMERS)
        call_time = now - timedelta(days=random.randint(0, 45), hours=random.randint(0, 23))
        duration_min = random.randint(10, 75)
        sentiment = round(random.uniform(-1, 1), 2)  # -1 negative, 1 positive
        risk = random.choice(["Low", "Medium", "High"])
        meeting_platform = random.choice(INTEGRATIONS)
        crm = random.choice(CRM_SYSTEMS)
        deal_stage = random.choice(["Discovery", "Qualification", "Proposal", "Negotiation", "Closed Won"])
        objections = random.sample(OBJECTION_LIBRARY, k=random.randint(1, 2))
        follow_ups = random.sample(FOLLOW_UP_LIBRARY, k=random.randint(1, 3))
        key_points = random.sample(KEY_POINT_LIBRARY, k=random.randint(2, 4))

        transcript = (
            f"Rep ({rep}): Thanks for joining, {customer}. Let's discuss your sales workflow.\n"
            f"Customer: We need better call insights, automated follow-ups, and cleaner CRM data.\n"
            f"Rep ({rep}): We can capture calls from {meeting_platform}, transcribe them, and auto-sync to {crm}.\n"
            f"Customer: Main concerns are budget and implementation speed.\n"
            f"Rep ({rep}): Understood. We'll provide ROI estimates and a rollout plan."
        )

        summary = (
            f"{customer} is exploring an AI sales assistant for workflow automation. "
            f"Discussion covered integration with {meeting_platform} and CRM sync to {crm}. "
            f"Customer raised concerns around budget and timeline."
        )

        rows.append({
            "Call ID": f"CALL-{1000+i}",
            "Date": call_time.strftime("%Y-%m-%d %H:%M"),
            "Rep": rep,
            "Customer": customer,
            "Platform": meeting_platform,
            "CRM": crm,
            "Duration (min)": duration_min,
            "Sentiment Score": sentiment,
            "Deal Risk": risk,
            "Deal Stage": deal_stage,
            "Transcript": transcript,
            "Summary": summary,
            "Key Points": key_points,
            "Objections": objections,
            "Follow-ups": follow_ups
        })
    return pd.DataFrame(rows)

df = generate_call_data()

# -----------------------------
# Mock AI Functions
# -----------------------------
def summarize_transcript(transcript):
    short = " ".join(transcript.split()[:45])
    return f"Summary: {short}..."

def identify_objections(transcript):
    found = []
    lower = transcript.lower()
    keywords = {
        "price": "Price is too high compared to alternatives.",
        "budget": "Price is too high compared to alternatives.",
        "contract": "Current contract with competitor still active.",
        "integration": "Integration concerns with existing tech stack.",
        "roi": "Unclear ROI and implementation timeline."
    }
    for k, v in keywords.items():
        if k in lower and v not in found:
            found.append(v)
    return found if found else ["No major objections detected."]

def extract_followups(transcript):
    tasks = []
    lower = transcript.lower()
    if "budget" in lower or "price" in lower:
        tasks.append("Send detailed pricing and ROI breakdown.")
    if "integration" in lower:
        tasks.append("Schedule integration architecture session.")
    tasks.append("Send recap email and confirm next meeting.")
    return tasks

def generate_email_summary(call_row):
    return textwrap.dedent(f"""
    Subject: Call Summary – {call_row['Customer']} ({call_row['Call ID']})

    Hi Team,

    Here is a quick summary of today's sales call:

    Customer: {call_row['Customer']}
    Rep: {call_row['Rep']}
    Date: {call_row['Date']}
    Meeting Platform: {call_row['Platform']}
    CRM Synced: {call_row['CRM']}

    Key Discussion Points:
    - {"; ".join(call_row['Key Points'])}

    Objections:
    - {"; ".join(call_row['Objections'])}

    Follow-Up Tasks:
    - {"; ".join(call_row['Follow-ups'])}

    Deal Stage: {call_row['Deal Stage']}
    Deal Risk: {call_row['Deal Risk']}
    Sentiment Score: {call_row['Sentiment Score']}

    Best,
    AI Sales Assistant
    """).strip()

def mock_crm_update(call_row):
    return {
        "record_id": f"CRM-{call_row['Call ID']}",
        "status": "Updated",
        "fields_updated": [
            "Last Call Summary",
            "Objections",
            "Follow-up Tasks",
            "Deal Risk",
            "Sentiment"
        ],
        "target_crm": call_row["CRM"]
    }

# -----------------------------
# UI
# -----------------------------
st.title("📞 AI Sales Assistant Platform")
st.caption(
    "Record calls, transcribe conversations, summarize insights, identify objections, extract follow-ups, and auto-update CRM."
)

with st.expander("✅ Integrations Included", expanded=True):
    st.markdown(
        """
        - **Meeting Platforms:** Zoom, Google Meet, Microsoft Teams  
        - **CRM Systems:** HubSpot, Salesforce  
        - **Features:** Call history search, manager dashboards, email summary generation, risk/sentiment tracking
        """
    )

tab1, tab2, tab3, tab4 = st.tabs([
    "Call Intelligence",
    "CRM Sync",
    "Manager Dashboard",
    "Searchable Call History"
])

# -----------------------------
# Tab 1: Call Intelligence
# -----------------------------
with tab1:
    st.subheader("🎙️ Call Recording, Transcription & AI Insights")

    call_ids = df["Call ID"].tolist()
    selected_call = st.selectbox("Select a Call", call_ids, index=0)
    row = df[df["Call ID"] == selected_call].iloc[0]

    c1, c2, c3 = st.columns(3)
    c1.metric("Rep", row["Rep"])
    c2.metric("Customer", row["Customer"])
    c3.metric("Duration (min)", row["Duration (min)"])

    st.markdown("**Transcript**")
    st.text_area("Conversation Transcript", value=row["Transcript"], height=180)

    if st.button("Run AI Analysis"):
        ai_summary = summarize_transcript(row["Transcript"])
        ai_objections = identify_objections(row["Transcript"])
        ai_followups = extract_followups(row["Transcript"])

        st.markdown("### 🧠 AI Summary")
        st.write(ai_summary)

        st.markdown("### ⚠️ Identified Objections")
        for item in ai_objections:
            st.write(f"- {item}")

        st.markdown("### ✅ Extracted Follow-Up Tasks")
        for task in ai_followups:
            st.write(f"- {task}")

    st.markdown("---")
    st.markdown("### ✉️ Email Summary Generator")
    email_text = generate_email_summary(row)
    st.text_area("Generated Email", value=email_text, height=260)

# -----------------------------
# Tab 2: CRM Sync
# -----------------------------
with tab2:
    st.subheader("🔁 Automatic CRM Record Updates")
    st.write("Simulate pushing AI insights to HubSpot or Salesforce.")

    call_to_sync = st.selectbox("Select Call to Sync", df["Call ID"].tolist(), key="sync_call")
    sync_row = df[df["Call ID"] == call_to_sync].iloc[0]

    st.write(f"**Target CRM:** {sync_row['CRM']}")
    st.write(f"**Customer:** {sync_row['Customer']}")
    st.write(f"**Deal Stage:** {sync_row['Deal Stage']}")

    if st.button("Update CRM Record"):
        result = mock_crm_update(sync_row)
        st.success(f"CRM Update Successful: {result['status']}")
        st.json(result)

# -----------------------------
# Tab 3: Manager Dashboard
# -----------------------------
with tab3:
    st.subheader("📊 Manager Performance Dashboard")

    dfa = df.copy()
    dfa["Date"] = pd.to_datetime(dfa["Date"])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Calls", len(dfa))
    col2.metric("Avg Sentiment", round(dfa["Sentiment Score"].mean(), 2))
    col3.metric("High Risk Deals", int((dfa["Deal Risk"] == "High").sum()))
    col4.metric("Avg Duration", f"{round(dfa['Duration (min)'].mean(), 1)} min")

    rep_perf = dfa.groupby("Rep", as_index=False).agg(
        Calls=("Call ID", "count"),
        Avg_Sentiment=("Sentiment Score", "mean"),
        Avg_Duration=("Duration (min)", "mean")
    )

    fig_calls = px.bar(rep_perf, x="Rep", y="Calls", title="Calls by Sales Rep")
    fig_sent = px.bar(rep_perf, x="Rep", y="Avg_Sentiment", title="Average Sentiment by Rep")
    fig_risk = px.histogram(dfa, x="Deal Risk", color="Deal Risk", title="Deal Risk Distribution")
    fig_stage = px.histogram(dfa, x="Deal Stage", title="Pipeline Stage Distribution")

    st.plotly_chart(fig_calls, use_container_width=True)
    st.plotly_chart(fig_sent, use_container_width=True)
    st.plotly_chart(fig_risk, use_container_width=True)
    st.plotly_chart(fig_stage, use_container_width=True)

    st.markdown("### Next Steps Overview")
    exploded_tasks = dfa[["Call ID", "Follow-ups"]].explode("Follow-ups")
    top_tasks = exploded_tasks["Follow-ups"].value_counts().reset_index()
    top_tasks.columns = ["Follow-up Task", "Count"]
    st.dataframe(top_tasks, use_container_width=True)

# -----------------------------
# Tab 4: Searchable Call History
# -----------------------------
with tab4:
    st.subheader("🔎 Searchable Call History")

    search_text = st.text_input("Search by customer, rep, transcript, or summary keyword")
    platform_filter = st.multiselect("Filter by Meeting Platform", options=INTEGRATIONS, default=INTEGRATIONS)
    crm_filter = st.multiselect("Filter by CRM", options=CRM_SYSTEMS, default=CRM_SYSTEMS)
    risk_filter = st.multiselect("Filter by Deal Risk", options=["Low", "Medium", "High"], default=["Low", "Medium", "High"])

    filtered = df[
        df["Platform"].isin(platform_filter) &
        df["CRM"].isin(crm_filter) &
        df["Deal Risk"].isin(risk_filter)
    ]

    if search_text.strip():
        q = search_text.lower().strip()
        filtered = filtered[
            filtered["Customer"].str.lower().str.contains(q) |
            filtered["Rep"].str.lower().str.contains(q) |
            filtered["Transcript"].str.lower().str.contains(q) |
            filtered["Summary"].str.lower().str.contains(q)
        ]

    st.write(f"Showing **{len(filtered)}** matching calls")
    st.dataframe(
        filtered[[
            "Call ID", "Date", "Rep", "Customer", "Platform", "CRM",
            "Duration (min)", "Sentiment Score", "Deal Risk", "Deal Stage", "Summary"
        ]].sort_values("Date", ascending=False),
        use_container_width=True
    )

st.markdown("---")
st.caption("Prototype built with Streamlit. Uses mock AI logic and simulated integrations for demonstration.")