import math


def distance_traveled(time, speed):
    return speed * time


def travel_time(distance, speed):
    return distance / speed


def altitude(time, starting_altitude):
    return -0.5 * time**2 + 4 * time + starting_altitude


def battery_remaining(time, starting_battery):
    return max(0, starting_battery - 0.2 * time)


def main():
    print("Drone Flight Analyzer")

    try:
        x1 = float(input("Starting x-coordinate (m): "))
        y1 = float(input("Starting y-coordinate (m): "))
        x2 = float(input("Ending x-coordinate (m): "))
        y2 = float(input("Ending y-coordinate (m): "))

        speed = float(input("Constant speed (m/s): "))
        starting_altitude = float(input("Starting altitude (m): "))
        starting_battery = float(input("Starting battery (%): "))

        values = [x1, y1, x2, y2, speed,
                  starting_altitude, starting_battery]

        if not all(math.isfinite(value) for value in values):
            print("Please enter finite numbers.")
            return

        if speed <= 0:
            print("Speed must be greater than zero.")
            return

        if starting_altitude < 0 or not 0 <= starting_battery <= 100:
            print("Altitude must be nonnegative; battery must be 0–100.")
            return

    except ValueError:
        print("Please enter numbers only.")
        return

    # Rectangular coordinates and the distance formula
    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    duration = travel_time(distance, speed)

    print("\nFLIGHT RESULTS")
    print(f"Distance: {distance:.2f} meters")
    print(f"Estimated flight time: {duration:.2f} seconds")

    # Linear equation of the flight path
    if x1 == x2 and y1 == y2:
        print("The starting and ending locations are the same.")
    elif x1 == x2:
        print(f"Flight path: x = {x1:.2f}")
    else:
        slope = (y2 - y1) / (x2 - x1)
        intercept = y1 - slope * x1
        print(f"Flight path: y = {slope:.2f}x {intercept:+.2f}")

    remaining = battery_remaining(duration, starting_battery)
    print(f"Estimated battery remaining: {remaining:.1f}%")

    if 0.2 * duration > starting_battery:
        print("The battery model predicts insufficient charge.")

    # Show a short portion of the flight.
    print("\nTIME    DISTANCE    ALTITUDE")
    for second in range(6):
        if second <= duration:
            distance_now = distance_traveled(second, speed)
            height_now = altitude(second, starting_altitude)
            print(
                f"{second:>3} s   "
                f"{distance_now:>7.2f} m   "
                f"{height_now:>7.2f} m"
            )


main()