from pydantic_ai import Agent 
from dotenv import load_dotenv
from prompts.bible_prompt import SYSTEM_PROMPT
from tools.bible_tools import getBibleChapterInBook, getBibles, getBibleVerseOfTheDay, getBooksInBible, getVersesInChapterBook
from tools.image_tools import createImage, writeHTML

load_dotenv()

agent = Agent(
    model = "openai:gpt-5.1",
    system_prompt = SYSTEM_PROMPT,
    tools = [getBibleChapterInBook, getBibles, getBibleVerseOfTheDay, getBooksInBible, getVersesInChapterBook, createImage, writeHTML]
)

async def runQuery(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = '')