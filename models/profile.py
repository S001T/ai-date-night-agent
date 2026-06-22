from pydantic import BaseModel


class ProfileData(BaseModel):

    username: str

    posts: list[str]