
import re


REQUIRED_KEYS = {
    'patient_id',
    'age',
    'gender',
    'diagnosis',
    'medications',
    'last_visit_id'
}


def find_invalid_records(
    patient_id, age, gender, diagnosis, medications, last_visit_id
):
    constraints = {
        'patient_id': isinstance(patient_id, str)
        and re.fullmatch(r'p\d+', patient_id, re.IGNORECASE),

        'age': isinstance(age, int)
        and not isinstance(age, bool)
        and age >= 18,

        'gender': isinstance(gender, str)
        and gender.lower() in ('male', 'female'),

        'diagnosis': isinstance(diagnosis, str)
        or diagnosis is None,

        'medications': isinstance(medications, list)
        and all(isinstance(i, str) for i in medications),

        'last_visit_id': isinstance(last_visit_id, str)
        and re.fullmatch(r'v\d+', last_visit_id, re.IGNORECASE)
    }

    return [
        key for key, value in constraints.items()
        if not value
    ]


def validate(data):

    if not isinstance(data, (list, tuple)):
        print('Invalid format: expected a list or tuple.')
        return False

    is_invalid = False

    for index, dictionary in enumerate(data):

        if not isinstance(dictionary, dict):
            print(
                f'Invalid format: expected a dictionary at position {index}.'
            )
            is_invalid = True
            continue

        if set(dictionary.keys()) != REQUIRED_KEYS:
            print(
                f'Invalid format: record at position {index} '
                'has missing and/or invalid keys.'
            )
            is_invalid = True
            continue

        invalid_records = find_invalid_records(**dictionary)

        for key in invalid_records:
            print(
                f"Unexpected format '{key}: {dictionary[key]}' "
                f'at position {index}.'
            )
            is_invalid = True

    if is_invalid:
        print('\nMedical records validation failed.')
        return False

    print('All medical records are valid.')
    return True


if __name__ == '__main__':

    medical_records = [
        {
            'patient_id': 'P1001',
            'age': 34,
            'gender': 'Female',
            'diagnosis': 'Hypertension',
            'medications': ['Lisinopril'],
            'last_visit_id': 'V2301'
        },
        {
            'patient_id': 'p1002',
            'age': 47,
            'gender': 'Male',
            'diagnosis': 'Type 2 Diabetes',
            'medications': ['Metformin', 'Insulin'],
            'last_visit_id': 'v2302'
        },
        {
            'patient_id': 'P1003',
            'age': 15,
            'gender': 'Unknown',
            'diagnosis': 'Asthma',
            'medications': ['Albuterol', 123],
            'last_visit_id': 'V2303'
        }
    ]

    validate(medical_records)
