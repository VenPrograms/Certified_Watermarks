import matplotlib.pyplot as plt
import re

def parse_output(filename):
    radii = []
    accuracies = []
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Split by the hashtags to get each Epsilon block
            blocks = content.split('#########################')
            for block in blocks:
                # Find the Epsilon value
                eps_match = re.search(r"Epsilon\s*:\s*([\d\.]+)", block)
                if eps_match:
                    radius = float(eps_match.group(1))
                    # Find the LAST percentage-like number in the block 
                    # (e.g., 100.0 or 96.875)
                    acc_matches = re.findall(r"(\d+\.\d+)\s*\n", block)
                    if acc_matches:
                        # The percentage is usually the last float printed in the block
                        accuracy = float(acc_matches[-1])
                        radii.append(radius)
                        accuracies.append(accuracy)
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
    return radii, accuracies

r_10, acc_10 = parse_output('certify_10296202.out')
r_100, acc_100 = parse_output('certify_10299915.out') 

plt.figure(figsize=(10, 6))
plt.plot(r_10, acc_10, 'r--', marker='o', label='10 Epochs (Baseline)')
plt.plot(r_100, acc_100, 'b-', marker='s', label='100 Epochs (Smooth)')

plt.xlabel('Certified Radius (L2 distance)')
plt.ylabel('Certified Accuracy (%)')
plt.title('Certification Results: Baseline vs. Robust Training')
plt.ylim(-5, 105)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.savefig('certification_comparison.png')
print("New graph saved as certification_comparison.png")
