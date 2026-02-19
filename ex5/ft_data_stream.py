import time
from typing import Generator


def game_event_generator(count: int) -> Generator:
    """Generate game events on-demand using yield"""
    players = ['alice', 'bob', 'charlie', 'diana', 'eve']
    event_types = ['killed monster', 'found treasure', 'leveled up',
                   'completed quest', 'died']

    for i in range(count):
        player = players[i % len(players)]
        level = (i % 20) + 1
        event_type = event_types[i % len(event_types)]

        event = {
            'id': i + 1,
            'player': player,
            'level': level,
            'action': event_type
        }
        yield event


def filter_high_level_players(events: Generator,
                              min_level: int = 10) -> Generator:
    """Filter events for high-level players"""
    for event in events:
        if event['level'] >= min_level:
            yield event


def fibonacci_generator(n: int) -> Generator:
    """Generate first n Fibonacci numbers"""
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1


def is_prime(num: int) -> bool:
    """Check if a number is prime"""
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True


def prime_generator(count: int) -> Generator:
    """Generate first count prime numbers"""
    num = 2
    found = 0
    while found < count:
        if is_prime(num):
            yield num
            found += 1
        num += 1


def ft_data_stream():
    """Main function to demonstrate data streaming with generators"""
    print("=== Game Data Stream Processor ===")

    total_events = 1000
    print(f"Processing {total_events} game events...")

    # Start timing
    start_time = time.time()

    # Create the event generator
    events = game_event_generator(total_events)

    # Process events using streaming
    total_processed = 0
    high_level_count = 0
    treasure_count = 0
    levelup_count = 0

    # Show first 3 events
    events_to_show = 3
    shown_count = 0

    for event in events:
        # Show first few events
        if shown_count < events_to_show:
            print(f"Event {event['id']}: Player {event['player']} "
                  f"(level {event['level']}) {event['action']}")
            shown_count += 1
        elif shown_count == events_to_show:
            print("...")
            shown_count += 1

        # Count statistics
        total_processed += 1
        if event['level'] >= 10:
            high_level_count += 1
        if event['action'] == 'found treasure':
            treasure_count += 1
        if event['action'] == 'leveled up':
            levelup_count += 1

    # End timing
    end_time = time.time()
    processing_time = end_time - start_time

    # Display analytics
    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {total_processed}")
    print(f"High-level players (10+): {high_level_count}")
    print(f"Treasure events: {treasure_count}")
    print(f"Level-up events: {levelup_count}")
    print("Memory usage: Constant (streaming)")
    print(f"Processing time: {processing_time:.3f} seconds")

    # Demonstrate generator examples
    print("\n=== Generator Demonstration ===")

    # Fibonacci sequence
    fib_gen = fibonacci_generator(10)
    fib_numbers = []
    for num in fib_gen:
        fib_numbers.append(str(num))
    print(f"Fibonacci sequence (first 10): {', '.join(fib_numbers)}")

    # Prime numbers
    prime_gen = prime_generator(5)
    prime_numbers = []
    for num in prime_gen:
        prime_numbers.append(str(num))
    print(f"Prime numbers (first 5): {', '.join(prime_numbers)}")


if __name__ == "__main__":
    ft_data_stream()
