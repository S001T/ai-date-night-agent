from tools.instagram_tool import InstagramTool
from tools.interest_tool import InterestTool
from tools.recommendation_tool import RecommendationTool
from tools.streaming_tool import StreamingTool

from llm.claude_provider import (
    ClaudeProvider
)

from models.recommendation import RecommendationResult


class DateNightAgent:

    def __init__(self):

        self.instagram = InstagramTool()

        self.interests = InterestTool()

        self.recommendation = RecommendationTool()

        self.streaming = StreamingTool()

        self.llm = ClaudeProvider()

    def run(
        self,
        username: str
    ) -> RecommendationResult:

        profile = self.instagram.get_profile(
            username
        )

        interests = self.interests.analyze(
            profile.posts
        )

        show = self.recommendation.recommend(
            interests
        )

        platform = self.streaming.find(
            show
        )

        prompt = f"""
Interests:

{interests}

Show:

{show}

Platform:

{platform}

Explain recommendation
in 3 short sentences.
"""

        explanation = self.llm.generate(
            prompt
        )

        return RecommendationResult(

            interests=interests,

            show=show,

            platform=platform,

            explanation=explanation
        )