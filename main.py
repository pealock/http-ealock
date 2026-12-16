from fastapi import FastAPI
import os

app = FastAPI()

@app.post("/reboot")
async def reboot():
	os.system("sudo reboot")
	return {"Status": "Rebooting..."}
