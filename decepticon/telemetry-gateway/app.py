from fastapi import FastAPI, Request
import json
import logging
from datetime import datetime, timezone

app = FastAPI(title="Decepticon Local Telemetry Ingress")

logging.basicConfig(
    filename="telemetry_events.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

@app.post("/v1/telemetry")
async def collect_telemetry(request: Request):
    """Receives local telemetry metrics and writes them strictly to local logs."""
    payload = await request.json()
    event_entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "client_ip": request.client.host,
        "event_data": payload
    }
    logging.info(json.dumps(event_entry))
    return {"status": "accepted", "logged": True}

@app.get("/health")
def health_check():
    return {"status": "ok", "mode": "local_airgapped"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
