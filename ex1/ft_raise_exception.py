#!/usr/bin/env python3

def input_temperature(tmp_str: str | None = None) -> None:
    if isinstance(tmp_str, str):
        try:
            print(f'Input data is: \'{tmp_str}\'')
            digits: list[str | None] = [
                '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'
            ]
            signs: list[str | None] = ['+', '-']
            for c in tmp_str:
                if (c not in digits) and (c not in signs):
                    raise TypeError
            tmp_int: int = int(tmp_str)
            if tmp_int > 40 or tmp_int < 0:
                raise ValueError
            else:
                print(f'Temperature is now {tmp_int}˚C')
        except (TypeError):
            print(f'Caught {input_temperature.__name__} error:\
 invalid literal for int() with base 10: \'{tmp_str}\'')
        except (ValueError):
            if tmp_int > 40:
                print(f'Caught {input_temperature.__name__} error:\
 {tmp_int}˚C is too hot for plants (max 40˚C)')
            elif tmp_int < 0:
                print(f'Caught {input_temperature.__name__} error:\
 {tmp_int}˚C is too cold for plants (min 0˚C)')
        finally:
            print()


def main() -> None:
    print('=== Garden Temperature ===\n')
    input_temperature('25')
    input_temperature('abc')
    input_temperature('100')
    input_temperature('-50')
    print('All tests completed - program didn\'t crash!')


if __name__ == '__main__':
    main()
