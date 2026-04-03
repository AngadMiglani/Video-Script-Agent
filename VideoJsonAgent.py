import os
import json
from typing import Any, List, Literal
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, field_validator
from researchAgent import researchAgent

load_dotenv()


VideoGenerationInstruction = "VideoAgentPrompt.md"
with open(VideoGenerationInstruction, 'r', encoding='utf-8') as file:
    jsonInstructionString = file.read()


class OverallNotesModel(BaseModel):
    Music: str
    VisualStyle: str
    VoiceoverStyle: str


class Shot(BaseModel):
    ShotNumber: int
    StartTime: float
    EndTime: float
    MediaType: Literal["Image", "Video"]
    StartingImage: str
    VideoAction: str
    TextOverlay: str
    VoiceOver: str
    ProductShot: Literal["True", "False"]

    @field_validator("ProductShot", mode="before")
    @classmethod
    def normalize_product_shot(cls, value: Any) -> Any:
        if value is True:
            return "True"
        if value is False:
            return "False"
        if isinstance(value, str):
            cleaned = value.strip().lower()
            if cleaned == "true":
                return "True"
            if cleaned == "false":
                return "False"
        return value


class Segment(BaseModel):
    SegmentNumber: int
    SegmentName: str
    SegmentStartTime: float
    SegmentEndTime: float
    Shots: List[Shot]


class VideoScript(BaseModel):
    OverallNotes: OverallNotesModel
    Segments: List[Segment]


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
