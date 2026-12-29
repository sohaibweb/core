from typing import Generator
import random


def gen_event() -> Generator[tuple[str, str], None, None]:

    players = ["bob", "alice", "dylan", "charlie"]
    actions = ["run", "eat", "sleep", "grab", "move", "swim", "climb",
               "use", "release"]

    while True:
        yield (
            random.choice(players),
            random.choice(actions)
        )


def consume_event(
        events: list[tuple[str, str]]
        ) -> Generator[tuple[str, str], None, None]:
    while len(events) != 0:
        event = random.choice(events)
        events.remove(event)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")

    result = gen_event()
    for i in range(0, 1000):
        player, action = next(result)
        print(f"Event {i}: Player {player} performed action: {action}")

    events = []

    for _ in range(0, 10):
        player, action = next(result)
        events.append((player, action))

    print(f"Built list of 10 events: {events}")
    for event in consume_event(events):
        print(f"Got event from list:{event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
