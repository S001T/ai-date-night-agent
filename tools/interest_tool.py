from llm.claude_provider import ClaudeProvider


class InterestTool:

    def __init__(self):

        self.llm = ClaudeProvider()

    def analyze(
        self,
        posts: list[str]
    ) -> list[str]:

        content = "\n".join(posts)

        prompt = f"""
Analyze Instagram captions.

Return only comma separated interests.

Captions:

{content}

Example:

travel, fashion, luxury lifestyle
"""

        response = self.llm.generate(
            prompt
        )

        return [
            item.strip()
            for item in response.split(",")
            if item.strip()
        ]