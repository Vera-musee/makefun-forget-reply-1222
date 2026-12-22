"""The reply that never left the drafts folder of the mind."""

import os


class MentalOutbox:
    """Tracks messages the brain swears it already sent."""

    def __init__(self):
        self.drafted = "I typed the perfect reply in my head,"
        self.felt = "felt the relief of sending it,"
        self.filed = "and my brain filed it under done."

    def excuse(self) -> str:
        """Assemble the three stages: draft, relief, filing."""
        stages = (self.drafted, self.felt, self.filed)
        return " ".join(stages)


def deliver():
    destination = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    with open(target, "w", encoding="utf-8") as outbox:
        outbox.write(MentalOutbox().excuse() + "\n")


if __name__ == "__main__":
    deliver()
