#!/usr/bin/env python3
"""
Simple voice agent that starts conversation immediately (no hotword detection).
Good for testing on Mac or when you don't need "Hey Eleven" wake word.

Usage:
    python main.py
    
Press Ctrl+C to end the conversation.
"""

import os
import signal
import sys
from dotenv import load_dotenv

load_dotenv()

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation, ConversationInitiationData
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface


def main():
    agent_id = os.getenv("ELEVENLABS_AGENT_ID")
    api_key = os.getenv("ELEVENLABS_API_KEY")
    
    if not agent_id:
        print("Error: ELEVENLABS_AGENT_ID not set in .env")
        sys.exit(1)
    
    if not api_key:
        print("Error: ELEVENLABS_API_KEY not set in .env")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("🎄 Christmas 2025 Voice Agent 🎄")
    print("=" * 50)
    print("\nStarting conversation...")
    print("Speak into your microphone to talk to the agent.")
    print("Press Ctrl+C to end the conversation.\n")
    
    client = ElevenLabs(api_key=api_key)
    
    conversation = Conversation(
        client,
        agent_id,
        requires_auth=True,
        audio_interface=DefaultAudioInterface(),
        callback_agent_response=lambda response: print(f"Agent: {response}"),
        callback_agent_response_correction=lambda original, corrected: print(f"Agent: {original} -> {corrected}"),
        callback_user_transcript=lambda transcript: print(f"You: {transcript}"),
    )
    
    def handle_shutdown(sig, frame):
        print("\n\nEnding conversation...")
        conversation.end_session()
    
    signal.signal(signal.SIGINT, handle_shutdown)
    signal.signal(signal.SIGTERM, handle_shutdown)
    
    conversation.start_session()
    print("✅ Connected! Start speaking...\n")
    
    conversation_id = conversation.wait_for_session_end()
    print(f"\nConversation ended. ID: {conversation_id}")


if __name__ == "__main__":
    main()
