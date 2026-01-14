def validate_output(images: list, audio_prompt: str) -> bool:
    return bool(images) and bool(audio_prompt)
