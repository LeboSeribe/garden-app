"""Garden advice program.

Gives gardening advice based on the season and the type of plant.
"""

# Hardcoded values for the season and plant type.
SEASON = "summer"  # TODO: Replace with input() to allow user interaction.
PLANT_TYPE = "flower"  # TODO: Replace with input() to allow user interaction.


def get_season_advice(season):
    """Return gardening advice for the given season.

    Args:
        season (str): The season, for example "summer" or "winter".

    Returns:
        str: The advice for that season, ending with a new line.
    """
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    if season == "winter":
        return "Protect your plants from frost with covers.\n"
    return "No advice for this season.\n"


def get_plant_advice(plant_type):
    """Return gardening advice for the given type of plant.

    Args:
        plant_type (str): The plant type, for example "flower" or
            "vegetable".

    Returns:
        str: The advice for that type of plant.
    """
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    if plant_type == "vegetable":
        return "Keep an eye out for pests!"
    return "No advice for this type of plant."


def build_advice(season, plant_type):
    """Combine the season advice and the plant advice into one message.

    Args:
        season (str): The season to give advice for.
        plant_type (str): The type of plant to give advice for.

    Returns:
        str: The complete gardening advice.
    """
    return get_season_advice(season) + get_plant_advice(plant_type)


def main():
    """Generate the advice for the chosen season and plant, and print it."""
    advice = build_advice(SEASON, PLANT_TYPE)
    print(advice)


if __name__ == "__main__":
    main()

# TODO: Examples of possible features to add:
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.
