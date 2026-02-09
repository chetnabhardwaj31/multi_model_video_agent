from multi_model_video_agent.agents.image_agent import generate_video
from multi_model_video_agent.agents.audio_agent import generate_audio
from multi_model_video_agent.agents.validator_agent import validate_output


async def run_video_agent(prompt: str):
    video_path = await generate_video(prompt)

    audio_prompt = f"Background music for: {prompt}"
    audio_path = await generate_audio(audio_prompt)

    is_valid = validate_output(video_path, audio_prompt)

    return {
        "video": video_path,
        "audio": audio_path,
        "valid": is_valid
    }
