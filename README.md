# URL Shortener

A simple URL shortener application built with a React frontend and a FastAPI backend. This project allows you to take any long URL and generate a short, easy-to-share link that redirects to the original URL.

## Tech Stack

-   **Frontend:** React, Vite
-   **Backend:** FastAPI, Python

## Project Structure

-   `/frontend`: Contains the React application.
-   `/backend`: Contains the FastAPI server.

## Getting Started

### Prerequisites

-   Node.js (v20.19+ or v22.12+)
-   Python 3.x
-   `pip` and `venv`

### Backend Setup

1.  Navigate to the `backend` directory:
    ```sh
    cd backend
    ```
2.  Create and activate a virtual environment:
    ```sh
    # Create the environment
    python -m venv env

    # On Windows
    .\env\Scripts\Activate.ps1

    # On macOS/Linux
    source env/bin/activate
    ```
3.  Install the required Python packages:
    ```sh
    pip install fastapi uvicorn
    ```
4.  Run the backend server:
    ```sh
    uvicorn main:app --reload
    ```
    The server will be running at `http://localhost:8000`.

### Frontend Setup

1.  Navigate to the `frontend` directory:
    ```sh
    cd frontend
    ```
2.  Install the dependencies:
    ```sh
    npm install
    ```
3.  Run the development server:
    ```sh
    npm run dev
    ```
    The React app will be available at `http://localhost:5173` (or a similar port shown in the terminal).

## How to Use

1.  Ensure both the backend and frontend servers are running.
2.  Open the frontend application URL in your browser.
3.  Paste a long URL into the input field.
4.  Click the "Shorten" button.
5.  A new, shortened URL will be displayed. You can click this link to be redirected to the original URL.
