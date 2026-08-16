import os
import firebase_admin
from firebase_admin import credentials
from dotenv import load_dotenv


# Load .env
load_dotenv()


# Get service account path
SERVICE_ACCOUNT_FILE = os.getenv(
    "FIREBASE_SERVICE_ACCOUNT",
    "firebase-service-account.json"
)


# Build absolute path
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

SERVICE_ACCOUNT_PATH = os.path.join(
    BASE_DIR,
    SERVICE_ACCOUNT_FILE
)


# Initialize Firebase only once
if not firebase_admin._apps:

    if not os.path.exists(SERVICE_ACCOUNT_PATH):
        raise FileNotFoundError(
            f"Firebase service account not found: "
            f"{SERVICE_ACCOUNT_PATH}"
        )

    cred = credentials.Certificate(
        SERVICE_ACCOUNT_PATH
    )

    firebase_admin.initialize_app(cred)


print("✓ Firebase Admin SDK initialized successfully.")