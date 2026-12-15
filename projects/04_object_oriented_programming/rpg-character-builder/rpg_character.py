## BUILD AN RPG CHARACTER
def create_character(name, strength, intelligence, charisma):
    # Validate character name
    if not isinstance(name, str):
        return "The character name should be a string"

    if name == "":
        return "The character should have a name"

    if len(name) > 10:
        return "The character name is too long"

    if " " in name:
        return "The character name should not contain spaces"

    # Validate stats are integers
    if (not isinstance(strength, int) or
        not isinstance(intelligence, int) or
        not isinstance(charisma, int)):
        return "All stats should be integers"

    # Validate minimum stat value
    if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"

    # Validate maximum stat value
    if strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"

    # Validate total points
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    # Build the character sheet
    return (
        f"{name}\n"
        f"STR {'●' * strength}{'○' * (10 - strength)}\n"
        f"INT {'●' * intelligence}{'○' * (10 - intelligence)}\n"
        f"CHA {'●' * charisma}{'○' * (10 - charisma)}"
    )
print(create_character("ren", 4, 2, 1))
