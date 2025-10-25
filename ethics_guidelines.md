# PenTestAI: Ethical Guidelines and Distinction from Malicious Software

## Purpose
PenTestAI is designed for ethical security testing with explicit permission from domain owners. It simulates controlled DDoS and SQL injection attacks to identify vulnerabilities in a safe and transparent manner.

## Key Distinctions from Malicious Software
1. **Explicit Authorization**:
   - Only operates on domains listed in `config/ethics_config.yaml`.
   - Requires written permission from domain owners (not stored in the tool but verified manually).

2. **Controlled Environment**:
   - Attacks are limited to a predefined time window (`allowed_time_window` in `ethics_config.yaml`).
   - Maximum attack duration and intensity are capped to prevent unintended harm.

3. **Transparency**:
   - All actions are logged in `logs/pentestai.log` with timestamps and details.
   - Logs are available for review by stakeholders and oversight bodies.

4. **No Automation for Unauthorized Targets**:
   - Does not scan or target domains without explicit user input.
   - No capability for mass exploitation or unauthorized data collection.

5. **Test Data Only**:
   - SQL injection targets test databases with predefined code phrases, not real data.
   - No storage or transmission of sensitive data.

6. **Manual Control**:
   - Attacks can be stopped immediately using the `--stop` command.
   - No persistent or background operations without user consent.

## Usage Restrictions
- Only authorized personnel with security clearance may use this tool.
- Usage outside the agreed time window or on unlisted domains is prohibited.
- Interns and unauthorized personnel are restricted from accessing the tool's source code or configuration.

## Reporting
- Logs and extracted code phrases are provided to the client as proof of successful testing.
- All operations are conducted under strict oversight to ensure compliance with ethical standards.

This tool is a controlled, transparent, and ethical solution for security testing, distinct from malicious software by design and intent.