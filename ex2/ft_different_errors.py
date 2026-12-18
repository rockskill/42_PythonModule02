#!/usr/bin/env python3

def garden_operations(operation_number: int | None = None) -> None:
    if isinstance(operation_number, int):
        try:
            match(operation_number):
                case 0:
                    raise ValueError
                case 1:
                    raise ZeroDivisionError
                case 2:
                    raise FileNotFoundError
                case 3:
                    raise TypeError
                case _:
                    print('Operation completed successfully!')
                    return
        except ValueError:
            print('Caught ValueError: invalid literal for int() with base 10:\
 \'abc\'')
        except ZeroDivisionError:
            print('Caught ZeroDivisionError: division by zero')
        except FileNotFoundError:
            print('Caught FileNotFoundError: [Errno 2] No such file or\
 directory: \'/non/existent/file\'')
        except TypeError:
            print('Caught TypeError: can only concatenate str (not "int")\
 to str')


def main() -> None:
    print('=== Garden Error Types Demo ===')

    print('Testing operation 0...')
    garden_operations(0)
    print('Testing operation 1...')
    garden_operations(1)
    print('Testing operation 2...')
    garden_operations(2)
    print('Testing operation 3...')
    garden_operations(3)
    print('Testing operation 4...')
    garden_operations(4)
    print('\nAll error types tested successfully!', end='')


if __name__ == '__main__':
    main()
