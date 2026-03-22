"""Main entry point for the application."""


def hello_world() -> str:
    """Return a greeting message."""
    return "Hello, World!"


def main() -> None:
    """Main function."""
    print(hello_world())


if __name__ == "__main__":
    main()
