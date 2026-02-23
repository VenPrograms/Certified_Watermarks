import re

def parse_output(filename):
    results = {}
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Split the file into blocks based on the hashtag separator
            blocks = content.split('#########################')
            for block in blocks:
                # Extract Epsilon (Radius)
                eps_match = re.search(r"Epsilon\s*:\s*([\d\.]+)", block)
                if eps_match:
                    radius = eps_match.group(1)
                    # Find the last percentage-like float in the block (the actual accuracy)
                    # This matches lines like '100.0' or '96.875'
                    acc_matches = re.findall(r"(\d+\.\d+)\s*\n", block)
                    if acc_matches:
                        results[radius] = acc_matches[-1]
    except FileNotFoundError:
        return None
    return results

# Job IDs
baseline = parse_output('certify_10296202.out')
robust = parse_output('certify_10299915.out')

if baseline and robust:
    print(f"{'Radius':<10} | {'10-Epoch Acc (%)':<18} | {'100-Epoch Acc (%)':<18}")
    print("-" * 52)
    # Get all unique radii sorted numerically
    all_radii = sorted(set(list(baseline.keys()) + list(robust.keys())), key=float)
    for r in all_radii:
        b_acc = baseline.get(r, "0.0")
        r_acc = robust.get(r, "0.0")
        print(f"{r:<10} | {b_acc:<18} | {r_acc:<18}")
else:
    print("Error: Could not find one or both output files.")
