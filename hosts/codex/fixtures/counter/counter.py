import argparse
import json


class Counter:
    def __init__(self):
        self._value = 0

    def add(self, delta: int) -> int:
        if type(delta) is not int or delta < 0:
            raise ValueError("delta must be a nonnegative integer")
        self._value += delta
        return self._value

    def value(self) -> int:
        return self._value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("delta", type=int)
    args = parser.parse_args()
    counter = Counter()
    print(json.dumps({"value": counter.add(args.delta)}))


if __name__ == "__main__":
    main()
