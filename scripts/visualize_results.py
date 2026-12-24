#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter
import os

def visualize_passwords(password_file="data/test_passwords.txt"):
    try:
        with open(password_file, 'r') as f:
            passwords = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File {password_file} not found")
        return
    
    os.makedirs("results/visualizations", exist_ok=True)
    
    # 1. Distribución de longitudes
    lengths = [len(pwd) for pwd in passwords]
    length_counts = Counter(lengths)
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Password Analysis Visualizations', fontsize=16)
    
    # Gráfico 1: Distribución de longitudes
    axes[0, 0].bar(length_counts.keys(), length_counts.values())
    axes[0, 0].set_xlabel('Password Length')
    axes[0, 0].set_ylabel('Frequency')
    axes[0, 0].set_title('Password Length Distribution')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Gráfico 2: Tipos de caracteres
    categories = {
        'Lowercase only': sum(1 for p in passwords if p.islower() and p.isalpha()),
        'Uppercase only': sum(1 for p in passwords if p.isupper() and p.isalpha()),
        'Digits only': sum(1 for p in passwords if p.isdigit()),
        'Mixed case': sum(1 for p in passwords if any(c.islower() for c in p) and 
                                       any(c.isupper() for c in p) and p.isalpha()),
        'Letters + Digits': sum(1 for p in passwords if any(c.isalpha() for c in p) and 
                                           any(c.isdigit() for c in p) and 
                                           not any(not c.isalnum() for c in p)),
        'With Special': sum(1 for p in passwords if any(not c.isalnum() for c in p))
    }
    
    axes[0, 1].barh(list(categories.keys()), list(categories.values()))
    axes[0, 1].set_xlabel('Count')
    axes[0, 1].set_title('Character Composition Types')
    
    # Gráfico 3: Fuerza de contraseña (puntaje simple)
    def simple_score(password):
        score = 0
        if len(password) >= 8: score += 1
        if len(password) >= 12: score += 1
        if any(c.islower() for c in password): score += 1
        if any(c.isupper() for c in password): score += 1
        if any(c.isdigit() for c in password): score += 1
        if any(not c.isalnum() for c in password): score += 1
        return score
    
    scores = [simple_score(pwd) for pwd in passwords]
    score_counts = Counter(scores)
    
    axes[1, 0].bar(score_counts.keys(), score_counts.values(), color='green')
    axes[1, 0].set_xlabel('Strength Score (0-6)')
    axes[1, 0].set_ylabel('Count')
    axes[1, 0].set_title('Password Strength Distribution')
    axes[1, 0].set_xticks(range(7))
    
    # Gráfico 4: Top 10 contraseñas más comunes
    password_counts = Counter(passwords)
    common = password_counts.most_common(10)
    
    if len(common) > 0:
        common_passwords, common_counts = zip(*common)
        axes[1, 1].barh(range(len(common_passwords)), common_counts)
        axes[1, 1].set_yticks(range(len(common_passwords)))
        axes[1, 1].set_yticklabels(common_passwords, fontsize=8)
        axes[1, 1].set_xlabel('Frequency')
        axes[1, 1].set_title('Top 10 Most Common Passwords')
    
    plt.tight_layout()
    plt.savefig('results/visualizations/password_analysis.png', dpi=300, bbox_inches='tight')
    plt.savefig('results/visualizations/password_analysis.pdf')
    plt.close()
    
    print("✓ Visualizations saved to results/visualizations/")
    
    # Crear un archivo de datos para la presentación
    with open('results/visualizations/data_summary.txt', 'w') as f:
        f.write(f"""Data Summary - {password_file}
Total passwords: {len(passwords)}
Average length: {np.mean(lengths):.2f}
Min length: {min(lengths)}
Max length: {max(lengths)}
Median length: {np.median(lengths)}

Strength Score Distribution:
{score_counts}

Most Common Passwords:
""")
        for pwd, count in common:
            f.write(f"{pwd}: {count}\n")
    
    print("✓ Data summary saved")

if __name__ == "__main__":
    visualize_passwords()
