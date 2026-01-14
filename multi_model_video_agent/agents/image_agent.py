import asyncio

async def generate_images(prompt: str) -> list[str]:
    await asyncio.sleep(1)
    return [
        "frame_1.png",
        "frame_2.png",
        "frame_3.png"
    ]
