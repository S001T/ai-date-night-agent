class RecommendationTool:

    SHOWS = {

        "travel":
            "The White Lotus",

        "fashion":
            "Emily in Paris",

        "luxury lifestyle":
            "The White Lotus",

        "technology":
            "Black Mirror",

        "business":
            "Succession",

        "food":
            "Chef's Table"
    }

    def recommend(
        self,
        interests: list[str]
    ) -> str:

        for interest in interests:

            key = interest.lower()

            if key in self.SHOWS:

                return self.SHOWS[key]

        return "The White Lotus"