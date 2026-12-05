from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")

response = model.invoke("What is the capital of India?")
print(response)

"""
content='The capital of India is **New Delhi**.'
additional_kwargs={'refusal': None} 
response_metadata={
  'token_usage': {
    'completion_tokens': 13, 
    'prompt_tokens': 13, 
    'total_tokens': 26, 
    'completion_tokens_details': {
      'accepted_prediction_tokens': 0, 
      'audio_tokens': 0, 
      'reasoning_tokens': 0, 
      'rejected_prediction_tokens': 0, 
      'text_tokens': None
    }, 
    'prompt_tokens_details': {
      'audio_tokens': 0, 
      'cache_write_tokens': 0, 
      'cached_tokens': 0, 
      'image_tokens': None, 
      'text_tokens': None
    }
  }, 
  'model_provider': 'openai', 
  'model_name': 'gpt-5.6-luna', 
  'system_fingerprint': None, 
  'id': 'chatcmpl-XXXXXXXXXXXXXXXXXXXXXXXXXXXXX', 
  'service_tier': 'default', 
  'finish_reason': 'stop', 
  'logprobs': None, 
  'normalized_finish_reason': 'stop'
} 
id='lc_run--XXXXXXXX-9999-99XX-X999-XXXXXXXXXXXX-9' 
tool_calls=[] 
invalid_tool_calls=[] 
usage_metadata={
  'input_tokens': 13, 
  'output_tokens': 13, 
  'total_tokens': 26, 
  'input_token_details': {
    'audio': 0, 
    'cache_read': 0, 
    'cache_creation': 0
  }, 
  'output_token_details': {
    'audio': 0, 
    'reasoning': 0
  }
}
"""

print(response.content)  # The capital of India is **New Delhi**.
