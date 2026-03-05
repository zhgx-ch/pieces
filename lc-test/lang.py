import os
from langchain_openai import ChatOpenAI
import base64

vlm = ChatOpenAI(
    model = "qwen3-vl-235b-a22b-instruct",
    api_key = "sk-VTP5pY7Pa6PGyPXuzQuWItagGf3uDzsRokYnFpuPIAv4U1kE",
    base_url = "http://api.vectorengine.ai/v1",
    max_tokens = 4096,
)
img = "20251119-111852.png"
with open(img, "rb") as f:
    img_url="data:image/jpeg;base64,"+base64.b64encode(f.read()).decode("utf-8")
    import pdb
    pdb.set_trace()
def build_vlm_message(text,img):
    return [{"role": "user","content": [
                {"type": "text","text": text},
        {"type": "image_url","image_url": {"url": img}}
    ]}]
response = vlm.invoke(build_vlm_message("describe the image", img_url))
print(response.json())