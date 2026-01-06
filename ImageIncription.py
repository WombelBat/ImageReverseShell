from PIL import Image

def text_in_binar(text):
    """Converteste textul in format binar (0 si 1)."""
    if type(text) == str:
        return ''.join([format(ord(i), "08b") for i in text])
    elif type(text) == bytes or type(text) == np.ndarray:
        return [format(i, "08b") for i in text]
    elif type(text) == int or type(text) == np.uint8:
        return format(text, "08b")
    else:
        raise TypeError("Input type not supported")

def ascunde_mesaj(nume_imagine, mesaj_secret, nume_imagine_noua):
    """Ascunde un mesaj string intr-o imagine."""
    
    # Adaugam un delimitator la final ca sa stim cand sa ne oprim la citire
    mesaj_secret += "#####"
    
    img = Image.open(nume_imagine)
    img = img.convert("RGB") # Ne asiguram ca e RGB
    data = img.getdata()
    
    mesaj_binar = text_in_binar(mesaj_secret)
    len_mesaj = len(mesaj_binar)
    
    data_noua = []
    index_mesaj = 0
    
    for pixel in data:
        r, g, b = pixel
        
        # Modificam bitul LSB daca mai avem date de scris
        if index_mesaj < len_mesaj:
            r = int(format(r, '08b')[:-1] + mesaj_binar[index_mesaj], 2)
            index_mesaj += 1
        if index_mesaj < len_mesaj:
            g = int(format(g, '08b')[:-1] + mesaj_binar[index_mesaj], 2)
            index_mesaj += 1
        if index_mesaj < len_mesaj:
            b = int(format(b, '08b')[:-1] + mesaj_binar[index_mesaj], 2)
            index_mesaj += 1
            
        data_noua.append((r, g, b))
        
    img.putdata(data_noua)
    img.save(nume_imagine_noua, "PNG")
    print(f"[Succes] Mesajul a fost ascuns in '{nume_imagine_noua}'.")

def arata_mesaj(nume_imagine):
    """Extrage mesajul ascuns din imagine."""
    img = Image.open(nume_imagine)
    img = img.convert("RGB")
    data = img.getdata()
    
    mesaj_binar = ""
    
    for pixel in data:
        r, g, b = pixel
        # Extragem ultimul bit din fiecare canal de culoare
        mesaj_binar += format(r, "08b")[-1]
        mesaj_binar += format(g, "08b")[-1]
        mesaj_binar += format(b, "08b")[-1]

    # Convertim din binar in text
    toti_bites = [mesaj_binar[i: i+8] for i in range(0, len(mesaj_binar), 8)]
    
    mesaj_decodat = ""
    for byte in toti_bites:
        caracter = chr(int(byte, 2))
        mesaj_decodat += caracter
        # Verificam daca am ajuns la delimitatorul nostru
        if mesaj_decodat[-5:] == "#####":
            return mesaj_decodat[:-5]
            
    return "Nu s-a gasit niciun mesaj ascuns (sau delimitatorul lipseste)."

# --- ZONA DE TEST ---

if __name__ == "__main__":
    # 1. Defineste codul sau textul pe care vrei sa il ascunzi
    codul_meu_secret = """
    muie stefan
    """
    
    # 2. Asigura-te ca ai o imagine numita 'input.jpg' sau modifica numele aici
    # Imaginea rezultata TREBUIE sa fie PNG pentru a nu pierde calitatea (si datele)
    
    try:
        # Poti crea o imagine simpla de test in Paint daca nu ai una
        print("--- Criptare ---")
        ascunde_mesaj("image.jpg", codul_meu_secret, "imagine_secreta.png")
        
        print("\n--- Decriptare ---")
        mesaj_gasit = arata_mesaj("imagine_secreta.png")
        print("Codul gasit in imagine este:\n")
        print(mesaj_gasit)
        
    except FileNotFoundError:
        print("Eroare: Nu am gasit fisierul 'input.jpg'. Te rog sa pui o imagine in folder.")