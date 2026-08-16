import os
import requests
from dotenv import load_dotenv


load_dotenv()


FIREBASE_API_KEY = os.getenv("FIREBASE_API_KEY")


SIGNUP_URL = (
    "https://identitytoolkit.googleapis.com/v1/"
    "accounts:signUp"
)


LOGIN_URL = (
    "https://identitytoolkit.googleapis.com/v1/"
    "accounts:signInWithPassword"
)


def firebase_signup(email, password):

    if not FIREBASE_API_KEY:
        return {
            "success": False,
            "message": "Firebase API key is missing."
        }

    url = f"{SIGNUP_URL}?key={FIREBASE_API_KEY}"

    payload = {
        "email": email,
        "password": password,
        "returnSecureToken": True
    }

    try:

        response = requests.post(
            url,
            json=payload,
            timeout=15
        )

        data = response.json()

        if response.status_code == 200:

            return {
                "success": True,
                "id_token": data.get("idToken"),
                "refresh_token": data.get("refreshToken"),
                "uid": data.get("localId"),
                "email": data.get("email")
            }

        return {
            "success": False,
            "message": get_firebase_error(data)
        }

    except requests.RequestException as e:

        return {
            "success": False,
            "message": f"Network error: {str(e)}"
        }


def firebase_login(email, password):

    if not FIREBASE_API_KEY:
        return {
            "success": False,
            "message": "Firebase API key is missing."
        }

    url = f"{LOGIN_URL}?key={FIREBASE_API_KEY}"

    payload = {
        "email": email,
        "password": password,
        "returnSecureToken": True
    }

    try:

        response = requests.post(
            url,
            json=payload,
            timeout=15
        )

        data = response.json()

        if response.status_code == 200:

            return {
                "success": True,
                "id_token": data.get("idToken"),
                "refresh_token": data.get("refreshToken"),
                "uid": data.get("localId"),
                "email": data.get("email")
            }

        return {
            "success": False,
            "message": get_firebase_error(data)
        }

    except requests.RequestException as e:

        return {
            "success": False,
            "message": f"Network error: {str(e)}"
        }


def get_firebase_error(data):

    error = data.get("error", {})

    error_message = error.get(
        "message",
        "Authentication failed."
    )

    error_messages = {

        "EMAIL_EXISTS":
            "This email is already registered.",

        "EMAIL_NOT_FOUND":
            "No account found with this email.",

        "INVALID_PASSWORD":
            "Incorrect password.",

        "INVALID_LOGIN_CREDENTIALS":
            "Invalid email or password.",

        "WEAK_PASSWORD":
            "Password should be at least 6 characters.",

        "INVALID_EMAIL":
            "Please enter a valid email address.",

        "USER_DISABLED":
            "This account has been disabled.",

        "TOO_MANY_ATTEMPTS_TRY_LATER":
            "Too many attempts. Please try again later.",

        "OPERATION_NOT_ALLOWED":
            "Email/password authentication is not enabled."
    }

    return error_messages.get(
        error_message,
        error_message
    )