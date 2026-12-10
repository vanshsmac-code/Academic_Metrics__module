def calculate_gpa(marks_list):
    if not marks_list:
        return 0.0, 'No Marks Provided'

    for mark in marks_list:
        if mark < 0 or mark > 100:
            raise ValueError(f'Invalid mark entry: {mark}')

    avg = sum(marks_list) / len(marks_list)
    gpa = avg / 10.0
    honors = 'Qualified for Honors' if avg >= 75.0 else 'Standard Pass'
    return round(gpa, 2), honors


if __name__ == '__main__':
    print(calculate_gpa([60.0, 55.0, 79.0]))