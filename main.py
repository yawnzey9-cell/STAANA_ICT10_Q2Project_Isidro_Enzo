"""ICT Club candidate verification system (ICT 10 Seatwork #1)."""

from pyscript import document, when

# List of club members
CLUB_MEMBERS = [
    "Josua Ortiz",
    "Maria Santos",
    "Juan Dela Cruz",
    "Angela Reyes",
    "Miguel Torres",
    "Sofia Garcia",
    "Paolo Mendoza",
    "Bianca Lim",
]


def get_inputs():
    """Read the first and last name typed by the user."""
    # Text currently inside each input box
    first_name = document.querySelector("#first-name").value
    last_name = document.querySelector("#last-name").value
    return first_name, last_name


def build_full_name(first_name, last_name):
    """Combine both names into one cleaned, Title Case full name."""
    # Remove extra spaces, then capitalize each word
    full_name = " ".join(f"{first_name} {last_name}".split()).title()
    return full_name


def check_membership(full_name):
    """Return True if the full name is in the club members list."""
    is_member = full_name in CLUB_MEMBERS  # True or False
    return is_member


def get_message(full_name, is_member):
    """Pick the message using the True/False result as a dictionary key."""
    # One message for each possible result
    messages = {
        True: (f"Congratulations {full_name}! "
               "You are now part of the ICT club."),
        False: f"Sorry {full_name}, your name is not on the list.",
    }
    return messages[is_member]


def display_result(message):
    """Show the message in the result area."""
    result_area = document.querySelector("#result")  # Output box
    result_area.innerText = message


@when("click", "#check-button")
def handle_click(event):
    """On click: get input, check the list, and show the result."""
    first_name, last_name = get_inputs()
    full_name = build_full_name(first_name, last_name)  # Cleaned name
    is_member = check_membership(full_name)  # Membership result
    message = get_message(full_name, is_member)  # Text to display
    display_result(message)
