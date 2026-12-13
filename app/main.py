from fastapi import FastAPI, status

app = FastAPI(title="My API")


@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "0k"}