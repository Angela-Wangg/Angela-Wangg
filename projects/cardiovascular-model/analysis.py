def cardiac_output(heart_rate, stroke_volume):
    if heart_rate < 0 or stroke_volume < 0:
        raise ValueError("Inputs must be nonnegative")
    return heart_rate * stroke_volume / 1000

if __name__ == "__main__":
    print("heart_rate_bpm,stroke_volume_ml,cardiac_output_l_min")
    for hr, sv in [(60,70),(75,70),(100,80),(120,90)]:
        print(f"{hr},{sv},{cardiac_output(hr,sv):.2f}")
    assert cardiac_output(75,80) == 6.0
