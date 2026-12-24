import streamlit as st
import pandas as pd
import joblib

from pathlib import Path

from database import create_database, get_students, get_predictions


# =========================================================
# PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model.pkl"
DATASET_PATH = BASE_DIR / "placement_dataset.csv"

# Kept consistent with your existing app.py
DATABASE_PATH = BASE_DIR / "database" / "placement.db"


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Placement Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# DATABASE INITIALIZATION
# =========================================================

create_database()


# =========================================================
# HELPER FUNCTIONS
# =========================================================

@st.cache_data
def load_dataset():
    """Load the project dataset."""
    return pd.read_csv(DATASET_PATH)


@st.cache_resource
def load_model():
    """Load the trained model and verify that it is usable."""
    return joblib.load(MODEL_PATH)


# =========================================================
# DASHBOARD
# =========================================================

def dashboard():

    # -----------------------------------------------------
    # LOAD DATABASE INFORMATION
    # -----------------------------------------------------

    students = get_students()
    predictions = get_predictions()

    total_students = len(students)
    total_predictions = len(predictions)

    placed_predictions = sum(
        1 for prediction in predictions
        if prediction[2] == "Placed"
    )

    not_placed_predictions = sum(
        1 for prediction in predictions
        if prediction[2] == "Not Placed"
    )

    # -----------------------------------------------------
    # SIDEBAR BRANDING
    # -----------------------------------------------------

    with st.sidebar:

        st.title("🎓 Placement")

        st.subheader("Intelligence System")

        st.divider()

        st.write(
            "A Machine Learning based system for "
            "student placement prediction and analytics."
        )

        st.divider()

        st.caption("MCA Minor Project")
        st.caption("2026")

    # -----------------------------------------------------
    # HERO SECTION
    # -----------------------------------------------------

    st.title("🎓 Placement Intelligence")

    st.subheader(
        "Student Placement Prediction & Analytics System"
    )

    st.write(
        "A Machine Learning based decision-support system "
        "for analyzing student profiles and predicting "
        "placement outcomes."
    )

    st.info(
        "🤖 Machine Learning  •  📊 Analytics  •  "
        "🎯 Placement Prediction"
    )

    # -----------------------------------------------------
    # SYSTEM OVERVIEW
    # -----------------------------------------------------

    st.divider()

    st.header("📊 System Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "👨‍🎓 Registered Students",
            total_students
        )

    with col2:
        st.metric(
            "🎯 Predictions Generated",
            total_predictions
        )

    with col3:
        st.metric(
            "🟢 Placed Predictions",
            placed_predictions
        )

    with col4:
        st.metric(
            "🔴 Not Placed Predictions",
            not_placed_predictions
        )

    # -----------------------------------------------------
    # MACHINE LEARNING MODEL
    # -----------------------------------------------------

    st.divider()

    st.header("🤖 Machine Learning Model")

    model_col1, model_col2, model_col3, model_col4 = st.columns(
        [1.6, 1, 1, 1]
    )

    with model_col1:
        st.metric(
            "Selected Model",
            "Logistic Regression"
        )

    with model_col2:
        st.metric(
            "Accuracy",
            "90.00%"
        )

    with model_col3:
        st.metric(
            "Precision",
            "91.67%"
        )

    with model_col4:
        st.metric(
            "F1-Score",
            "88.00%"
        )

    st.caption(
        "These are the model evaluation results reported during "
        "development on the project's test dataset."
    )

    # -----------------------------------------------------
    # SYSTEM STATUS
    # -----------------------------------------------------

    st.divider()

    st.header("⚙️ System Status")

    status_col1, status_col2, status_col3 = st.columns(3)

    with status_col1:

        try:
            load_model()
            st.success("🟢 ML Model Loaded Successfully")

        except Exception as error:
            st.error("🔴 ML Model Could Not Be Loaded")
            st.caption(str(error))

    with status_col2:

        if DATABASE_PATH.exists():
            st.success("🟢 SQLite Database File Found")
        else:
            st.warning("🟠 Database File Not Found at Expected Path")
            st.caption(str(DATABASE_PATH))

    with status_col3:

        if DATASET_PATH.exists():
            st.success("🟢 Dataset Available")
        else:
            st.error("🔴 Dataset Not Found")

    # -----------------------------------------------------
    # DATASET OVERVIEW
    # -----------------------------------------------------

    st.divider()

    st.header("📚 Project Dataset")

    if DATASET_PATH.exists():

        try:
            df = load_dataset()

            dataset_total = len(df)

            if "placement_status" in df.columns:

                dataset_placed = (
                    df["placement_status"] == "Placed"
                ).sum()

                dataset_not_placed = (
                    df["placement_status"] == "Not Placed"
                ).sum()

                placement_rate = (
                    dataset_placed / dataset_total
                    if dataset_total > 0
                    else 0
                )

            else:
                dataset_placed = 0
                dataset_not_placed = 0
                placement_rate = 0

            dataset_col1, dataset_col2, dataset_col3 = st.columns(3)

            with dataset_col1:
                st.metric(
                    "Dataset Records",
                    dataset_total
                )

            with dataset_col2:
                st.metric(
                    "ML Features",
                    8
                )

            with dataset_col3:
                st.metric(
                    "Models Compared",
                    4
                )

            st.write(
                "The dataset contains academic and skill-related "
                "attributes including CGPA, aptitude score, "
                "technical score, communication score, projects, "
                "internship, certifications and backlogs."
            )

            # -------------------------------------------------
            # PLACEMENT OVERVIEW
            # -------------------------------------------------

            st.divider()

            st.header("📈 Placement Overview")

            overview_col1, overview_col2 = st.columns(2)

            with overview_col1:

                st.metric(
                    "Dataset Placement Rate",
                    f"{placement_rate:.2%}"
                )

                st.progress(
                    float(placement_rate),
                    text=(
                        f"Placed Students: {dataset_placed} / "
                        f"{dataset_total}"
                    )
                )

            with overview_col2:

                st.write("**Dataset Distribution**")

                st.write(
                    f"🟢 Placed: **{dataset_placed}** students"
                )

                st.write(
                    f"🔴 Not Placed: **{dataset_not_placed}** students"
                )

        except Exception as error:

            st.error(
                "Unable to read the project dataset."
            )

            st.caption(str(error))

    else:

        st.warning(
            "placement_dataset.csv was not found in the project folder."
        )

    # -----------------------------------------------------
    # QUICK ACTIONS
    # -----------------------------------------------------

    st.divider()

    st.header("⚡ Quick Actions")

    action1, action2, action3 = st.columns(3)

    with action1:

        st.subheader("👨‍🎓 Student Registration")

        st.write(
            "Register a new student and store their academic profile."
        )

        st.page_link(
            "pages/students.py",
            label="Register Student",
            icon="➕"
        )

    with action2:

        st.subheader("🎯 Placement Prediction")

        st.write(
            "Use the trained ML model to predict a student's "
            "placement outcome."
        )

        st.page_link(
            "pages/prediction.py",
            label="Make Prediction",
            icon="🔮"
        )

    with action3:

        st.subheader("📈 Analytics")

        st.write(
            "Explore placement patterns and student performance."
        )

        st.page_link(
            "pages/analytics.py",
            label="Open Analytics",
            icon="📊"
        )

    # -----------------------------------------------------
    # ABOUT THE SYSTEM
    # -----------------------------------------------------

    st.divider()

    st.header("💡 About the System")

    st.write(
        """
        The Student Placement Prediction and Analytics System
        combines Machine Learning, database management and
        interactive data analytics.

        The system stores student information in SQLite,
        processes student attributes through a trained
        classification model, generates placement predictions,
        stores prediction history and provides analytical insights.
        """
    )

    st.warning(
        "The dataset used in this project is synthetic and is "
        "intended for educational and demonstration purposes."
    )

    # -----------------------------------------------------
    # FOOTER
    # -----------------------------------------------------

    st.divider()

    st.caption(
        "🎓 Student Placement Prediction & Analytics System "
        "• MCA Minor Project • 2026"
    )


# =========================================================
# APPLICATION NAVIGATION
# =========================================================

pages = [

    st.Page(
        dashboard,
        title="Dashboard",
        icon="🏠",
        default=True
    ),

    st.Page(
        "pages/students.py",
        title="Student Registration",
        icon="👨‍🎓"
    ),

    st.Page(
        "pages/students_records.py",
        title="Student Records",
        icon="📋"
    ),

    st.Page(
        "pages/prediction.py",
        title="Placement Prediction",
        icon="🎯"
    ),

    st.Page(
        "pages/prediction_history.py",
        title="Prediction History",
        icon="📊"
    ),

    st.Page(
        "pages/analytics.py",
        title="Analytics",
        icon="📈"
    ),
]


# =========================================================
# RUN APPLICATION
# =========================================================

pg = st.navigation(pages)

pg.run()