from fastapi import FastAPI
from app.api.routes import router


def create_app() -> FastAPI:
    app = FastAPI(
        title="RoleFitX",
        description="Helps to generate cover letters,tailored to your resume",
        version="1.0.0"
    )

    app.include_router(router)

    return app


app = create_app()
