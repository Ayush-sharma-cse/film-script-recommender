
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class FilmForgeAI:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "Groq API key missing. Check your .env file."
            )

        self.client = Groq(api_key=api_key)

        self.model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        )

    def generate(self, prompt, language="English"):

        instructions = {
            "English": "Write in professional English.",
            "Hindi": "Write in natural Hindi using Devanagari.",
            "Odia": "Write in natural Odia using Odia script."
        }

        system_prompt = f"""
        You are FilmForge AI.

        You are an expert:
        - Film director
        - Screenwriter
        - Story developer
        - Dialogue writer
        - Creative producer

        {instructions.get(language, instructions["English"])}

        Generate original fictional content.
        Never copy existing movie scripts.
        Use professional screenplay formatting.
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.8,
            max_tokens=6000
        )

        return response.choices[0].message.content

    def generate_titles(self, idea, language):

        prompt = f"""
        Suggest 10 original movie titles.

        Movie idea: {idea}

        Language: {language}

        For each title provide:
        1. Movie name
        2. Meaning
        3. Why it suits the story

        Select the best title and explain why.
        """

        return self.generate(prompt, language)

    def generate_story(self, idea, genre, language):

        prompt = f"""
        Create an original movie story.

        Idea: {idea}
        Genre: {genre}

        Include:
        1. Introduction
        2. Main characters
        3. Beginning
        4. Rising action
        5. Interval twist
        6. Climax
        7. Ending
        8. Emotional impact
        """

        return self.generate(prompt, language)

    def generate_screenplay(self, story, language):

        prompt = f"""
        Convert this story into a professional screenplay.

        STORY:
        {story}

        Include:
        1. Scene number
        2. INT or EXT
        3. Location
        4. DAY or NIGHT
        5. Visual descriptions
        6. Character actions
        7. Dialogues
        8. Camera suggestions

        Create a detailed scene-by-scene first draft.
        """

        return self.generate(prompt, language)

    def generate_characters(self, story, language):

        prompt = f"""
        Create detailed characters for this movie.

        Story:
        {story}

        Include:
        - Hero
        - Heroine
        - Villain
        - Supporting characters

        Explain personality, motivation, background,
        relationships and character development.
        """

        return self.generate(prompt, language)
