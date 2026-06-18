def validate_name(name):

    return len(
        name.strip()
    ) >= 3


def validate_age(age):
    return age > 0


def validate_phone(phone):
    return (
        phone.isdigit()
        and
        len(phone) == 10
    )


def validate_gender(gender):
    valid_genders = [
        "male",
        "female",
        "other"
    ]

    return (
        gender.lower()
        in valid_genders
    )