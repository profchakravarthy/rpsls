# Rock, Paper, Scissors, Lizard, Spock (AI Battle)

An interactive, AI-powered version of the extended Rock, Paper, Scissors game made famous by *The Big Theory*.

This application uses your webcam to capture your hand gesture and Google's Gemini AI to identify your move. It then plays against you, determining the winner based on the classic rules.

## Features

-   **AI Recognition**: Uses Google Gemini 2.0 Flash to identify hand gestures (Rock, Paper, Scissors, Lizard, Spock) from a webcam feed.
-   **Interactive UI**: A slick, neon-themed gaming interface with countdowns and visual feedback.
-   **Voice Commentary**: The game announces the winner and the reason (e.g., "Spock vaporizes Rock") using text-to-speech.
-   **Responsive Design**: optimized for both desktop and laptop screens.

## Game Rules

-   Scissors cuts Paper
-   Paper covers Rock
-   Rock crushes Lizard
-   Lizard poisons Spock
-   Spock smashes Scissors
-   Scissors decapitates Lizard
-   Lizard eats Paper
-   Paper disproves Spock
-   Spock vaporizes Rock
-   Rock crushes Scissors

## Tech Stack

-   **Backend**: Python, Flask
-   **AI Model**: Google Gemini 2.0 Flash (via `google-genai` SDK)
-   **Frontend**: HTML5, CSS3, JavaScript
-   **Tools**: `Pillow` for image processing

## Setup & Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/profchakravarthy/rpsls.git
    cd rpsls
    ```

2.  **Create a Virtual Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure API Key**:
    -   Create a `.env` file in the root directory.
    -   Add your Gemini API Key:
        ```
        GEMINI_API_KEY=your_api_key_here
        ```

## Running the App

1.  Start the Flask server:
    ```bash
    python app.py
    ```
2.  Open your browser and navigate to `http://127.0.0.1:5000`.
3.  Allow camera access and click "START BATTLE" to play!

## License

This project is open-source.
