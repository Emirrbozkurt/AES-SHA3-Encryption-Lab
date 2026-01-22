# AES & SHA-3 Encryption/Decryption and Attack Simulation

This Python module demonstrates the implementation of a secure encryption system using **AES (CBC Mode)** and **SHA-3** for hashing. It is designed to visualize the differences between "Best Case" (Secure) and "Worst Case" (Insecure) cryptographic designs.

## 🚀 Features

* **Symmetric Encryption:** AES-256 in CBC Mode.
* **Hashing:** SHA-3 (Keccak) for password hashing and message integrity.
* **Integrity Check:** Verifies if the message was altered during transmission.
* **Visualization:** Displays Key, IV, Salt, and Ciphertext in the console.
* **Attack Simulation:**
    * **Dictionary Attack:** Simulates cracking weak passwords.
    * **Worst Case Scenario:** Demonstrates vulnerabilities when no Salt is used.
    * **Best Case Scenario:** Demonstrates security with random Salt and strong Keys.

## 🛠 Installation

1.  Clone the repository:
    ```bash
    git clone [https://github.com/YOUR_USERNAME/ProjectName.git](https://github.com/YOUR_USERNAME/ProjectName.git)
    ```
2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

##  ▶️ Usage

Run the main script:

```bash
python EncryptionModule.py
📚 Scenarios Covered
Worst Case: Weak key generation, no salt, susceptible to dictionary attacks.

Best Case: Cryptographically secure random key/IV, salted SHA-3 hash.

Attack Simulation: Real-time demonstration of a dictionary attack on both salted and unsalted hashes.


### 2. `requirements.txt` Dosyası Oluştur
Başkaları kodu indirdiğinde tek komutla gerekli kütüphaneleri yükleyebilsin diye bu dosyayı eklemelisin. Dosyanın içine sadece şunu yazman yeterli:

```text
cryptography
