"""
                [Topic = AI]
                 /      \
                /        \
               v          v
           [LLM 1]      [LLM 2]
              |            |
        Twitter / X     LinkedIn
              |            |
              v            v
        [Tweet text]  [Post text]
"""

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel

load_dotenv()

model_openai = ChatOpenAI(model="gpt-5.6-luna")
model_anthropic = ChatAnthropic(
    model_name="claude-haiku-4-5-20251001", timeout=None, stop=None
)

parser = StrOutputParser()

tweet_prompt = PromptTemplate(
    template="Generate a tweet about {topic}", input_variables=["topic"]
)

post_prompt = PromptTemplate(
    template="Generate a LinkedIn post about: {topic}", input_variables=["topic"]
)

parallel_chain = RunnableParallel(
    {
        "tweet": RunnableSequence(tweet_prompt, model_openai, parser),
        "linkedin": RunnableSequence(post_prompt, model_anthropic, parser),
    }
)

response = parallel_chain.invoke({"topic": "Christmas"})
print(response)
"""
{
    'tweet': 'Merry Christmas! 🎄✨ Wishing you a day filled with love, laughter, cozy moments, and a little extra magic. May your holiday season be bright and joyful! 🎁❤️ #MerryChristmas #HappyHolidays',
    'linkedin': "# 🎄 The Magic of Connection This Season 🎄\n\nAs we approach the holidays, I'm reflecting on what Christmas truly means—and it's so much more than the decorations and celebrations (though those are pretty magical! ✨).\n\nIt's about **pausing** in our busy professional lives to reconnect with what matters: the people around us, the relationships we've built, and the support systems that lift us up throughout the year.\n\nWhether you're celebrating with family, spending time with friends, volunteering in your community, or simply taking a moment for yourself—I hope this season brings you:\n\n✨ Rest when you need it\n✨ Joy in simple moments  \n✨ Gratitude for the people in your corner\n✨ Time to reflect and recharge for 2024\n\n**To my LinkedIn community:** Thank you for being part of my professional journey this year. Your insights, support, and collaboration have made all the difference.\n\nWishing you and your loved ones a wonderful holiday season filled with warmth, laughter, and meaningful connections. 🤗\n\nWhat are you most looking forward to this Christmas? Drop a comment below! 👇\n\n---\n\n*#Christmas #Holidays #Gratitude #Wellbeing #CommunityOverCompetition*",
}
"""
