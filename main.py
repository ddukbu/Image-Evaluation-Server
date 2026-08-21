from fastapi import FastAPI

app = FastAPI(
    title="AI Camera Guide Server",
    description="AI 촬영 가이드 서버 테스트 API",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "AI Camera Guide Server is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }


@app.get("/test")
def test():
    return {
        "message": "Render + FastAPI connection success"
    }
