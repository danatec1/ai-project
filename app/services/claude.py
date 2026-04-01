"""
Claude API service for handling AI interactions.
"""
from typing import List, Dict, Any, Optional
from anthropic import Anthropic, AsyncAnthropic
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)


class ClaudeService:
    """Service class for interacting with Anthropic's Claude API."""

    def __init__(self):
        """Initialize Claude API client."""
        self.client = Anthropic(api_key=settings.anthropic_api_key)
        self.async_client = AsyncAnthropic(api_key=settings.anthropic_api_key)
        self.default_model = "claude-3-5-sonnet-20241022"
        self.max_tokens = 4096

    async def create_message(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        system: Optional[str] = None,
        temperature: float = 1.0,
    ) -> Dict[str, Any]:
        """
        Create a message using Claude API.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            model: Claude model to use (defaults to claude-3-5-sonnet)
            max_tokens: Maximum tokens in response
            system: System prompt
            temperature: Response randomness (0-1)

        Returns:
            Dictionary containing the API response
        """
        try:
            response = await self.async_client.messages.create(
                model=model or self.default_model,
                max_tokens=max_tokens or self.max_tokens,
                messages=messages,
                system=system,
                temperature=temperature,
            )

            return {
                "id": response.id,
                "model": response.model,
                "role": response.role,
                "content": response.content[0].text if response.content else "",
                "stop_reason": response.stop_reason,
                "usage": {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens,
                },
            }

        except Exception as e:
            logger.error(f"Error creating Claude message: {str(e)}")
            raise

    async def chat(
        self,
        user_message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        system_prompt: Optional[str] = None,
    ) -> str:
        """
        Simple chat interface with Claude.

        Args:
            user_message: The user's message
            conversation_history: Optional previous messages
            system_prompt: Optional system instructions

        Returns:
            Claude's response text
        """
        messages = conversation_history or []
        messages.append({"role": "user", "content": user_message})

        response = await self.create_message(
            messages=messages,
            system=system_prompt,
        )

        return response["content"]

    async def stream_message(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        system: Optional[str] = None,
    ):
        """
        Stream a message response from Claude API.

        Args:
            messages: List of message dictionaries
            model: Claude model to use
            max_tokens: Maximum tokens in response
            system: System prompt

        Yields:
            Chunks of the response text
        """
        try:
            async with self.async_client.messages.stream(
                model=model or self.default_model,
                max_tokens=max_tokens or self.max_tokens,
                messages=messages,
                system=system,
            ) as stream:
                async for text in stream.text_stream:
                    yield text

        except Exception as e:
            logger.error(f"Error streaming Claude message: {str(e)}")
            raise


# Singleton instance
claude_service = ClaudeService()
