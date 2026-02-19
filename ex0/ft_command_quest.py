import sys


def ft_command_quest():
    print("=== Command Quest ===")

    program_name = sys.argv[0]
    args = sys.argv[1:]
    total_args = len(sys.argv)

    if len(args) == 0:
        print("No arguments provided!")
        print(f"Program name: {program_name}")
        print(f"Total arguments: {total_args}")
        return

    print(f"Program name: {program_name}")
    print(f"Arguments received: {len(args)}")

    for i, arg in enumerate(args, start=1):
        print(f"Argument {i}: {arg}")

    print(f"Total arguments: {total_args}")


if __name__ == "__main__":
    ft_command_quest()
