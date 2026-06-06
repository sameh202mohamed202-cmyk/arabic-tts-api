from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
import edge_tts
import asyncio
import os
import uuid

app = FastAPI()

@app.get("/")
def root():
    return {"status": "TTS API شغال ✅"}

@app.post("/tts")
async def text_to_speech(data: dict):
    text = data.get("text", "")
    voice = data.get("voice", "ar-EG-ShakirNeural")
    
    if not text:
        raise HTTPException(status_code=400, detail="محتاج نص")
    
    filename = f"/tmp/{uuid.uuid4()}.mp3"
    
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(filename)
    
    return FileResponse(
        filename,
        media_type="audio/mpeg",
        filename="audio.mp3"
    )

@app.get("/voices")
async def list_voices():
    voices = await edge_tts.list_voices()
    arabic = [v for v in voices if v["Locale"].startswith("ar")]
    return {"voices": arabic}
