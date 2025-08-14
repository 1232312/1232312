# AI Storyteller Mod for Minetest

This project is a proof-of-concept for an AI-powered social storytelling platform, implemented as a mod for the Minetest voxel game engine.

It consists of two main components:
1.  **A Minetest Mod (`ai_storyteller`):** A mod that adds an in-game chat command (`/ai`) to allow players to send prompts to an AI.
2.  **A Python Backend:** A simple Flask server that acts as a mock AI, receiving prompts from the Minetest mod and returning story snippets.

## Setup Instructions

You need to set up both the backend server and the Minetest mod for the system to work.

### 1. Backend Setup

The backend server is responsible for "generating" the AI responses.

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Install the required Python packages:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the server:**
    ```bash
    python main.py
    ```
    The server will start and listen on `http://127.0.0.1:5001`. You must keep this server running while you are playing the game.

### 2. Minetest Mod Setup

1.  **Copy the Mod:**
    Copy the `mods/ai_storyteller` directory into the `mods` folder of your personal Minetest installation.

2.  **Enable HTTP Access (CRITICAL STEP):**
    For the mod to be able to send requests to the backend, you **must** give it permission in your Minetest configuration file.
    *   Find your `minetest.conf` file (it's usually in the root of your Minetest folder or in `~/.minetest/`).
    *   Add the following line to the file. If `secure.http_mods` already exists, add `ai_storyteller` to the list.
    ```
    secure.http_mods = ai_storyteller
    ```

3.  **Enable the Mod in Your World:**
    *   Start Minetest.
    *   Select the world you want to play in and click "Configure".
    *   Find `ai_storyteller` in your mod list and enable it.

## How to Use

1.  Make sure the Python backend server is running.
2.  Launch Minetest and load into a world where the `ai_storyteller` mod is enabled.
3.  Open the chat window (usually by pressing 'T').
4.  Type a command with a prompt. For example:
    ```
    /ai a mysterious forest appears
    ```
    or
    ```
    /ai you find a dark cave
    ```
5.  Press Enter. The mod will send your prompt to the AI, and the response will appear in the chat.
