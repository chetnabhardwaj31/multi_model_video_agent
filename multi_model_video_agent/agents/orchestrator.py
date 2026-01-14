from multi_model_video_agent.agents.prompt_agent import optimize_prompt
from multi_model_video_agent.agents.image_agent import generate_images
from multi_model_video_agent.agents.audio_agent import generate_audio_prompt
from multi_model_video_agent.agents.validator_agent import validate_output
from multi_model_video_agent.video.assembler import assemble_video


async def run_video_agent(prompt: str) -> dict:
    refined_prompt = await optimize_prompt(prompt)

    frames = await generate_images(refined_prompt)
    audio_prompt = await generate_audio_prompt(refined_prompt)
    video_path = assemble_video(frames, audio_prompt)

    result = {
        "prompt": refined_prompt,
        "frames": frames,
        "audio_prompt": audio_prompt,
        "video": video_path
    }

    # ✅ VALIDATE THE FINAL RESULT (ONLY ONE ARG)
    validated = await validate_output(result)
    return validated
