def greet(name: str = "RAG+Agent") -> str:
    return f"Hello, {name}!"


def main() -> int:
    print(greet())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
