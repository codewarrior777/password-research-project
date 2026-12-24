#!/usr/bin/env python3
import random
import string
import os

def generate_passwords(output_file="data/test_passwords.txt", count=1000):
    # Asegurar que el directorio existe
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    common_passwords = [
        "password123", "admin123", "123456", "qwerty", "letmein",
        "welcome", "monkey", "dragon", "baseball", "football",
        "password", "12345678", "123456789", "12345", "1234567",
        "sunshine", "iloveyou", "princess", "admin", "welcome",
        "1234", "superman", "trustno1", "master", "hello"
    ]
    
    patterns = [
        "name123", "user2024", "pass@word", "Summer2024", "Winter!2024",
        "Secret123", "MyP@ssw0rd", "Admin@123", "Test#2024", "HelloWorld123"
    ]
    
    print(f"Creating password file: {output_file}")
    
    with open(output_file, "w") as f:
        # Agregar contraseñas comunes
        for pwd in common_passwords:
            f.write(pwd + "\n")
        
        # Agregar patrones
        for pwd in patterns:
            f.write(pwd + "\n")
        
        # Generar contraseñas aleatorias
        remaining = count - len(common_passwords) - len(patterns)
        print(f"Generating {remaining} random passwords...")
        
        for _ in range(remaining):
            length = random.randint(8, 16)
            
            # Tipos diferentes de contraseñas
            choice = random.random()
            if choice < 0.4:  # 40% letras y números
                chars = string.ascii_letters + string.digits
            elif choice < 0.7:  # 30% solo letras
                chars = string.ascii_letters
            elif choice < 0.85:  # 15% solo números
                chars = string.digits
                length = random.randint(4, 8)
            else:  # 15% con símbolos
                chars = string.ascii_letters + string.digits + "!@#$%^&*"
            
            password = ''.join(random.choice(chars) for _ in range(length))
            f.write(password + "\n")
    
    # Verificar que se creó
    if os.path.exists(output_file):
        with open(output_file, 'r') as f:
            line_count = sum(1 for line in f)
        print(f"✓ Success! Created {output_file}")
        print(f"✓ Total passwords: {line_count}")
        
        # Mostrar algunas contraseñas de ejemplo
        print("\nSample passwords (first 5):")
        with open(output_file, 'r') as f:
            for i in range(5):
                print(f"  {i+1}. {f.readline().strip()}")
    else:
        print("✗ Error: File was not created")

if __name__ == "__main__":
    generate_passwords()
