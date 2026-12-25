"""
                                            ┌─────────────────────────────────────┐
                               ┌─> (> 500) ─┤ Prompt (summarize) -> LLM -> Parser |
                               │    words   └─────────────────────────────────────┘
Topic -> Prompt -> LLM -> Parser
                               │   (< 500)
                               └─>  words ──> print
"""

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableSequence,
    RunnablePassthrough,
    RunnableBranch,
)

load_dotenv()

model_openai = ChatOpenAI(model="gpt-5.6-luna")

parser = StrOutputParser()

detailed_report_prompt = PromptTemplate(
    template="Write a detailed report on {topic}", input_variables=["topic"]
)

summarize_report_prompt = PromptTemplate(
    template="Summarize the following text within 500 words without losing the key points:\n{report}",
    input_variables=["report"],
)

detailed_report_generator_chain = RunnableSequence(
    detailed_report_prompt, model_openai, parser
)

summarize_report_chain = RunnableSequence(summarize_report_prompt, model_openai, parser)

branch_chain = RunnableBranch(
    (lambda x: isinstance(x, str) and len(x.split()) > 500, summarize_report_chain),
    RunnablePassthrough(),
)

final_chain = RunnableSequence(detailed_report_generator_chain, branch_chain)

response = final_chain.invoke({"topic": "galaxies in the universe"})
print(response)
"""
Galaxies are enormous gravitationally bound systems made of stars, gas, dust, stellar remnants, dark matter, and often central supermassive black holes. They range from tiny dwarf galaxies to giant ellipticals and exist within the cosmic web of groups, clusters, filaments, sheets, and voids.

Their main components include stars, star-forming gas, dust, stellar remnants, dark-matter halos, and black holes. Galaxy color reflects stellar populations: blue galaxies are actively forming stars, while red galaxies are dominated by older stars. Galaxies are commonly classified as spiral, elliptical, lenticular, irregular, or dwarf.

Galaxies formed from small density variations in the early universe. Dark-matter halos gathered ordinary matter, which cooled to form stars and galaxies. Over time, galaxies grew through gas accretion, star formation, mergers, and interactions. Their evolution is shaped by feedback from supernovae and active black holes, as well as environmental effects such as tidal forces and ram-pressure stripping.

The Milky Way is a barred spiral galaxy in the Local Group, containing the Solar System, a central black hole called Sagittarius A*, a stellar disk, bulge, halo, and extensive dark-matter halo. It has grown by absorbing smaller galaxies and will eventually interact with Andromeda.

Astronomers study galaxies across the electromagnetic spectrum. Visible light reveals stars and structure; infrared detects dust and distant galaxies; radio traces gas and magnetic fields; and X-rays reveal hot gas and energetic black holes. Spectroscopy and redshift measurements provide information about composition, motion, distance, and cosmic history.

Dark matter is essential for explaining galaxy rotation, gravitational lensing, and structure formation, but its nature remains unknown. Other major unresolved questions concern the first galaxies, black-hole–galaxy co-evolution, star-formation quenching, dwarf-galaxy abundance, and the origins of galaxy shapes.

Overall, galaxies are dynamic laboratories that help scientists understand stars, planets, black holes, dark matter, cosmic evolution, and the fundamental structure of the universe.
"""
