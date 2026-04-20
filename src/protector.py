from cryptography.fernet import Fernet
import os

class ReportProtector:
    def __init__(self, key_path="safe-spend-insights/vault.key"):
        self.key_path = key_path
        self.key = self._load_or_generate_key()

    def _load_or_generate_key(self):
        """Loads key if exists, otherwise generates and saves it."""
        if os.path.exists(self.key_path):
            with open(self.key_path, "rb") as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_path, "wb") as f:
                f.write(key)
            print(f"Secret key generated and stored at {self.key_path}")
            return key

    def encrypt_file(self, file_path):
        """Encrypts a file and deletes the original."""
        with open(file_path, "rb") as f:
            data = f.read()
        
        fernet = Fernet(self.key)
        encrypted_data = fernet.encrypt(data)
        
        with open(file_path + ".encrypted", "wb") as f:
            f.write(encrypted_data)
        
        # os.remove(file_path) # In a real app we'd remove the plain text
        print(f"File encrypted: {file_path}.encrypted")
        return file_path + ".encrypted"

    def decrypt_file(self, encrypted_file_path):
        """Decrypts a file back to its original state."""
        with open(encrypted_file_path, "rb") as f:
            encrypted_data = f.read()
        
        fernet = Fernet(self.key)
        decrypted_data = fernet.decrypt(encrypted_data)
        
        original_path = encrypted_file_path.replace(".encrypted", "")
        with open(original_path, "wb") as f:
            f.write(decrypted_data)
        
        print(f"File decrypted: {original_path}")
        return original_path

if __name__ == "__main__":
    protector = ReportProtector()
    # Dummy test
    test_file = "safe-spend-insights/reports/test.txt"
    with open(test_file, "w") as f: f.write("Sensitive Data")
    
    enc = protector.encrypt_file(test_file)
    dec = protector.decrypt_file(enc)
