import asyncio
import uuid
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
import anthropic

from ag_ui.core import (
    RunAgentInput,
    RunStartedEvent,
    RunFinishedEvent,
    TextMessageStartEvent,
    TextMessageContentEvent,
    TextMessageEndEvent,
    EventType,
)
from ag_ui.encoder import EventEncoder

load_dotenv()
app = FastAPI(title="AG-UI Hello")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = anthropic.Anthropic()


@app.post("/")
async def agent_endpoint(input_data: RunAgentInput, request: Request):
    accept = request.headers.get("accept", "")
    encoder = EventEncoder(accept=accept)
    run_id = str(uuid.uuid4())
    msg_id = str(uuid.uuid4())

    # Extract the last user message content, or use a default
    user_content = "Hello! Tell me something interesting in 2-3 sentences."
    if input_data.messages:
        last = input_data.messages[-1]
        if hasattr(last, "content") and isinstance(last.content, str):
            user_content = last.content
        elif hasattr(last, "content") and isinstance(last.content, list):
            # Content can be a list of content blocks
            texts = [b.get("text", "") for b in last.content if isinstance(b, dict) and b.get("type") == "text"]
            if texts:
                user_content = " ".join(texts)

    async def event_stream():
        yield encoder.encode(RunStartedEvent(
            type=EventType.RUN_STARTED,
            thread_id=input_data.thread_id,
            run_id=run_id,
        ))

        yield encoder.encode(TextMessageStartEvent(
            type=EventType.TEXT_MESSAGE_START,
            message_id=msg_id,
            role="assistant",
        ))

        # Stream from Claude — sync client, yielding control each chunk
        with client.messages.stream(
            model="claude-sonnet-4-6",
            max_tokens=512,
            messages=[{"role": "user", "content": user_content}],
        ) as stream:
            for text_chunk in stream.text_stream:
                yield encoder.encode(TextMessageContentEvent(
                    type=EventType.TEXT_MESSAGE_CONTENT,
                    message_id=msg_id,
                    delta=text_chunk,
                ))
                await asyncio.sleep(0)  # yield to event loop between chunks

        yield encoder.encode(TextMessageEndEvent(
            type=EventType.TEXT_MESSAGE_END,
            message_id=msg_id,
        ))

        yield encoder.encode(RunFinishedEvent(
            type=EventType.RUN_FINISHED,
            thread_id=input_data.thread_id,
            run_id=run_id,
        ))

    return StreamingResponse(event_stream(), media_type=encoder.get_content_type())
