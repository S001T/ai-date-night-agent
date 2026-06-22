from pydantic import BaseModel


class RecommendationResult(BaseModel):

    interests: list[str]

    show: str

    platform: str

    explanation: str