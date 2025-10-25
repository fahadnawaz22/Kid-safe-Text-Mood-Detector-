from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Lesson Plan: Build a Mood2Emoji App', 0, 1, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(5)

    def chapter_body(self, body):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 10, body)
        self.ln()

pdf = PDF()
pdf.add_page()

pdf.chapter_title('Topic:')
pdf.chapter_body('Build a Mood2Emoji app (intro to text classification)')

pdf.chapter_title('Duration:')
pdf.chapter_body('60 minutes')

pdf.chapter_title('Age Group:')
pdf.chapter_body('12-16 years')

pdf.chapter_title('Goals:')
pdf.chapter_body('- Introduce students to text classification and sentiment analysis.\n- Teach basic concepts of programming and web app development.\n- Promote safe and appropriate online communication.')

pdf.chapter_title('Topics Introduced:')
pdf.chapter_body('- Emotions expressed in text (positive, negative, neutral).\n- Sentiment analysis using simple tools like TextBlob.\n- Basic Python programming and Streamlit for building web apps.\n- Importance of filtering inappropriate content for safety.')

pdf.chapter_title('Topics in Detail:')
pdf.chapter_body('- Emotions in Text: Discuss how words can convey feelings, e.g., "happy" is positive, "sad" is negative.\n- Sentiment Analysis: Explain how tools analyze text polarity to detect mood.\n- Programming Basics: Cover variables, functions, and simple logic in Python.\n- Web Apps with Streamlit: Show how to create interactive apps quickly.\n- Safety: Emphasize filtering bad words and keeping content kid-friendly.')

pdf.chapter_title('Activity Explanation:')
pdf.chapter_body('1. Introduction (10 min): Teacher explains emotions in text with examples.\n2. Demo (10 min): Run the app and input sample sentences to show outputs.\n3. Hands-on Activity (20 min): Students enter their own sentences and observe the emoji and explanation. Discuss why certain sentences get certain moods.\n4. Teacher Mode Exploration (10 min): Enable Teacher Mode to see the simple diagram and explain how the app works internally.\n5. Wrap-up (10 min): Group discussion on real-world uses and the importance of online safety.')

pdf.chapter_title('Learning Outcomes:')
pdf.chapter_body('- Students will understand how text classification works to detect emotions.\n- Gain basic skills in Python and web app development.\n- Recognize the need for safe, appropriate digital communication.\n- Be able to modify simple code to experiment with sentiment detection.')

pdf.output('lesson_plan.pdf')
