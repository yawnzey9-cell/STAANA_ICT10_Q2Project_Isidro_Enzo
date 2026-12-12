"""Non-metal element information finder (ICT 10 Skills Test)."""

from pyscript import document

# Symbol: (element name, atomic number, atomic mass)
ELEMENTS = {
    "H": ("Hydrogen", 1, 1.008),
    "He": ("Helium", 2, 4.0026),
    "C": ("Carbon", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen", 8, 15.999),
    "F": ("Fluorine", 9, 18.998),
    "Ne": ("Neon", 10, 20.180),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.06),
    "Cl": ("Chlorine", 17, 35.45),
    "Ar": ("Argon", 18, 39.948),
    "Se": ("Selenium", 34, 78.971),
    "Br": ("Bromine", 35, 79.904),
    "Kr": ("Krypton", 36, 83.798),
    "I": ("Iodine", 53, 126.90),
    "Xe": ("Xenon", 54, 131.29),
    "Rn": ("Radon", 86, 222),
}


def element_checker(event):
    """Look up the typed symbol and show the element's details."""
    # Area where the answer is displayed
    output = document.getElementById("result")

    # Typed symbol, cleaned so that "cl" becomes "Cl"
    symbol = document.getElementById("element_name").value.strip().title()

    # Show an error if the symbol is not a listed non-metal
    if symbol not in ELEMENTS:
        output.innerHTML = (
            '<p class="error">That symbol does not exist in the '
            "non-metals list.</p>"
        )
        return

    # Split the stored tuple into three variables
    name, number, mass = ELEMENTS[symbol]

    # Label and value for each row of the result
    details = (
        ("Symbol", symbol),
        ("Element", name),
        ("Atomic Number", number),
        ("Atomic Mass", mass),
    )

    # Build one row of HTML per detail
    output.innerHTML = "".join(
        f'<div class="row"><span>{label}</span><strong>{value}</strong></div>'
        for label, value in details
    )
