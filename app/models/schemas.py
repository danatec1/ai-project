"""
Pydantic models for request/response validation.
"""
from typing import List, Optional, Dict
from pydantic import BaseModel, Field


class Message(BaseModel):
    """Chat message model."""

    role: str = Field(..., description="Message role: 'user' or 'assistant'")
    content: str = Field(..., description="Message content")


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""

    message: str = Field(..., description="User's message", min_length=1)
    conversation_history: Optional[List[Message]] = Field(
        default=None,
        description="Previous conversation messages"
    )
    system_prompt: Optional[str] = Field(
        default=None,
        description="System instructions for Claude"
    )
    model: Optional[str] = Field(
        default=None,
        description="Claude model to use"
    )
    temperature: Optional[float] = Field(
        default=1.0,
        ge=0.0,
        le=1.0,
        description="Response randomness (0-1)"
    )


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""

    response: str = Field(..., description="Claude's response")
    model: str = Field(..., description="Model used")
    usage: Dict[str, int] = Field(..., description="Token usage statistics")


class StreamChatRequest(BaseModel):
    """Request model for streaming chat endpoint."""

    message: str = Field(..., description="User's message", min_length=1)
    conversation_history: Optional[List[Message]] = Field(
        default=None,
        description="Previous conversation messages"
    )
    system_prompt: Optional[str] = Field(
        default=None,
        description="System instructions"
    )


class HealthResponse(BaseModel):
    """Health check response."""

    status: str = Field(..., description="Service status")
    version: str = Field(..., description="API version")
    claude_api: str = Field(..., description="Claude API status")


class ErrorResponse(BaseModel):
    """Error response model."""

    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(default=None, description="Detailed error information")
