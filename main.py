from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import base64
import os
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()



# 🔑 Βάλε το ΝΕΟ API key εδώ (το σωστό)
client = OpenAI(api_key=os.getenv("openai_api_key"))

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AdRequest(BaseModel):
    product: str
    audience: str

@app.get("/")
def home():
    return {"message": "API is running"}



@app.post("/generate-full-ad")
async def generate_full_ad(data: AdRequest):

    # TEXT
    text_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"Create ad copy for {data.product} for {data.audience}"}
        ]
    )

    # IMAGE
    image_response = client.images.generate(
        model="gpt-image-1",
        prompt=f"Ad image for {data.product} targeting {data.audience}",
        size="1024x1024"
    )

    image_base64 = image_response.data[0].b64_json

    # 🔽 Decode & save image
    image_bytes = base64.b64decode(image_base64)

    if not os.path.exists("images"):
        os.makedirs("images")

    file_path = f"images/{data.product.replace(' ', '_')}.png"

    with open(file_path, "wb") as f:
        f.write(image_bytes)

    return {
        "ad_text": text_response.choices[0].message.content,
        "image_path": file_path
    }

app.mount("/images", StaticFiles(directory="images"), name="images")