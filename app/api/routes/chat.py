"""
Chat API routes for Claude integration.
"""
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import StreamingResponse
from app.models.schemas import (
    ChatRequest,
    ChatResponse,
    StreamChatRequest,
    ErrorResponse,
)
from app.services.claude import claude_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post(
    "/",
    response_model=ChatResponse,
    responses={
        500: {"model": ErrorResponse},
    },
    summary="Send a chat message to Claude",
    description="Send a message to Claude and get a complete response",
)
async def chat(request: ChatRequest):
    """
    Chat with Claude AI.

    - **message**: Your message to Claude
    - **conversation_history**: Optional previous messages for context
    - **system_prompt**: Optional instructions for Claude's behavior
    - **model**: Optional specific Claude model to use
    - **temperature**: Response randomness (0-1, default 1.0)
    """
    try:
        # Convert Pydantic models to dicts for the service
        conversation_history = None
        if request.conversation_history:
            conversation_history = [
                {"role": msg.role, "content": msg.content}
                for msg in request.conversation_history
            ]

        # Prepare messages
        messages = conversation_history or []
        messages.append({"role": "user", "content": request.message})

        # Call Claude API
        response = await claude_service.create_message(
            messages=messages,
            model=request.model,
            system=request.system_prompt,
            temperature=request.temperature,
        )

        return ChatResponse(
            response=response["content"],
            model=response["model"],
            usage=response["usage"],
        )

    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process chat request: {str(e)}",
        )


@router.post(
    "/stream",
    summary="Stream a chat response from Claude",
    description="Send a message and receive the response as a stream",
)
async def stream_chat(request: StreamChatRequest):
    """
    Stream chat responses from Claude AI.

    Returns a text/event-stream of the response as it's generated.
    """
    try:
        # Convert conversation history
        conversation_history = None
        if request.conversation_history:
            conversation_history = [
                {"role": msg.role, "content": msg.content}
                for msg in request.conversation_history
            ]

        # Prepare messages
        messages = conversation_history or []
        messages.append({"role": "user", "content": request.message})

        async def generate():
            async for chunk in claude_service.stream_message(
                messages=messages,
                system=request.system_prompt,
            ):
                yield chunk

        return StreamingResponse(
            generate(),
            media_type="text/event-stream",
        )

    except Exception as e:
        logger.error(f"Error in stream chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to stream chat: {str(e)}",
        )
