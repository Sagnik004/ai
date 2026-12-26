from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import TextLoader

load_dotenv()

# 1. Setup model, prompt, parser
model_openai = ChatOpenAI(model="gpt-5.6-luna")

prompt = PromptTemplate(
    template="Write a short summary on the following poem:\n{poem}",
    input_variables=["poem"],
)

parser = StrOutputParser()

# 2. Load the document
loader = TextLoader("cricket-poem.txt", encoding="utf-8")

docs = loader.load()

print(docs)  # <class 'list'>
"""
[
    Document(
        metadata={'source': 'cricket-poem.txt'}, 
        page_content="Beneath the sun, upon the ground,\nA game of passion gathers round.\nEleven players, dressed in white,\nPrepare to battle with all their might.\n\nThe bowler runs with fiery pace,\nDetermination written on his face.\nThe batsman stands, his eyes so bright,\nReady to strike with all his might.\n\nThe ball flies fast across the air,\nThe crowd holds its breath in silent prayer.\nA mighty swing, a perfect shot,\nThe ball sails high, the fielder's caught.\n\nFour runs race across the ground,\nSix more send cheers all around.\nThe stadium roars with endless pride,\nAs fans wave flags from side to side.\n\nA clever spin, a swinging ball,\nThe batsman struggles, nearly falls.\nThe stumps are struck, the bails take flight,\nThe bowler celebrates with pure delight.\n\nBut cricket teaches more than skill,\nIt tests your heart, your strength, your will.\nTo face defeat and rise once more,\nTo chase your dreams and strive for more.\n\nThe captain leads with wisdom and grace,\nEncouraging all in this thrilling race.\nA fielder dives, the catch is made,\nThe crowd applauds the effort displayed.\n\nFrom village fields to stadium lights,\nCricket brings together different sights.\nFrom young beginners to legends tall,\nThe love of cricket unites us all.\n\nThe final over, the tension grows,\nThe batsman's heart with courage glows.\nOne run needed, one ball to go,\nCan he deliver the winning blow?\n\nHe swings his bat, the ball takes flight,\nIt crosses the boundary, what a sight!\nThe players cheer, the fans all sing,\nA moment of joy, a glorious win.\n\nYet victory is not the only prize,\nTrue sportsmanship is what makes heroes rise.\nRespect your rivals, play with pride,\nKeep honesty and fairness by your side.\n\nThrough every wicket, every run,\nThrough every loss and victory won,\nCricket gives memories that never depart,\nA game that captures every heart.\n\nSo let the bat and ball unite,\nAnd keep the spirit of cricket shining bright! 🏏"
    )
]
"""

# 3. Form a chain and invoke it
chain = prompt | model_openai | parser

result = chain.invoke({"poem": docs[0].page_content})
print(f"Summary of the poem:\n{result}")
"""
Summary of the poem:
The poem celebrates cricket as an exciting and unifying sport. It describes the action of batting, bowling, fielding, scoring runs, and winning a close match while showing the excitement of players and fans. Beyond skill and victory, the poem highlights cricket’s lessons in courage, teamwork, perseverance, respect, honesty, and sportsmanship.
"""
