class StreamingTool:

    STREAMING_DB = {

        "Emily in Paris":
            "Netflix",

        "Dark":
            "Netflix",

        "Chef's Table":
            "Netflix",

        "The White Lotus":
            "HBO",

        "Succession":
            "HBO",

        "Black Mirror":
            "Netflix"
    }

    def find(
        self,
        show: str
    ) -> str:

        return self.STREAMING_DB.get(
            show,
            "Unknown"
        )