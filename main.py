import sys

from agent import (
    DateNightAgent
)


def main():

    if len(sys.argv) < 2:

        print(
            "Usage:"
            " python main.py username"
        )

        return

    username = sys.argv[1]

    agent = DateNightAgent()

    result = agent.run(
        username
    )

    print()

    print(
        "===== DATE NIGHT AGENT ====="
    )

    print()

    print(
        "Interests:"
    )

    for interest in result.interests:

        print(
            "-",
            interest
        )

    print()

    print(
        "Show:",
        result.show
    )

    print(
        "Platform:",
        result.platform
    )

    print()

    print(
        result.explanation
    )


if __name__ == "__main__":
    main()