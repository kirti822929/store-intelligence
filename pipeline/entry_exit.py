from event_sender import send_event

ENTRY_LINE_Y = 500

previous_positions = {}


def check_crossing(person_id, current_y):

    if person_id not in previous_positions:
        previous_positions[person_id] = current_y
        return

    old_y = previous_positions[person_id]

    print(
        f"Person={person_id} Old={old_y} Current={current_y}"
    )

    # ENTRY
    if old_y < ENTRY_LINE_Y and current_y >= ENTRY_LINE_Y:

        print(
            f"ENTRY EVENT -> Person {person_id}"
        )

        send_event(
            visitor_id=str(person_id),
            event_type="ENTRY",
            zone="STORE_ENTRY"
        )

    # EXIT
    elif old_y > ENTRY_LINE_Y and current_y <= ENTRY_LINE_Y:

        print(
            f"EXIT EVENT -> Person {person_id}"
        )

        send_event(
            visitor_id=str(person_id),
            event_type="EXIT",
            zone="STORE_EXIT"
        )

    previous_positions[person_id] = current_y


# Test
if __name__ == "__main__":

    check_crossing(1, 250)
    check_crossing(1, 520)
    check_crossing(1, 480)