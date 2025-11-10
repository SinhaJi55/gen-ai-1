from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
import os
from dotenv import load_dotenv
load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-beta",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")
)
model=ChatHuggingFace(llm=llm)
result = model.invoke("ukrain vs russia war")
print(result.content)