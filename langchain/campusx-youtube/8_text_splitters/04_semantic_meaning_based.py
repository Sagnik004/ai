from dotenv import load_dotenv
from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai.embeddings import OpenAIEmbeddings

load_dotenv()

embedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

sample = """
Farmers were working hard in the fields, preparing the soil and planting seeds for the next season. The sun was bright, and the air smelled of earth and fresh grass. The Indian Premier League (IPL) is the biggest cricket league in the world. People all over the world watch the matches and cheer for their favourite teams.

Artificial intelligence is transforming the way we live and work. It helps people automate routine tasks and solve complex problems faster across industries. When implemented thoughtfully, AI drives innovation and improves everyday efficiency. To use it responsibly, we need strong ethical guidelines, transparent systems, and collaboration from people who care about safety and fairness.
"""

text_splitter = SemanticChunker(
    embeddings=embedding_model,
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1,
)

docs = text_splitter.create_documents([sample])

print(len(docs))  # 3
print(docs)
"""
[
    Document(
        metadata={}, 
        page_content='\nFarmers were working hard in the fields, preparing the soil and planting seeds for the next season.'
    ),
    Document(
        metadata={}, 
        page_content='The sun was bright, and the air smelled of earth and fresh grass. The Indian Premier League (IPL) is the
        biggest cricket league in the world. People all over the world watch the matches and cheer for their favourite teams.'
    ),
    Document(
        metadata={}, 
        page_content='Artificial intelligence is transforming the way we live and work. It helps people automate routine tasks and
        solve complex problems faster across industries. When implemented thoughtfully, AI drives innovation and improves everyday
        efficiency. To use it responsibly, we need strong ethical guidelines, transparent systems, and collaboration from people who
        care about safety and fairness. '
    )
]
"""
