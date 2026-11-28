# Travel Weather Planner - freeCodeCamp Python lab
# https://www.freecodecamp.org/learn/python-v9/lab-travel-weather-planner/build-a-travel-weather-planner

# TODO: paste solution here
distance_mi = 0
is_raining  = False
has_bike  = False
has_car = False
has_ride_share_app = False

if not distance_mi:
    print("False")
elif distance_mi <= 1:
    if is_raining == False:
       print("True")
    else:
        print("False")
elif distance_mi > 1 and distance_mi <=6:
    if has_bike == True and is_raining == False:
        print("True")
    else:
        print("False")
elif distance_mi > 6:
    if has_car == True or has_ride_share_app == True:
        print("True")
    else:
        print("False")
