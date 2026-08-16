import streamlit as st
import requests
import plotly.graph_objects as go


# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="Student Performance AI",
    page_icon="🎓",
    layout="wide"
)


# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state.page = 1

# Initialize all student fields
defaults = {
    "school": "GP",
    "sex": "M",
    "age": 17,
    "address": "U",
    "famsize": "GT3",
    "Pstatus": "T",

    "Medu": 2,
    "Fedu": 2,
    "Mjob": "services",
    "Fjob": "services",
    "reason": "course",
    "guardian": "mother",
    "traveltime": 2,
    "studytime": 2,
    "failures": 0,

    "schoolsup": "no",
    "famsup": "yes",
    "paid": "no",
    "activities": "yes",
    "nursery": "yes",
    "higher": "yes",
    "internet": "yes",
    "romantic": "no",

    "famrel": 3,
    "freetime": 3,
    "goout": 3,
    "Dalc": 1,
    "Walc": 1,
    "health": 3,
    "absences": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# CUSTOM DESIGN
# =========================================================

st.markdown("""
<style>

    /* ==============================
       MAIN BACKGROUND
       ============================== */

    .stApp {
        background: linear-gradient(
            135deg,
            #0f172a,
            #172554,
            #312e81
        );
    }


    /* ==============================
       PAGE SPACING
       ============================== */

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }


    /* ==============================
       MAIN TITLE
       ============================== */

    .title {
        text-align: center;
        font-size: 48px;
        font-weight: 800;
        color: white;
        margin-bottom: 5px;
    }


    /* ==============================
       SUBTITLE
       ============================== */

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #cbd5e1;
        margin-bottom: 30px;
    }


    /* ==============================
       FLOATING ICON
       ============================== */

    .glow {
        text-align: center;
        font-size: 70px;
        animation: float 3s ease-in-out infinite;
    }


    /* ==============================
       FLOATING ANIMATION
       ============================== */

    @keyframes float {

        0% {
            transform: translateY(0px);
        }

        50% {
            transform: translateY(-10px);
        }

        100% {
            transform: translateY(0px);
        }

    }


    /* ==============================
       PROGRESS TEXT
       ============================== */

    .step-text {
        text-align: center;
        color: #cbd5e1;
        font-size: 14px;
        margin-top: 5px;
    }


    /* ==============================
       NAVIGATION BUTTONS
       ============================== */

    div.stButton > button {
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        transition: all 0.2s ease;
    }


    div.stButton > button:hover {
        transform: translateY(-2px);
        border-color: rgba(255, 255, 255, 0.5);
    }


    /* ==============================
       PROGRESS BAR
       ============================== */

    div[data-testid="stProgress"] {
        border-radius: 10px;
    }

</style>
""", unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="glow">🎓</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="title">Student Performance AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Predict academic performance using Machine Learning'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# PROGRESS
# =========================================================

st.progress(st.session_state.page / 4)

st.markdown(
    f'<div class="step-text">'
    f'Step {st.session_state.page} of 4'
    f'</div>',
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)


# =========================================================
# PAGE 1 - STUDENT DETAILS
# =========================================================

if st.session_state.page == 1:

    st.subheader("👤 Student Information")

    st.caption(
        "Personal and basic family information."
    )

    # ---------------- BASIC DETAILS ----------------

    col1, col2, col3 = st.columns(3)

    with col1:

        st.selectbox(
            "School",
            ["GP", "MS"],
            key="school"
        )

    with col2:

        st.selectbox(
            "Gender",
            ["F", "M"],
            key="sex"
        )

    with col3:

        st.number_input(
            "Age",
            min_value=15,
            max_value=25,
            
            key="age"
        )


    # ---------------- FAMILY DETAILS ----------------

    col1, col2, col3 = st.columns(3)

    with col1:

        st.selectbox(
            "Address",
            ["U", "R"],
            key="address"
        )

    with col2:

        st.selectbox(
            "Family Size",
            ["LE3", "GT3"],
            key="famsize"
        )

    with col3:

        st.selectbox(
            "Parent Status",
            ["T", "A"],
            key="Pstatus"
        )


# =========================================================
# PAGE 2 - ACADEMIC & FAMILY
# =========================================================

elif st.session_state.page == 2:

    st.subheader("📚 Academic & Family")

    st.caption(
        "Education, family and academic information."
    )


    # ---------------- EDUCATION ----------------

    st.write("### 🎓 Education")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.number_input(
            "Mother's Education",
            0,
            4,
            2,
            key="Medu"
        )

    with col2:

        st.number_input(
            "Father's Education",
            0,
            4,
            2,
            key="Fedu"
        )

    with col3:

        st.number_input(
            "Travel Time",
            1,
            4,
            2,
            key="traveltime"
        )


    st.divider()


    # ---------------- FAMILY INFORMATION ----------------

    st.write("### 👨‍👩‍👦 Family Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.selectbox(
            "Mother's Job",
            [
                "teacher",
                "health",
                "services",
                "at_home",
                "other"
            ],
            key="Mjob"
        )

    with col2:

        st.selectbox(
            "Father's Job",
            [
                "teacher",
                "health",
                "services",
                "at_home",
                "other"
            ],
            key="Fjob"
        )

    with col3:

        st.selectbox(
            "Guardian",
            [
                "mother",
                "father",
                "other"
            ],
            key="guardian"
        )


    col1, col2 = st.columns(2)

    with col1:

        st.selectbox(
            "Reason for Choosing School",
            [
                "home",
                "reputation",
                "course",
                "other"
            ],
            key="reason"
        )

    with col2:

        st.slider(
            "Family Relationship",
            1,
            5,
            3,
            key="famrel"
        )


    st.divider()


    # ---------------- ACADEMIC HABITS ----------------

    st.write("### 📖 Academic Habits")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.number_input(
            "Study Time",
            1,
            4,
            2,
            key="studytime"
        )

    with col2:

        st.number_input(
            "Past Failures",
            0,
            3,
            0,
            key="failures"
        )

    with col3:

        st.number_input(
            "Absences",
            0,
            100,
            0,
            key="absences"
        )


# =========================================================
# PAGE 3 - LIFESTYLE & HEALTH
# =========================================================

elif st.session_state.page == 3:

    st.subheader("❤️ Lifestyle & Health")

    st.caption(
        "Support, lifestyle and health information."
    )


    # ---------------- SUPPORT & ACTIVITIES ----------------

    st.write("### 🤝 Support & Activities")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.selectbox(
            "School Support",
            ["yes", "no"],
            key="schoolsup"
        )

    with col2:

        st.selectbox(
            "Family Support",
            ["yes", "no"],
            key="famsup"
        )

    with col3:

        st.selectbox(
            "Paid Classes",
            ["yes", "no"],
            key="paid"
        )


    col1, col2, col3 = st.columns(3)

    with col1:

        st.selectbox(
            "Extra Activities",
            ["yes", "no"],
            key="activities"
        )

    with col2:

        st.selectbox(
            "Attended Nursery",
            ["yes", "no"],
            key="nursery"
        )

    with col3:

        st.selectbox(
            "Higher Education",
            ["yes", "no"],
            key="higher"
        )


    st.divider()


    # ---------------- LIFESTYLE ----------------

    st.write("### 🌱 Lifestyle")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.slider(
            "Free Time",
            1,
            5,
            3,
            key="freetime"
        )

    with col2:

        st.slider(
            "Going Out",
            1,
            5,
            3,
            key="goout"
        )

    with col3:

        st.selectbox(
            "Romantic Relationship",
            ["yes", "no"],
            key="romantic"
        )


    st.selectbox(
        "Internet Access",
        ["yes", "no"],
        key="internet"
    )


    st.divider()


    # ---------------- HEALTH ----------------

    st.write("### ❤️ Health & Well-being")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.slider(
            "Workday Alcohol Consumption",
            1,
            5,
            1,
            key="Dalc"
        )

    with col2:

        st.slider(
            "Weekend Alcohol Consumption",
            1,
            5,
            1,
            key="Walc"
        )

    with col3:

        st.slider(
            "Current Health",
            1,
            5,
            3,
            key="health"
        )


# =========================================================
# PAGE 4 - PREDICTION DASHBOARD
# =========================================================

elif st.session_state.page == 4:

    st.subheader("🎯 AI Performance Analysis")

    st.caption(
        "Review the student's information and generate an AI prediction."
    )

    st.divider()


    # ---------------- SUMMARY ----------------

    st.write("### 📊 Analysis Summary")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Input Features",
            "30"
        )

    with col2:

        st.metric(
            "Model",
            "ML Pipeline"
        )

    with col3:

        st.metric(
            "Prediction Type",
            "Pass / Fail"
        )


    st.markdown("<br>", unsafe_allow_html=True)


    # ---------------- PREDICT BUTTON ----------------

    col1, col2, col3 = st.columns([2, 1, 2])

    with col2:

        predict = st.button(
            "🚀 Predict",
            width="stretch"

        )


    # =====================================================
    # SEND DATA TO FASTAPI
    # =====================================================

    if predict:

        data = {

            "school": st.session_state.school,
            "sex": st.session_state.sex,
            "age": st.session_state.age,
            "address": st.session_state.address,
            "famsize": st.session_state.famsize,
            "Pstatus": st.session_state.Pstatus,

            "Medu": st.session_state.Medu,
            "Fedu": st.session_state.Fedu,
            "Mjob": st.session_state.Mjob,
            "Fjob": st.session_state.Fjob,
            "reason": st.session_state.reason,
            "guardian": st.session_state.guardian,
            "traveltime": st.session_state.traveltime,
            "studytime": st.session_state.studytime,
            "failures": st.session_state.failures,

            "schoolsup": st.session_state.schoolsup,
            "famsup": st.session_state.famsup,
            "paid": st.session_state.paid,
            "activities": st.session_state.activities,
            "nursery": st.session_state.nursery,
            "higher": st.session_state.higher,
            "internet": st.session_state.internet,
            "romantic": st.session_state.romantic,

            "famrel": st.session_state.famrel,
            "freetime": st.session_state.freetime,
            "goout": st.session_state.goout,
            "Dalc": st.session_state.Dalc,
            "Walc": st.session_state.Walc,
            "health": st.session_state.health,
            "absences": st.session_state.absences
        }


        # ---------------- API REQUEST ----------------

        try:

            response = requests.post(
                "http://127.0.0.1:8000/predict",
                json=data
            )


            # ---------------- SUCCESS ----------------

            if response.status_code == 200:

                result = response.json()

                prediction = result["prediction"]


                # Save result
                st.session_state.prediction = prediction


                # Show result
                if prediction.lower() == "pass":

                    st.success(
                        f"🎉 Prediction: {prediction}"
                    )

                else:

                    st.warning(
                        f"⚠️ Prediction: {prediction}"
                    )


            # ---------------- API ERROR ----------------

            else:

                st.error(
                    f"API Error: {response.status_code}"
                )

                st.code(
                    response.text
                )


        # ---------------- CONNECTION ERROR ----------------

        except requests.exceptions.ConnectionError:

            st.error(
                "❌ Could not connect to FastAPI. "
                "Make sure the backend is running."
            )


        except requests.exceptions.RequestException as error:

            st.error(
                f"❌ Request error: {error}"
            )


    # =====================================================
    # SHOW PREVIOUS RESULT
    # =====================================================

    if "prediction" in st.session_state:

        st.markdown("<br>", unsafe_allow_html=True)

        st.write("### 📈 Prediction Result")

        result_col1, result_col2, result_col3 = st.columns(3)

        with result_col1:

            st.metric(
                "Prediction",
                st.session_state.prediction
            )

        with result_col2:

            st.metric(
                "Features Used",
                "30"
            )

        with result_col3:

            st.metric(
                "Model",
                "ML Pipeline"
            )


        # =====================================================
        # 3D VISUALIZATION
        # =====================================================

        st.markdown("<br>", unsafe_allow_html=True)

        st.write("### 🌐 Student Performance Visualization")

        st.caption(
            "Comparison of the student's study time, absences "
            "and previous failures with reference performance profiles."
        )

        # Current student values
        study_time = st.session_state.studytime
        absences = st.session_state.absences
        failures = st.session_state.failures

        prediction_label = st.session_state.get(
            "prediction",
            "Not Predicted"
        )

        fig = go.Figure()


        # =====================================================
        # CURRENT STUDENT
        # =====================================================

        fig.add_trace(
            go.Scatter3d(
                x=[study_time],
                y=[absences],
                z=[failures],
                mode="markers",
                name="Current Student",
                marker=dict(
                    size=12,
                    color="blue"
                ),
                text=[f"Prediction: {prediction_label}"],
                hovertemplate=
                    "Study Time: %{x}<br>"
                    "Absences: %{y}<br>"
                    "Previous Failures: %{z}<br>"
                    "Prediction: %{text}<extra></extra>"
            )
        )


        # =====================================================
        # POOR PROFILE
        # =====================================================

        fig.add_trace(
            go.Scatter3d(
                x=[1],
                y=[50],
                z=[3],
                mode="markers",
                name="Poor Profile",
                marker=dict(
                    size=8,
                    color="red"
                ),
                hovertemplate=
                    "Poor Profile<br>"
                    "Study Time: 1<br>"
                    "Absences: 50<br>"
                    "Previous Failures: 3<extra></extra>"
            )
        )


        # =====================================================
        # AVERAGE PROFILE
        # =====================================================

        fig.add_trace(
            go.Scatter3d(
                x=[2],
                y=[15],
                z=[1],
                mode="markers",
                name="Average Profile",
                marker=dict(
                    size=8,
                    color="orange"
                ),
                hovertemplate=
                    "Average Profile<br>"
                    "Study Time: 2<br>"
                    "Absences: 15<br>"
                    "Previous Failures: 1<extra></extra>"
            )
        )


        # =====================================================
        # STRONG PROFILE
        # =====================================================

        fig.add_trace(
            go.Scatter3d(
                x=[4],
                y=[5],
                z=[0],
                mode="markers",
                name="Strong Profile",
                marker=dict(
                    size=8,
                    color="green"
                ),
                hovertemplate=
                    "Strong Profile<br>"
                    "Study Time: 4<br>"
                    "Absences: 5<br>"
                    "Previous Failures: 0<extra></extra>"
            )
        )


        # =====================================================
        # CHART SETTINGS
        # =====================================================

        fig.update_layout(
            title="Student Performance Profile",

            scene=dict(

                xaxis=dict(
                    title="Study Time",
                    range=[1, 4]
                ),

                yaxis=dict(
                    title="Absences",
                    range=[0, 100]
                ),

                zaxis=dict(
                    title="Previous Failures",
                    range=[0, 3]
                )
            ),

            height=450,

            margin=dict(
                l=0,
                r=0,
                b=0,
                t=50
            )
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

# =========================================================
# NAVIGATION
# =========================================================

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([2, 1, 2])


with col1:

    if st.session_state.page > 1:

        if st.button("← Previous"):

            st.session_state.page -= 1

            st.rerun()


with col3:

    if st.session_state.page < 4:

        if st.button("Next →"):

            st.session_state.page += 1

            st.rerun()


# =========================================================
# FOOTER
# =========================================================

st.markdown("<br>", unsafe_allow_html=True)

st.caption(
    "Built with Python • Streamlit • FastAPI • Scikit-learn"
)