import json
import subprocess

# Ask the user for the local SSH server address
target = input("Enter local SSH server IP (127.0.0.1): ").strip()

# Validate the input for our local test environment
if target != "127.0.0.1":
    print("Invalid input. Enter 127.0.0.1 for local testing.")
    exit(1)

# Run the SSH audit
try:
    result = subprocess.run(
        ["ssh-audit", "--skip-rate-test", "-j", "127.0.0.1"],
        capture_output=True,
        text=True,
        timeout=60
    )
except subprocess.TimeoutExpired:
    print("SSH audit failed. Connection timed out.")
    exit(1)
except FileNotFoundError:
    print("SSH audit tool is not installed.")
    exit(1)

# Validate the audit results
try:
    audit_data = json.loads(result.stdout)

    if not isinstance(audit_data, dict) or not all(
        key in audit_data for key in ["banner", "enc", "kex"]
    ):
        raise ValueError("Incomplete audit results")

except ValueError:
    print("SSH audit failed. No valid results received.")
    exit(1)

# Save fresh JSON results
with open("ssh_audit_results.json", "w") as file:
    json.dump(audit_data, file, indent=4)

# Collect server information
server = audit_data["banner"]["software"]
protocol = audit_data["banner"]["protocol"]

# Create the security report
report_lines = [
    "SSH Security Audit Report",
    "=========================",
    f"Target: {target}",
    f"Server: {server}",
    f"Protocol: {protocol}",
    f"Encryption algorithms: {len(audit_data['enc'])}",
    f"Key exchange algorithms: {len(audit_data['kex'])}"
]

# Review encryption and key exchange algorithms
for category, title in [
    ("enc", "Encryption Security Findings"),
    ("kex", "Key Exchange Security Findings")
]:
    report_lines.append(f"\n{title}:")
    findings = 0

    for algorithm in audit_data[category]:
        notes = algorithm.get("notes", {})

        for severity in ["warn", "fail"]:
            for finding in notes.get(severity, []):
                report_lines.append(
                    f"{severity.upper()}: {algorithm['algorithm']}"
                )
                report_lines.append(f"Finding: {finding}")
                findings += 1

    if findings == 0:
        report_lines.append("No warnings or failures identified.")

# Display and save the report
report_text = "\n".join(report_lines)
print(report_text)

with open("ssh_security_report.txt", "w") as report:
    report.write(report_text)

print("\nAudit completed successfully.")
print("JSON results and security report saved.")