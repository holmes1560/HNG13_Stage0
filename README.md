# Backend Wizards - Stage 0: Dynamic Profile Endpoint

This project is a simple RESTful API endpoint built for the Backend Wizards Stage 0 task. The API returns a static user profile along with two dynamic pieces of data: the current UTC time and a random cat fact fetched from an external API.

## API Endpoint

### `GET /me`

Returns the user's profile information.

-   **URL:** `/me`
-   **Method:** `GET`
-   **Success Response (200 OK):**
    ```json
    {
      "status": "success",
      "user": {
        "email": "aowusuansah156@gmail.com",
        "name": "Asenso Owusu Ansah",
        "stack": "Python/Flask"
      },
      "timestamp": "2025-10-18T12:00:00.000Z",
      "fact": "A random cat fact will appear here."
    }
    ```

## Technology Stack

-   **Language:** Python
-   **Framework:** Flask
-   **Libraries:**
    -   `requests` (for making HTTP requests to the Cat Facts API)
    -   `gunicorn` (for running the app in production)
-   **Hosting:** Railway

## Setup and Local Installation

To run this project locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/holmes1560/HNG13_Stage0.git
    cd HNG13_Stage0
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install the dependencies:**
    The project's dependencies are listed in the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

Once the dependencies are installed, you can start the Flask development server:

```bash
python app.py

