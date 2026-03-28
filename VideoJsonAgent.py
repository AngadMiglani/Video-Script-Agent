import os
import json
from typing import List
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel
from researchAgent import researchAgent

load_dotenv()


VideoGenerationInstruction = "VideoGenerationPrompt.md"
with open(VideoGenerationInstruction, 'r', encoding='utf-8') as file:
    jsonInstructionString = file.read()


class Segment(BaseModel):
    imagePrompt: str
    textOverlay: str
    voiceover: str
    mediaType: str
    productShot: bool


class VideoScript(BaseModel):
    segments: List[Segment]


def generateVideoJson(input):
    client = genai.Client(
        api_key=os.getenv("Marketing_Agent_Key"),
    )

    model = "gemini-2.5-flash"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=input),
                types.Part.from_text(text="""Research from Research Agent:""" + researchAgent(input)),
            ],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_budget=-1,
        ),
        response_mime_type="application/json",
        response_schema=VideoScript,
        system_instruction=[
            types.Part.from_text(text=jsonInstructionString),
        ],
    )

    response = client.models.generate_content(
        model=model,
        contents=contents,
        config=generate_content_config,
    )

    video_script: VideoScript = response.parsed

    output_path = "output.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(video_script.model_dump(), f, indent=2)

    print(f"Video script saved to {output_path}")
    return video_script

if __name__ == "__main__":

    userPrompt = "User Prompt: " + input("Enter Prompt: ")

    generateVideoJson(userPrompt)