# Generative AI using LangChain

LangChain is an open-source framework for developing applications powered by Large Language Models (LLMs).

Benefits:

- Concept of Chains
- Model Agnostic Development
- Complete ecosystem
- Memory & State handling

## LangChain Components

The primary components of LangChain are:

1. **Models**: core interfaces through which we interact with AI models.
2. **Prompts**: create Dynamic & Reusable prompts, Role-Based prompts, Few Shot prompting.
3. **Chains**: use it to create pipelines (simple/sequential to complex ones like parallel chains/conditional chains), automatically make the output of a stage to an input of next stage.
4. **Memory**: LLM API calls are stateless, this component helps to retain the memory of the conversation. Frequently used memory types are:
   - **ConversationBufferMemory**: stores a transcript of recent messages, great for short chats but can grow large quickly.
   - **ConversationBufferWindowMemory**: only keeps last N interactions to avoid excessive token usage.
   - **Summarizer-Based Memory**: periodically summarizes older chat segments to keep a condensed memory footprint.
   - **Custom Memory**: for advanced use cases, can store specialized state like users preferences or key facts in a custom memory class.
5. **Indexes**: connect our application to external knowledge such as PDFs, websites, or databases. **Document Loader**, **Text Splitter**, **Vector Store**, **Retrievers** are the components of indexes.
6. **Agents**: easily create AI agents (reasoning capability + access to tools) using it.

## Alternatives of LangChain

Here are some alternatives of LangChain which helps in building applications with LLM's:

- LlamaIndex
- Haystack

## Resources

- [CampusX LangChain playlist](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)
- [LangChain Docs - Integrations](https://docs.langchain.com/oss/python/integrations/providers/overview)

## Hands-on Table of Contents

- [CampusX Youtube](campusx-youtube/README.md)



Video-4: https://www.youtube.com/watch?v=3TGqlQxpuU0&list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0&index=6

