# Travel Weather Planner

freeCodeCamp Python lab: **[Travel Weather Planner](https://www.freecodecamp.org/learn/python-v9/lab-travel-weather-planner/build-a-travel-weather-planner)**.

Decides whether a commute is possible from the distance, the weather and the transport available, printing `True` or `False`.

## What it does

- Inputs: `distance_mi`, `is_raining`, `has_bike`, `has_car`, `has_ride_share_app`
- No distance (falsy value): not possible
- Up to 1 mile: possible only if it isn't raining
- Over 1 and up to 6 miles: possible only with a bike and no rain
- Over 6 miles: possible with a car or a ride-share app

**Concepts:** Booleans, `if`/`elif`/`else`, boolean operators, truthy/falsy values

## Run it

```bash
python main.py
```
