#!/usr/bin/env python3


class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def main():
    print('=== Custom Garden Errors Demo ===')
    print('Testing PlantError...')
    try:
        raise PlantError('The tomato plant is wilting!')
    except PlantError as e:
        print(f'Caught PlantError: {e}\n')
    print('Testing WaterError...')
    try:
        raise WaterError('Not enough water in the tank!')
    except WaterError as e:
        print(f'Caught WaterError: {e}\n')
    print('Testing catching all garden errors...')
    try:
        raise PlantError('The tomato plant is wilting!')
    except GardenError as e:
        print(f'Caught GardenError: {e}')
    try:
        raise WaterError('Not enough water in the tank!')
    except GardenError as e:
        print(f'Caught GardenError: {e}\n')
    print('All custom error types work correctly!')


if __name__ == '__main__':
    main()
