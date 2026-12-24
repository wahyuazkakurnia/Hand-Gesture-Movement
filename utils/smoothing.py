def moving_average(values, new_value, window_size=5):
    values.append(new_value)
    if len(values) > window_size:
        values.pop(0)
    if len(values) == 0:
        return new_value
    return sum(values) / len(values)
