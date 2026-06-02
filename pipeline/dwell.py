import time

person_zone_data = {}

def enter_zone(person_id, zone):

    person_zone_data[person_id] = {
        "zone": zone,
        "start_time": time.time()
    }

    print(
        f"Person {person_id} entered {zone}"
    )


def exit_zone(person_id):

    if person_id not in person_zone_data:
        return

    start_time = person_zone_data[person_id]["start_time"]

    dwell_time = time.time() - start_time

    print(
        f"Person {person_id} stayed "
        f"{dwell_time:.2f} seconds"
    )


# Test

enter_zone(1, "MAKEUP")

time.sleep(5)

exit_zone(1)