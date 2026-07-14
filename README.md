# Random Password Generator (Project 3)

## Overview
This project is an enterprise-grade Random Password Generator designed as part of the DecodeLabs Industrial Training Kit (Project 3). It strictly follows the **Input-Process-Output (IPO)** system architecture and adheres to the **2024 NIST SP 800-63-4** digital identity guidelines. 

The system transitions from junior-level deterministic scripting to professional-grade engineering by prioritizing high-entropy length over predictable complexity rules and leveraging cryptographically secure randomness.

## Architecture (IPO Workflow)
The application is structured into three distinct phases to ensure reliability, security, and maintainability:

1. **Phase 1: Input & Boundary Validation**
   - securely captures the target integer for the password length.
   - Enforces strict boundary conditions (minimum 8, maximum 64 characters) to fulfill high-entropy data requirements.
   - Implements robust exception handling to gracefully manage non-integer anomalies without system crashes.

2. **Phase 2: Processing & Core Transformation Engine**
   - Pools standard alphanumeric character datasets (`string.ascii_letters` and `string.digits`).
   - Abandons the mathematically unfit pseudo-random number generator (`random` module) in favor of the `secrets` module, tapping into the operating system's hardware-level noise for cryptographically secure non-predictive sampling.
   - Utilizes Python's `"".join()` method on an array comprehension to achieve highly efficient **O(N) linear time complexity** and optimal memory management, completely avoiding the quadratic overhead (O(N^2)) of string concatenation loops.

3. **Phase 3: Output & Presentation**
   - Assembles the sampled character array into a uniform, high-integrity credential string.
   - Securely delivers the payload back to the user interface.

## Compliance
- **NIST SP 800-63-4 Guidelines**: Prioritizes absolute sample length over legacy, human-patterned complexity rules (e.g., mandatory symbols). 
- **Cryptographic Security**: Ensures all password generation utilizes hardware-level OS noise via `secrets.choice()`, eliminating the vulnerabilities of deterministic Mersenne Twister algorithms.

## Prerequisites
- Python 3.6+ (Required for the built-in `secrets` module).

## How to Run
Execute the script from your terminal:

```bash
python random_password_generator.py
```

Follow the on-screen prompts to input your desired password length.
