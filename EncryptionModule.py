import os
import hashlib
import time
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend


# --- COLORS AND VISUALIZATION ---
class Color:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    RESET = '\033[0m'


def log_info(title, value):
    """Helper function to print formatted logs to the screen."""
    print(f"{Color.BLUE}[INFO]{Color.RESET} {title}: {Color.GREEN}{value}{Color.RESET}")


# --- CRYPTOGRAPHY MODULE ---
class CryptoModule:
    def __init__(self):
        self.backend = default_backend()

    # 1. SHA-3 Hashing (For Message Integrity and Password Hashing)
    def sha3_hash(self, data, salt=None):
        hash_obj = hashlib.sha3_256()
        if salt:
            hash_obj.update(salt)
        hash_obj.update(data.encode('utf-8'))
        return hash_obj.hexdigest()

    # 2. AES Key and IV Generation
    def key_iv_gen(self, weak_mode=False):
        if weak_mode:
            # WORST CASE: Predictable, weak key (e.g., static bytes)
            key = b'12345678901234567890123456789012'  # Simple static key
            iv = b'1111111111111111'  # Predictable IV
        else:
            # BEST CASE: Cryptographically secure random bytes
            key = os.urandom(32)  # AES-256 Key
            iv = os.urandom(16)  # AES Block Size (16 bytes)
        return key, iv

    # 3. AES Encryption
    def encrypt(self, plaintext, key, iv):
        # Padding (PKCS7 to fit AES block size)
        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(plaintext.encode()) + padder.finalize()

        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=self.backend)
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()

        return ciphertext

    # 4. AES Decryption
    def decrypt(self, ciphertext, key, iv):
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=self.backend)
        decryptor = cipher.decryptor()
        padded_data = decryptor.update(ciphertext) + decryptor.finalize()

        # Unpadding
        unpadder = padding.PKCS7(128).unpadder()
        plaintext = unpadder.update(padded_data) + unpadder.finalize()
        return plaintext.decode('utf-8')


# --- ATTACKER MODULE ---
class AttackerModule:
    def __init__(self):
        # Simple Dictionary for attacks
        self.dictionary = ["123456", "password", "admin", "secret", "hello", "master"]

    def dictionary_attack_hash(self, target_hash, salt=None):
        print(f"\n{Color.RED}[ATTACK STARTED]{Color.RESET} Hash Dictionary Attack in progress...")
        start_time = time.time()

        for word in self.dictionary:
            # If the attacker knows the salt, they use it; otherwise, they try without salt
            h = hashlib.sha3_256()
            if salt:
                h.update(salt)
            h.update(word.encode())
            attempt = h.hexdigest()

            if attempt == target_hash:
                elapsed = time.time() - start_time
                print(f"{Color.GREEN}[CRACKED]{Color.RESET} Password found: '{word}' ({elapsed:.4f}s)")
                return word

        print(f"{Color.HEADER}[FAILED]{Color.RESET} Password not found in dictionary.")
        return None


# --- SIMULATION ---
def main():
    crypto = CryptoModule()
    attacker = AttackerModule()

    message = "This is a strictly confidential message."

    print(f"{Color.HEADER}=== SCENARIO 1: WORST CASE (No Salt & Weak Key) ==={Color.RESET}")
    # Bad Design: No Salt, weak password
    user_password = "password"
    db_hash = crypto.sha3_hash(user_password, salt=None)  # NO SALT

    log_info("User Password", user_password)
    log_info("Stored Hash (SHA3) in DB", db_hash)

    # Attack 1: Dictionary Attack works very fast without Salt
    attacker.dictionary_attack_hash(db_hash, salt=None)

    print("-" * 50)

    print(f"{Color.HEADER}=== SCENARIO 2: BEST CASE (Salted Hash & Strong AES) ==={Color.RESET}")

    # 1. Key and IV Generation (Strong Mode)
    key, iv = crypto.key_iv_gen(weak_mode=False)
    log_info("Generated AES Key (Hex)", key.hex())
    log_info("Generated IV (Hex)", iv.hex())

    # 2. Message Integrity (Hash before Encrypt)
    original_hash = crypto.sha3_hash(message)
    log_info("Message SHA-3 Hash (For Integrity)", original_hash)

    # 3. Encryption
    encrypted_data = crypto.encrypt(message, key, iv)
    log_info("Encrypted Message (Ciphertext)", encrypted_data.hex())

    # 4. Decryption
    decrypted_data = crypto.decrypt(encrypted_data, key, iv)
    decrypted_hash = crypto.sha3_hash(decrypted_data)

    log_info("Decrypted Message", decrypted_data)

    # Integrity Check
    if original_hash == decrypted_hash:
        print(f"{Color.GREEN}[VERIFICATION]{Color.RESET} Message integrity confirmed (Hashes Match).")
    else:
        print(f"{Color.RED}[ERROR]{Color.RESET} Message integrity compromised!")

    print("-" * 50)

    print(f"{Color.HEADER}=== SCENARIO 3: ATTACK SIMULATION (With Salt) ==={Color.RESET}")
    # Good Design: Using Salt
    salt = os.urandom(16)
    strong_hash = crypto.sha3_hash(user_password, salt=salt)

    log_info("Salt", salt.hex())
    log_info("Salted Hash", strong_hash)

    # Attacker tries to crack it using the stolen salt
    # Even if they have the salt, they must re-compute hashes for every guess, slowing them down.
    attacker.dictionary_attack_hash(strong_hash, salt=salt)


if __name__ == "__main__":
    main()