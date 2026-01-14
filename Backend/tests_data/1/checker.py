def check(output_user, input_data, expected_output):
    """
    Checker pentru problema Suma (A + B).
    Input: Doua numere separate prin spatiu sau linie noua.
    Output Asteptat: Suma lor.
    """
    try:
        # 1. Procesam INPUT-ul (Datele problemei)
        # Folosim .split() care ignora automat spatiile si enter-urile
        input_tokens = input_data.split()
        
        if len(input_tokens) < 2:
            return False, "Eroare: Fisierul de intrare nu contine 2 numere."
            
        # Convertim in numere (int sau float, depinde de problema)
        # Aici presupunem ca sunt numere intregi
        a = int(input_tokens[0])
        b = int(input_tokens[1])
        
        suma_corecta = a + b

        # 2. Procesam OUTPUT-ul USERULUI (Solutia elevului)
        user_tokens = output_user.split()

        if not user_tokens:
            return False, "Output gol: Nu ai afisat nimic."
            
        # Luam prima valoare afisata de user
        user_val = int(user_tokens[0])

        # 3. VERIFICAREA LOGICA
        if user_val == suma_corecta:
            return True, "Accepted"
        else:
            # Putem da un mesaj ajutator (Got X, Expected Y)
            return False, f"Wrong Answer: Ai afisat {user_val}, trebuia {suma_corecta}"

    except ValueError:
        # Daca userul a afisat text in loc de numere (ex: "Suma este 5")
        return False, "Format output gresit: Trebuie afisat doar numarul."
    except Exception as e:
        # Orice alta eroare neprevazuta in checker
        return False, f"Checker Crash: {str(e)}"