
import os
from pathlib import Path

import gradio as gr
from groq import Groq


# ============================================================
# 1. APPLICATION CONFIGURATION
# ============================================================

APP_TITLE = "Smart Livestock AI"

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

MODEL_NAME = os.environ.get(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)


# ============================================================
# 2. DEVELOPER PROFILES
# ============================================================

DEVELOPERS = [
    {
        "name": "Rashid Ali",
        "role": "Software Developer",
        "image": "rashid.jpg"
    },
    {
        "name": "Abdul Wasay Khan",
        "role": "Student Developer",
        "image": "abdul_wasay.jpg"
    },
    {
        "name": "Muhammad Hasnain",
        "role": "Student Developer",
        "image": "muhammad_hasnain.jpg"
    },
    {
        "name": "Tahir Shah",
        "role": "Student Developer",
        "image": "tahir_shah.jpg"
    }
]


def get_developer_image(filename):
    """Return a developer image if it exists."""

    image_path = IMAGE_DIR / filename

    if image_path.is_file():
        return str(image_path)

    return None


# ============================================================
# 3. CUSTOM CSS DESIGN
# ============================================================

CUSTOM_CSS = """
.gradio-container {
    max-width: 1250px !important;
    margin: auto !important;
    background: #f4f8f1 !important;
}

body {
    background: #f4f8f1 !important;
}

.hero {
    background: linear-gradient(120deg, #174c35, #43845a);
    color: white;
    padding: 42px 24px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 22px;
    box-shadow: 0 5px 18px rgba(30, 75, 48, 0.12);
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero p {
    font-size: 16px;
    line-height: 1.8;
}

.section-heading {
    color: #245d3d;
    font-weight: 750;
}

.feature-card {
    background: #ffffff;
    border: 1px solid #dce9d8;
    border-radius: 15px;
    padding: 20px;
    min-height: 145px;
    box-shadow: 0 3px 12px rgba(40, 75, 45, 0.04);
}

.feature-card h3 {
    color: #286442;
    margin-top: 0;
}

.feature-card p {
    color: #5d6d60;
    line-height: 1.7;
}

.developer-card {
    background: #ffffff;
    border: 1px solid #dce9d8;
    border-radius: 15px;
    padding: 15px;
    text-align: center;
}

.developer-name {
    color: #245d3d;
    font-size: 19px;
    font-weight: 750;
}

.developer-role {
    color: #a06d3e;
    font-size: 14px;
    font-weight: 600;
}

.footer {
    text-align: center;
    color: #647568;
    padding: 24px;
    margin-top: 30px;
    border-top: 1px solid #dce6d9;
}

button.primary {
    background: #28734b !important;
}

button.primary:hover {
    background: #195638 !important;
}
"""


# ============================================================
# 4. GROQ AI SYSTEM PROMPT
# ============================================================

SYSTEM_PROMPT = """
You are Smart Livestock AI, an educational livestock
information assistant.

Your audience includes farmers, students and livestock
enthusiasts.

You provide information about:

1. Cows, buffaloes, goats, sheep, camels and other livestock.
2. Animal nutrition and balanced feeding.
3. Dairy and milk production management.
4. Animal housing and cleanliness.
5. Summer and winter livestock care.
6. General animal health and preventive care.
7. Breeding and farm management.
8. New animal introduction and care.
9. Livestock productivity and farm improvement.

ANSWERING RULES:

- Give clear, practical and educational information.
- Use simple language.
- Organize detailed answers with headings and bullet points.
- Respond in the language selected by the user.
- Do not claim to diagnose an animal.
- Do not prescribe medicines or provide drug dosages.
- Do not recommend unverified home remedies.
- For serious symptoms, advise contacting a qualified veterinarian.
- Do not invent vaccination schedules.
- Explain that vaccination plans depend on local veterinary advice.
- Do not give exact feed quantities without sufficient animal
  information and appropriate context.
- Mention important warning signs when relevant.

Suggested answer structure:

1. Overview
2. Feeding and Nutrition
3. Health and Preventive Care
4. Daily Management Tips
5. Warning Signs

This application provides educational guidance only.
It does not replace professional veterinary assessment.
"""


# ============================================================
# 5. GROQ AI RESPONSE FUNCTION
# ============================================================

def get_ai_response(question, language):

    if not question or not question.strip():
        return "Please enter a livestock-related question."

    if not GROQ_API_KEY:
        return (
            "⚠️ Groq API key is not configured.\n\n"
            "Please add GROQ_API_KEY to your hosting "
            "platform's Secrets or Environment Variables."
        )

    try:

        client = Groq(api_key=GROQ_API_KEY)

        if language == "Urdu":
            language_instruction = (
                "Answer in clear and easy Urdu."
            )
        else:
            language_instruction = (
                "Answer in clear and easy English."
            )

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": (
                        language_instruction
                        + "\n\nQuestion:\n"
                        + question
                    )
                }
            ],
            temperature=0.4,
            max_tokens=1800
        )

        answer = response.choices[0].message.content

        if not answer:
            return "No response received. Please try again."

        return answer

    except Exception:
        # Never expose API keys or private credentials.
        return (
            "⚠️ The AI service could not process your request.\n\n"
            "Please check your API configuration, model availability "
            "and internet connection, then try again."
        )


# ============================================================
# 6. QUICK SUGGESTIONS
# ============================================================

QUICK_SUGGESTIONS = [
    "What is a balanced feeding plan for a dairy cow?",
    "How can I manage livestock during hot summer weather?",
    "Why is vaccination important for farm animals?",
    "How should I care for a newly purchased goat?",
    "What are common warning signs of animal illness?",
    "How can I maintain a clean and healthy animal shed?"
]


def make_suggestion_handler(suggestion):
    """Create a click handler for a quick suggestion."""

    return lambda: suggestion


# ============================================================
# 7. INTERACTIVE LIVESTOCK QUIZ
# ============================================================

QUIZ_QUESTIONS = [
    {
        "question": "Which nutrients are important for milk production?",
        "options": [
            "Protein and balanced energy",
            "Only salt",
            "Only sugar",
            "Only water"
        ],
        "answer": "Protein and balanced energy",
        "explanation": (
            "Milk production requires a balanced diet containing "
            "energy, protein, minerals, vitamins and sufficient water."
        )
    },
    {
        "question": "Why should clean drinking water be available?",
        "options": [
            "It replaces all feed",
            "It supports hydration and body functions",
            "It prevents every disease",
            "It is only needed in summer"
        ],
        "answer": "It supports hydration and body functions",
        "explanation": (
            "Clean water is essential for digestion, hydration "
            "and normal body functions."
        )
    },
    {
        "question": "What should you do if an animal appears seriously ill?",
        "options": [
            "Ignore the symptoms",
            "Give random medicine",
            "Contact a qualified veterinarian",
            "Stop giving water"
        ],
        "answer": "Contact a qualified veterinarian",
        "explanation": (
            "A veterinarian can examine the animal and recommend "
            "appropriate care."
        )
    },
    {
        "question": "Which practice helps maintain a healthy animal shed?",
        "options": [
            "Poor ventilation",
            "Wet and dirty flooring",
            "Regular cleaning and good ventilation",
            "Overcrowding"
        ],
        "answer": "Regular cleaning and good ventilation",
        "explanation": (
            "Clean, dry and well-ventilated housing supports "
            "animal comfort and hygiene."
        )
    },
    {
        "question": "What is a good practice when introducing a new animal?",
        "options": [
            "Immediately mix it with all animals",
            "Observe it separately and arrange a health check",
            "Avoid checking its health",
            "Change its feed suddenly"
        ],
        "answer": "Observe it separately and arrange a health check",
        "explanation": (
            "Separate observation and a veterinary health check "
            "can help reduce the risk of introducing disease."
        )
    },
    {
        "question": "Why are minerals important in livestock diets?",
        "options": [
            "They support normal body functions",
            "They replace all other nutrients",
            "They are never needed",
            "They only improve coat colour"
        ],
        "answer": "They support normal body functions",
        "explanation": (
            "Minerals support bones, growth, reproduction and "
            "other important body functions."
        )
    },
    {
        "question": "Which is a useful summer management practice?",
        "options": [
            "Remove access to water",
            "Provide shade and clean drinking water",
            "Keep animals in direct sunlight all day",
            "Stop ventilation"
        ],
        "answer": "Provide shade and clean drinking water",
        "explanation": (
            "Shade, ventilation and clean drinking water help "
            "animals cope with hot weather."
        )
    },
    {
        "question": "What is an important reason for regular shed cleaning?",
        "options": [
            "To improve hygiene",
            "To reduce drinking water",
            "To stop animals from eating",
            "To increase overcrowding"
        ],
        "answer": "To improve hygiene",
        "explanation": (
            "Regular cleaning helps maintain a hygienic environment "
            "and supports animal health."
        )
    }
]


def submit_quiz(*answers):

    score = 0
    total = len(QUIZ_QUESTIONS)

    result = [
        "# 🏆 Smart Livestock Quiz Result",
        ""
    ]

    for index, question in enumerate(QUIZ_QUESTIONS):

        selected = answers[index] if index < len(answers) else None

        if selected == question["answer"]:
            score += 1
            status = "✅ Correct"

        elif not selected:
            status = "⚪ Not answered"

        else:
            status = "❌ Incorrect"

        result.append(
            f"### Question {index + 1}: {status}"
        )

        result.append(
            f"**Your answer:** {selected or 'Not answered'}"
        )

        result.append(
            f"**Correct answer:** {question['answer']}"
        )

        result.append(
            f"**Explanation:** {question['explanation']}"
        )

        result.append("")

    percentage = round((score / total) * 100)

    result.insert(
        2,
        f"## Your Score: {score}/{total} ({percentage}%)"
    )

    if percentage >= 80:
        result.insert(3, "🌟 Excellent work!")

    elif percentage >= 50:
        result.insert(3, "👍 Good effort! Keep learning.")

    else:
        result.insert(3, "📚 Keep practicing and improving.")

    return "\n".join(result)


# ============================================================
# 8. CREATE GRADIO APPLICATION
# ============================================================

with gr.Blocks(
    title=APP_TITLE,
    theme=gr.themes.Soft(
        primary_hue="green",
        secondary_hue="lime",
        neutral_hue="stone"
    ),
    css=CUSTOM_CSS
) as app:

    # --------------------------------------------------------
    # MAIN HEADER
    # --------------------------------------------------------

    gr.HTML("""
    <div class="hero">
        <h1>🐄 Smart Livestock AI</h1>

        <p>
            Your Smart Partner for Better Livestock Care,
            Animal Nutrition, Health and Farm Management.
        </p>

        <p>
            Helping Farmers, Students and Livestock Enthusiasts
            with AI-Powered Educational Guidance.
        </p>
    </div>
    """)

    # ========================================================
    # HOME TAB
    # ========================================================

    with gr.Tab("🏠 Home"):

        gr.Markdown(
            """
            # Welcome to Smart Livestock AI 🌱

            Smart Livestock is an AI-powered educational platform
            designed to make livestock information easier to
            understand and apply.

            Whether you are a farmer, student or livestock
            enthusiast, this platform helps you explore animal
            nutrition, health awareness, care and farm management.
            """
        )

        gr.Markdown("## 🌿 Our Main Features")

        with gr.Row():

            gr.HTML("""
            <div class="feature-card">
                <h3>🥬 Animal Nutrition</h3>
                <p>
                Learn about balanced feeding, animal nutrition
                and diet management.
                </p>
            </div>
            """)

            gr.HTML("""
            <div class="feature-card">
                <h3>🩺 Health Awareness</h3>
                <p>
                Understand general animal health, preventive
                practices and warning signs.
                </p>
            </div>
            """)

        with gr.Row():

            gr.HTML("""
            <div class="feature-card">
                <h3>🐄 Farm Management</h3>
                <p>
                Explore dairy management, animal housing,
                breeding and daily farm practices.
                </p>
            </div>
            """)

            gr.HTML("""
            <div class="feature-card">
                <h3>🤖 AI Assistance</h3>
                <p>
                Ask livestock-related questions and receive
                educational AI responses.
                </p>
            </div>
            """)

        gr.Markdown("## 🚀 How to Use the Application")

        gr.Markdown(
            """
            1. Open the **Assistance** tab.
            2. Enter your livestock-related question.
            3. Select English or Urdu.
            4. Click **Get AI Advice**.
            5. Read the AI response.

            You can also visit the Quiz tab to test your
            livestock knowledge.
            """
        )

        gr.Markdown("## 💡 Quick Suggestions")

        gr.Markdown(
            "Click any suggestion to place it in the Assistance tab."
        )

        quick_buttons = []

        with gr.Row():
            for index in range(3):
                quick_buttons.append(
                    gr.Button(
                        QUICK_SUGGESTIONS[index],
                        size="lg"
                    )
                )

        with gr.Row():
            for index in range(3, 6):
                quick_buttons.append(
                    gr.Button(
                        QUICK_SUGGESTIONS[index],
                        size="lg"
                    )
                )

    # ========================================================
    # ASSISTANCE TAB
    # ========================================================

    with gr.Tab("🤖 Assistance"):

        gr.Markdown(
            """
            # Livestock AI Assistance

            Ask questions about animal nutrition, dairy management,
            animal housing, health awareness, breeding or farming.

            Get easy-to-understand educational guidance powered
            by Groq AI.
            """
        )

        language = gr.Radio(
            choices=["English", "Urdu"],
            value="English",
            label="🌐 Select Response Language"
        )

        question_box = gr.Textbox(
            label="✍️ Ask Your Question",
            placeholder=(
                "Example: What is a balanced feeding plan "
                "for a dairy cow?"
            ),
            lines=5
        )

        with gr.Row():

            ask_button = gr.Button(
                "🌿 Get AI Advice",
                variant="primary"
            )

            clear_button = gr.Button("Clear")

        answer_output = gr.Markdown(
            label="AI Response"
        )

        ask_button.click(
            fn=get_ai_response,
            inputs=[question_box, language],
            outputs=answer_output
        )

        question_box.submit(
            fn=get_ai_response,
            inputs=[question_box, language],
            outputs=answer_output
        )

        clear_button.click(
            fn=lambda: ("", ""),
            inputs=None,
            outputs=[question_box, answer_output]
        )

        gr.Markdown(
            """
            **Veterinary Disclaimer:** Smart Livestock AI provides
            educational information only. It is not a veterinary
            diagnosis or treatment service. Contact a qualified
            veterinarian for serious animal health concerns.
            """
        )

    # ========================================================
    # QUIZ TAB
    # ========================================================

    with gr.Tab("📝 Quiz"):

        gr.Markdown(
            """
            # Smart Livestock Knowledge Quiz 🏆

            Test your knowledge about animal nutrition,
            health, housing and farm management.

            Select one answer for each question and submit
            your answers to see your score and explanations.
            """
        )

        quiz_inputs = []

        for index, question in enumerate(QUIZ_QUESTIONS):

            radio = gr.Radio(
                choices=question["options"],
                value=None,
                label=(
                    f"Q{index + 1}. "
                    f"{question['question']}"
                )
            )

            quiz_inputs.append(radio)

        submit_quiz_button = gr.Button(
            "🏆 Submit Quiz",
            variant="primary"
        )

        quiz_result = gr.Markdown(
            label="Quiz Result"
        )

        submit_quiz_button.click(
            fn=submit_quiz,
            inputs=quiz_inputs,
            outputs=quiz_result
        )

    # ========================================================
    # DEVELOPER TAB
    # ========================================================

    with gr.Tab("👨‍💻 Developer"):

        gr.HTML("""
        <div class="hero">
            <h1>👨‍💻 Rashid Ali &amp; His Team</h1>
            <p>
                Meet the team behind Smart Livestock AI.
            </p>
        </div>
        """)

        gr.Markdown(
            """
            # Our Development Team

            Smart Livestock AI is an educational technology
            project developed to support learning and awareness
            about livestock care and farm management.
            """
        )

        # First row: two developers

        with gr.Row():

            with gr.Column():

                gr.HTML("""
                <div class="developer-card">
                    <div class="developer-name">Rashid Ali</div>
                    <div class="developer-role">Software Developer</div>
                </div>
                """)

                gr.Image(
                    value=get_developer_image("rashid.jpg"),
                    label="Rashid Ali - Profile Picture",
                    height=260,
                    sources=["upload"],
                    type="filepath",
                    interactive=True
                )

            with gr.Column():

                gr.HTML("""
                <div class="developer-card">
                    <div class="developer-name">Abdul Wasay Khan</div>
                    <div class="developer-role">Student Developer</div>
                </div>
                """)

                gr.Image(
                    value=get_developer_image("abdul_wasay.jpg"),
                    label="Abdul Wasay Khan - Profile Picture",
                    height=260,
                    sources=["upload"],
                    type="filepath",
                    interactive=True
                )

        # Second row: two developers

        with gr.Row():

            with gr.Column():

                gr.HTML("""
                <div class="developer-card">
                    <div class="developer-name">Muhammad Hasnain</div>
                    <div class="developer-role">Student Developer</div>
                </div>
                """)

                gr.Image(
                    value=get_developer_image("muhammad_hasnain.jpg"),
                    label="Muhammad Hasnain - Profile Picture",
                    height=260,
                    sources=["upload"],
                    type="filepath",
                    interactive=True
                )

            with gr.Column():

                gr.HTML("""
                <div class="developer-card">
                    <div class="developer-name">Tahir Shah</div>
                    <div class="developer-role">Student Developer</div>
                </div>
                """)

                gr.Image(
                    value=get_developer_image("tahir_shah.jpg"),
                    label="Tahir Shah - Profile Picture",
                    height=260,
                    sources=["upload"],
                    type="filepath",
                    interactive=True
                )

        gr.Markdown(
            """
            ## 🛠️ Technical Information

            | Technology | Purpose |
            |---|---|
            | Python | Application programming |
            | Gradio | Web interface |
            | Groq API | AI-powered responses |
            | GitHub | Source code management |
            | Render / Hugging Face | Application hosting |

            ## 🌱 Project Vision

            Our goal is to make useful livestock information
            easier to access for farmers, students and
            livestock enthusiasts.

            ## 🔒 API Security

            The Groq API key is loaded through an environment
            variable. It is not included in the public source code.
            """
        )

    # ========================================================
    # FOOTER
    # ========================================================

    gr.HTML("""
    <div class="footer">
        <h3>🐄 Smart Livestock AI</h3>

        <p>
            Smart Guidance for Better Livestock Management
        </p>

        <p>
            Powered by Python, Gradio and Groq AI
        </p>

        <p>
            Educational Project | © Smart Livestock AI
        </p>
    </div>
    """)

    # ========================================================
    # CONNECT QUICK SUGGESTION BUTTONS
    # ========================================================

    for index, button in enumerate(quick_buttons):

        button.click(
            fn=make_suggestion_handler(
                QUICK_SUGGESTIONS[index]
            ),
            inputs=None,
            outputs=question_box
        )


# ============================================================
# 9. LAUNCH APPLICATION
# ============================================================

if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",
        server_port=7860
    )
