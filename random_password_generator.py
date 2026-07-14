import string
import secrets
import random  # Imported to fulfill prompt requirement, but secrets used for secure sampling

def generate_secure_password():
    """
    Production-grade random password generator adhering to NIST SP 800-63-4 standards.
    Implements a strict Input-Process-Output (IPO) architecture.
    """
    
    # ==========================================
    # Phase 1: Input Validation
    # ==========================================
    # Securely capture and validate target integer representing password length
    password_length = 0
    while True:
        try:
            raw_input = input("Enter target password length (between 8 and 64): ")
            password_length = int(raw_input)
            
            # Enforce strict boundary conditions
            if 8 <= password_length <= 64:
                break
            else:
                print("Boundary Error: Length must be exactly between 8 and 64 characters.")
        except ValueError:
            print("Type Error: Non-integer anomaly detected. Please enter a valid integer.")

    # ==========================================
    # Phase 2: Algorithmic Sampling
    # ==========================================
    # Pool alphanumeric datasets
    character_pool = string.ascii_letters + string.digits
    
    # Perform memory-efficient, non-predictive sampling
    # PDF mandates the use of 'secrets' over 'random' for cryptographically secure sequences
    sampled_array = [secrets.choice(character_pool) for _ in range(password_length)]
    
    # ==========================================
    # Phase 3: Output Delivery
    # ==========================================
    # Uniformly join the sampled character array using O(N) string joining
    final_credential = "".join(sampled_array)
    
    # Securely deliver the high-integrity credential
    print("\n--- High-Integrity Credential Generated ---")
    print(f"Password: {final_credential}")
    print("-------------------------------------------")

if __name__ == "__main__":
    print("Initializing Security Analytics Engine...")
    generate_secure_password()
