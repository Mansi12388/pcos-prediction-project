import time
import requests
import streamlit as st

from firebase_auth import (
    firebase_login,
    firebase_signup
)


# ============================================================
# CONFIG
# ============================================================

API_URL = (
    "http://127.0.0.1:8000"
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="PCOS Risk Screening",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="expanded"
)


# ============================================================
# SESSION STATE
# ============================================================

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "id_token" not in st.session_state:
    st.session_state.id_token = None

if "uid" not in st.session_state:
    st.session_state.uid = None

if "email" not in st.session_state:
    st.session_state.email = None

if "splash_shown" not in st.session_state:
    st.session_state.splash_shown = False


# ============================================================
# SPLASH SCREEN
# ============================================================

def show_splash_screen():

    if st.session_state.splash_shown:
        return


    placeholder = st.empty()


    with placeholder.container():

        st.markdown(
            """
            <style>

            .splash-container {

                height: 80vh;

                display: flex;

                flex-direction: column;

                justify-content: center;

                align-items: center;

                text-align: center;

            }


            .splash-icon {

                font-size: 80px;

                margin-bottom: 20px;

            }


            .splash-title {

                font-size: 42px;

                font-weight: bold;

            }


            .splash-subtitle {

                font-size: 20px;

                margin-top: 10px;

            }

            </style>


            <div class="splash-container">

                <div class="splash-icon">
                    🩺
                </div>

                <div class="splash-title">
                    PCOS Risk Screening
                </div>

                <div class="splash-subtitle">
                    Machine Learning Based Risk Assessment
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


    time.sleep(2)


    placeholder.empty()

    st.session_state.splash_shown = True

    st.rerun()


# ============================================================
# AUTHENTICATION PAGE
# ============================================================

def authentication_page():

    st.markdown(
        """
        <h1 style="text-align:center;">
            🩺 PCOS Risk Screening
        </h1>

        <p style="text-align:center;">
            Securely login to access the prediction system
        </p>
        """,
        unsafe_allow_html=True
    )


    st.divider()


    login_tab, signup_tab = st.tabs(
        [
            "🔐 Login",
            "📝 Create Account"
        ]
    )


    # ========================================================
    # LOGIN
    # ========================================================

    with login_tab:

        st.subheader("Login")


        email = st.text_input(
            "Email",
            key="login_email"
        )


        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )


        if st.button(
            "Login",
            type="primary",
            use_container_width=True
        ):

            if not email or not password:

                st.warning(
                    "Please enter email and password."
                )

            else:

                with st.spinner(
                    "Signing in..."
                ):

                    result = firebase_login(
                        email,
                        password
                    )


                if result["success"]:

                    st.session_state.authenticated = True

                    st.session_state.id_token = (
                        result["id_token"]
                    )

                    st.session_state.uid = (
                        result["uid"]
                    )

                    st.session_state.email = (
                        result["email"]
                    )


                    st.success(
                        "Login successful!"
                    )


                    time.sleep(1)

                    st.rerun()


                else:

                    st.error(
                        result["message"]
                    )


    # ========================================================
    # SIGNUP
    # ========================================================

    with signup_tab:

        st.subheader("Create Account")


        signup_email = st.text_input(
            "Email",
            key="signup_email"
        )


        signup_password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )


        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )


        if st.button(
            "Create Account",
            type="primary",
            use_container_width=True
        ):

            if not signup_email:

                st.warning(
                    "Please enter your email."
                )


            elif not signup_password:

                st.warning(
                    "Please enter a password."
                )


            elif signup_password != confirm_password:

                st.error(
                    "Passwords do not match."
                )


            elif len(signup_password) < 6:

                st.error(
                    "Password must contain at least 6 characters."
                )


            else:

                with st.spinner(
                    "Creating your account..."
                ):

                    result = firebase_signup(
                        signup_email,
                        signup_password
                    )


                if result["success"]:

                    st.success(
                        "Account created successfully!"
                    )

                    st.info(
                        "You can now login using your email and password."
                    )


                else:

                    st.error(
                        result["message"]
                    )


# ============================================================
# LOGOUT
# ============================================================

def logout():

    st.session_state.authenticated = False

    st.session_state.id_token = None

    st.session_state.uid = None

    st.session_state.email = None

    st.rerun()


# ============================================================
# PCOS APPLICATION
# ============================================================

def pcos_application():

    # ========================================================
    # SIDEBAR
    # ========================================================

    with st.sidebar:

        st.title(
            "🩺 PCOS Prediction"
        )


        st.write(
            "Logged in as:"
        )


        st.caption(
            st.session_state.email
        )


        st.divider()


        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            logout()


    # ========================================================
    # TITLE
    # ========================================================

    st.title(
        "🩺 PCOS Risk Screening"
    )


    st.write(
        "Enter the required information "
        "to obtain an ML-based screening estimate."
    )


    st.warning(
        "This application is for educational "
        "and screening purposes only. "
        "It is not a medical diagnosis."
    )


    # ========================================================
    # INPUTS
    # ========================================================

    st.subheader(
        "Basic Information"
    )


    col1, col2 = st.columns(2)


    with col1:

        age = st.number_input(
            "Age (years)",
            min_value=10,
            max_value=70,
            value=22
        )


    with col2:

        weight = st.number_input(
            "Weight (kg)",
            min_value=25.0,
            max_value=250.0,
            value=60.0
        )


    height = st.number_input(
        "Height (cm)",
        min_value=100.0,
        max_value=220.0,
        value=160.0
    )


    # ========================================================
    # BMI
    # ========================================================

    calculated_bmi = (
        weight /
        ((height / 100) ** 2)
    )


    st.metric(
        "Calculated BMI",
        f"{calculated_bmi:.2f}"
    )


    bmi = st.number_input(
        "BMI used by model",
        min_value=10.0,
        max_value=80.0,
        value=float(
            round(calculated_bmi, 2)
        )
    )


    pulse_rate = st.number_input(
        "Pulse rate (bpm)",
        min_value=30,
        max_value=200,
        value=78
    )


    # ========================================================
    # MENSTRUAL INFORMATION
    # ========================================================

    st.subheader(
        "Menstrual Information"
    )


    cycle_options = {

        "Regular": 2,

        "Irregular": 4

    }


    cycle_label = st.selectbox(
        "Cycle",
        list(
            cycle_options.keys()
        )
    )


    cycle = cycle_options[
        cycle_label
    ]


    cycle_length = st.number_input(
        "Cycle length (days)",
        min_value=10,
        max_value=120,
        value=35
    )


    # ========================================================
    # OTHER INFORMATION
    # ========================================================

    marriage_status = st.number_input(
        "Marriage duration (years)",
        min_value=0.0,
        max_value=70.0,
        value=0.0
    )


    pregnant_label = st.selectbox(
        "Currently pregnant?",
        [
            "No",
            "Yes"
        ]
    )


    pregnant = (
        1
        if pregnant_label == "Yes"
        else 0
    )


    abortions = st.number_input(
        "Number of abortions",
        min_value=0,
        max_value=20,
        value=0
    )


    # ========================================================
    # SYMPTOMS
    # ========================================================

    st.subheader(
        "Symptoms and Lifestyle"
    )


    def yes_no_input(label):

        value = st.selectbox(
            label,
            [
                "No",
                "Yes"
            ]
        )


        return (
            1
            if value == "Yes"
            else 0
        )


    weight_gain = yes_no_input(
        "Weight gain?"
    )


    hair_growth = yes_no_input(
        "Excess hair growth?"
    )


    skin_darkening = yes_no_input(
        "Skin darkening?"
    )


    hair_loss = yes_no_input(
        "Hair loss?"
    )


    pimples = yes_no_input(
        "Pimples?"
    )


    fast_food = yes_no_input(
        "Fast food consumption?"
    )


    regular_exercise = yes_no_input(
        "Regular exercise?"
    )


    # ========================================================
    # PREDICT BUTTON
    # ========================================================

    st.divider()


    predict_button = st.button(
        "🔍 Predict PCOS Risk",
        use_container_width=True
    )


    # ========================================================
    # PREDICTION
    # ========================================================

    if predict_button:

        payload = {

            "age": age,

            "weight": weight,

            "height": height,

            "bmi": bmi,

            "pulse_rate": pulse_rate,

            "cycle": cycle,

            "cycle_length": cycle_length,

            "marriage_status": marriage_status,

            "pregnant": pregnant,

            "abortions": abortions,

            "weight_gain": weight_gain,

            "hair_growth": hair_growth,

            "skin_darkening": skin_darkening,

            "hair_loss": hair_loss,

            "pimples": pimples,

            "fast_food": fast_food,

            "regular_exercise": regular_exercise
        }


        try:

            with st.spinner(
                "Analyzing..."
            ):

                response = requests.post(

                    f"{API_URL}/prediction/predict",

                    json=payload,

                    timeout=30

                )


            # ------------------------------------------------
            # SUCCESSFUL RESPONSE
            # ------------------------------------------------

            if response.status_code == 200:

                result = response.json()


                prediction = result[
                    "prediction"
                ]


                probability = result[
                    "probability"
                ]


                result_text = result[
                    "result"
                ]


                st.success(
                    "Prediction completed successfully."
                )


                st.subheader(
                    "Screening Result"
                )


                if prediction == 1:

                    st.warning(
                        "⚠️ Higher predicted PCOS risk"
                    )

                else:

                    st.success(
                        "✅ Lower predicted PCOS risk"
                    )


                st.metric(
                    "Model Score",
                    f"{probability:.2%}"
                )


                st.info(
                    result[
                        "message"
                    ]
                )


            # ------------------------------------------------
            # VALIDATION ERROR
            # ------------------------------------------------

            elif response.status_code == 422:

                st.error(
                    "Invalid input data."
                )


                st.json(
                    response.json()
                )


            # ------------------------------------------------
            # OTHER API ERROR
            # ------------------------------------------------

            else:

                st.error(
                    f"API Error: "
                    f"{response.status_code}"
                )


                st.json(
                    response.json()
                )


        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to FastAPI. "
                "Make sure the backend is running."
            )


        except requests.exceptions.Timeout:

            st.error(
                "The API request timed out."
            )


        except Exception as e:

            st.error(
                f"Unexpected error: {str(e)}"
            )


    # ========================================================
    # DISCLAIMER
    # ========================================================

    st.divider()


    st.caption(
        "PCOS Risk Prediction System | "
        "Machine Learning Project"
    )


    st.caption(
        "This system provides an ML-based "
        "screening estimate and should not "
        "be used as a substitute for professional "
        "medical evaluation."
    )


    # ========================================================
    # PREDICTION HISTORY
    # ========================================================

    st.divider()


    st.subheader(
        "📋 Prediction History"
    )


    if st.button(
        "🔄 Load History",
        use_container_width=True
    ):

        try:

            history_response = requests.get(

                f"{API_URL}/history/",

                params={
                    "limit": 50
                },

                timeout=30

            )


            if history_response.status_code == 200:

                history_data = (
                    history_response.json()
                )


                if history_data:

                    history_rows = []


                    for item in history_data:

                        history_rows.append({

                            "ID":
                                item["id"],

                            "Age":
                                item["age"],

                            "Weight":
                                item["weight"],

                            "BMI":
                                item["bmi"],

                            "Prediction":
                                (
                                    "Higher Risk"
                                    if item["prediction"] == 1
                                    else "Lower Risk"
                                ),

                            "Score":
                                (
                                    f"{item['probability']:.2%}"
                                ),

                            "Date":
                                item["created_at"]

                        })


                    st.dataframe(

                        history_rows,

                        use_container_width=True,

                        hide_index=True

                    )


                else:

                    st.info(
                        "No prediction history found."
                    )


            else:

                st.error(
                    "Could not load prediction history."
                )


        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to FastAPI."
            )


        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )


# ============================================================
# APPLICATION FLOW
# ============================================================

show_splash_screen()


if not st.session_state.authenticated:

    authentication_page()

else:

    pcos_application()