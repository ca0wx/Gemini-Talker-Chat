import ollama
import edge_tts
import asyncio
import os
from playsound3 import playsound

try:
    os.system("cls")
    while True:
        inp = input("Sen: ")
        response = ollama.chat(model="gemini-3-flash-preview", messages=[{"role": "user", "content": inp}])
        async def speech():
            txt = response["message"]["content"]
            print(f"Gemini: {txt}")
            filename = "ses.mp3"
            communicate = edge_tts.Communicate(txt, voice="tr-TR-AhmetNeural")
            await communicate.save(filename)
            playsound(filename)
            if os.path.exists(filename):
                os.remove(filename)
        asyncio.run(speech())
except Exception as e:
    print(f"{e}")
