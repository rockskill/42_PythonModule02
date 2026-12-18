#!/bin/env/python3


class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


def water_plant(plant_name: str | None = None) -> None:
    if isinstance(plant_name, str) and plant_name == plant_name.capitalize():
        print(f'Watering {plant_name}: [OK]')
    else:
        raise PlantError(f'Invalid plant name to water: \'{plant_name}\'')


def main() -> None:
    try:
        print('=== Garden Watering System ===\n')
        try:
            print('Testing valid plants...')
            print('Opening watering system')
            water_plant('Tomato')
            water_plant('Lettuce')
            water_plant('Carrots')
        except PlantError as e:
            print(f'Caught PlantError: {e}')
            print('.. ending tests and returning to main')
            return
        finally:
            print('Closing watering system\n')
        try:
            print('Testing invalid plants...')
            print('Opening watering system')
            water_plant('Tomato')
            water_plant('lettuce')
            water_plant('Carrots')
        except PlantError as e:
            print(f'Caught PlantError: {e}')
            print('.. ending tests and returning to main')
            return
        finally:
            print('Closing watering system\n')
    finally:
        print('Cleanup always happens, even with errors!')


if __name__ == '__main__':
    main()
