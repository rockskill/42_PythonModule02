#!/usr/bin/env python3

def input_temperature(temp_str: str | None = None) -> None:
    if isinstance(temp_str, str):
        try:
            print(f'Input data is: \'{temp_str}\'')
            print(f'Temperature is now {int(temp_str)}˚C')
        except (ValueError):
            print(f'Caught {input_temperature.__name__} error:\
 invalid literal for int() with base 10: \'{temp_str}\'')
        finally:
            print()


def main() -> None:
    print('=== Garden Temperature ===\n')
    input_temperature('25')
    input_temperature('abc')
    print('All tests completed - program didn\'t crash!')


if __name__ == '__main__':
    main()
