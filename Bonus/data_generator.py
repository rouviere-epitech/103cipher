import random
import string

def generate_random_string(min_length=5, max_length=15):
    """Génère une chaîne aléatoire de lettres"""
    length = random.randint(min_length, max_length)
    return ''.join(random.choices(string.ascii_letters, k=length))

def generate_random_message():
    """Génère un message aléatoire"""
    messages = [
        "Hello World",
        "Test Message",
        "Python Code",
        "Random Text",
        "Sample Data",
        "Cipher Test",
        "Matrix Code",
        "Secret Key"
    ]
    return random.choice(messages)

def generate_random_key():
    """Génère une clé aléatoire"""
    keys = [
        "POPOPO",
        "OPOPOPO",
        "ososo",
        "POLOL",
        "ABCDEF",
        "XYZABC",
        "QWERTY",
        "AZERTY"
    ]
    # Optionnel: ajouter des variations
    if random.random() > 0.5:
        return random.choice(keys)
    else:
        return random.choice(keys) + " mont"

def generate_operation():
    """Génère 0 (encrypt) ou 1 (decrypt)"""
    return 0

def generate_line():
    """Génère une ligne complète au format: message/pkey/poperation"""
    message = generate_random_message()
    key = generate_random_key()
    operation = generate_operation()
    
    return f"{message}/p{key}/p{operation}"

def generate_data_file(filename="generated_data.txt", num_lines=50):
    """
    Génère un fichier avec des données aléatoires
    
    Args:
        filename: nom du fichier de sortie
        num_lines: nombre de lignes à générer
    """
    with open(filename, 'w', encoding='utf-8') as f:
        for i in range(num_lines):
            line = generate_line()
            f.write(line + '\n')
            print(f"Ligne {i+1}: {line}")
    
    print(f"\n✓ Fichier '{filename}' généré avec {num_lines} lignes")

def generate_custom_file(filename="custom_data.txt", patterns=None):
    """
    Génère un fichier avec des patterns personnalisés
    
    Args:
        filename: nom du fichier de sortie
        patterns: liste de tuples (message, key, operation)
    """
    if patterns is None:
        # Patterns par défaut
        patterns = [
            ("Hello World POPOPO mont", "POLOL", "0"),
            ("Hello World ososo mont", "POLOL", "0"),
            ("Hello World POPOPO mont", "POLOL", "0"),
            ("Hello World OPOPOPO mont", "POLOL", "0"),
        ] * 2  # Répéter 2 fois
    
    with open(filename, 'w', encoding='utf-8') as f:
        for i, (message, key, operation) in enumerate(patterns):
            line = f"{message}/p{key}/p{operation}"
            f.write(line + '\n')
            print(f"Ligne {i+1}: {line}")
    
    print(f"\n✓ Fichier '{filename}' généré avec {len(patterns)} lignes")

def interactive_generator():
    """Mode interactif pour générer un fichier personnalisé"""
    print("=== Générateur de données pour cipher ===\n")
    
    filename = input("Nom du fichier de sortie (default: data.txt): ").strip()
    if not filename:
        filename = "data.txt"
    
    try:
        num_lines = int(input("Nombre de lignes à générer (default: 20): ").strip() or "20")
    except ValueError:
        num_lines = 20
    
    mode = input("Mode: [1] Aléatoire complet, [2] Patterns fixes (default: 1): ").strip()
    
    if mode == "2":
        print("\nEntrez vos patterns (format: message/key/operation)")
        print("Tapez 'done' quand vous avez fini\n")
        patterns = []
        while True:
            msg = input("Message: ").strip()
            if msg.lower() == 'done':
                break
            key = input("Clé: ").strip()
            op = input("Opération (0 ou 1): ").strip()
            patterns.append((msg, key, op))
            print()
        
        if patterns:
            generate_custom_file(filename, patterns)
        else:
            print("Aucun pattern défini, génération aléatoire...")
            generate_data_file(filename, num_lines)
    else:
        generate_data_file(filename, num_lines)

# Exemples d'utilisation:

if __name__ == "__main__":
    print("Choisissez une option:")
    print("1. Génération rapide (20 lignes aléatoires)")
    print("2. Génération personnalisée")
    print("3. Exemple prédéfini")
    
    choice = input("\nVotre choix (1/2/3): ").strip()
    
    if choice == "1":
        generate_data_file("generated_data.txt", 20)
    
    elif choice == "2":
        interactive_generator()
    
    elif choice == "3":
        # Génère le jeu de données prédéfini
        patterns = [
            ("Hello World POPOPO mont", "POLOL", "0"),
            ("Hello World ososo mont", "POLOL", "0"),
            ("Hello World POPOPO mont", "POLOL", "0"),
            ("Hello World OPOPOPO mont", "POLOL", "0"),
            ("Hello World POPOPO mont", "POLOL", "0"),
            ("Hello World ososo mont", "POLOL", "0"),
            ("Hello World POPOPO mont", "POLOL", "0"),
            ("Hello World OPOPOPO mont", "POLOL", "0"),
        ]
        generate_custom_file("example_data.txt", patterns)
    
    else:
        print("Choix invalide, génération par défaut...")
        generate_data_file("generated_data.txt", 20)
