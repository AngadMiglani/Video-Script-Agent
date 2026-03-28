import os
from google import genai
from google.genai import types

researchInstruction = "ResearchMarketingPrompt.md"
with open(researchInstruction, 'r', encoding='utf-8') as file:
    researchInstruction_string = file.read()

def researchAgent(input):

    output = ""
    client = genai.Client(
        api_key=os.environ.get("Research_Agent_Key"),
    )

    model = "gemini-2.5-flash"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=input),
            ],
        ),
    ]
    tools = [
        types.Tool(googleSearch=types.GoogleSearch(
        )),
    ]
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_budget=-1,
        ),
        tools=tools,
        system_instruction=[
            types.Part.from_text(text=researchInstruction_string),
        ],
    )

    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        output += chunk.text

    return output


