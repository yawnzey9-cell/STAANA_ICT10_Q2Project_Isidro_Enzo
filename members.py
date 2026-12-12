"""School club members list (ICT 10 Drill 2)."""

from pyscript import document

# Original members, grouped by grade level
grade_7 = {'Alice Blue', 'Anita Bath', 'Billy Sparks'}
grade_8 = {'Eileen Dover', 'Ella Vator', 'Francisco Portero', 'Joe Kerr'}
grade_9 = {'Juanito Lakarin', 'Justin Case', 'Ligaya Anonuevo'}
grade_10 = {'Paige Turner', 'Restituto Fruto', 'Sheldon Cooper',
            'Tam Nguyen'}

# Set that stores the members added through the form
new_members = set()


def result_checker(event):
    """Add the new member, then show all members and the total count."""
    global new_members

    # Text typed into the input boxes
    first_name = document.querySelector('#first_name').value
    last_name = document.querySelector('#last_name').value

    # Join both names, remove extra spaces, and capitalize each word
    full_name = " ".join(f"{first_name} {last_name}".split()).title()

    # Add the new name using the union operator
    new_members |= {full_name}

    # Combine every set, then remove the blank entry if there is one
    all_members = (
        grade_7 | grade_8 | grade_9 | grade_10 | new_members
    ) - {""}

    # Sets have no order, so sort the names alphabetically
    member_list = "\n".join(sorted(all_members))

    # Show the full list and total (innerText treats input as plain text)
    document.querySelector("#result").innerText = (
        f"All members:\n{member_list}\n\nTotal members: {len(all_members)}"
    )
