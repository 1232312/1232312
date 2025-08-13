# AI Story Generator

This is a simple web application that uses an AI to generate stories based on a user's prompt. This is an MVP (Minimum Viable Product) for a larger social storytelling platform.

## Features

-   Enter a text prompt.
-   Generate a story including a plot, characters, and lore.
-   Simple, clean user interface.

## Setup and Installation

1.  **Clone the repository**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create a virtual environment**
    It's recommended to use a virtual environment to manage dependencies.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install dependencies**
    Install the required Python packages using pip.
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  **Start the Flask server**
    ```bash
    python app/main.py
    ```

2.  **Open the application in your browser**
    Navigate to `http://127.0.0.1:5000` in your web browser.

3.  **Generate a story**
    -   Type a prompt into the text area.
    -   Click the "Generate Story" button.
    -   The generated story will appear below the button.
