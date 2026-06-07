import math
from pathlib import Path

from rich import print

# Insieme dei caratteri speciali riconosciuti. Tenuto in parità con script.js.
SPECIAL_CHARS = '!"£%&/()=?^*°#@|$§{[}]~€&'

# Numero di simboli distinti: usato come "base" di entropia per la classe speciale.
SPECIAL_CHARSET_SIZE = len(set(SPECIAL_CHARS))


def _load_common_passwords():
    """Carica una sola volta le password comuni in un set.

    Il file vive in assets/ accanto a questo script: costruiamo il percorso da
    __file__ cosi' funziona anche se lanciato da un'altra cwd. Se manca, l'app
    continua senza il controllo "password comune" invece di crashare.
    """
    percorso = Path(__file__).parent / "assets" / "100k-most-used-passwords-NCSC.txt"
    try:
        with open(percorso, "r", encoding="utf-8") as file:
            return {riga.strip().lower() for riga in file if riga.strip()}
    except FileNotFoundError:
        print("[yellow]⚠️ File password comuni non trovato: controllo disabilitato.[/yellow]")
        return set()


# Caricato una volta sola all'avvio invece di rileggere il file ad ogni chiamata.
PASSWORD_COMUNI = _load_common_passwords()


def there_is_an_uppercase(psw):
    for caratteri in psw:
        if caratteri.isupper():
            return True
    return False

def there_is_a_lowercase(psw):
    for caratteri in psw:
        if caratteri.islower():
            return True
    return False

def min_carateri(password):
    
    if len(password) < 8:
        return False
    else: 
        return True

def there_is_a_number(psw):

    for caratteri in psw:
        if caratteri in "1234567890":
            return True
            
    return False 

def there_is_a_special_caracter(psw):
    
    for caratteri in psw:
        if caratteri in SPECIAL_CHARS:
            return True

    return False

def is_password_common(psw):

    return psw.lower() in PASSWORD_COMUNI

    
def count_special_caracters(psw):

    count_special_caracters = 0

    for carattere in psw:
        if carattere in SPECIAL_CHARS:
            count_special_caracters += 1
       
    if count_special_caracters == len(psw):
        return True
    else:
        return False
    
def count_minuscole(psw):

    count_minuscole = 0

    for carattere in psw:
        if carattere.islower():
            count_minuscole += 1 
       
    if count_minuscole == len(psw):
        return True
    else:
        return False
    
def count_maiuscole(psw):

    count_maiuscole = 0

    for carattere in psw:
        if carattere.isupper():
            count_maiuscole += 1 
       
    if count_maiuscole == len(psw):
        return True
    else:
        return False


def time_to_crack(psw):

    base = 0

    is_num_presente = there_is_a_number(psw) 
    is_minuscola_presente = there_is_a_lowercase(psw)
    is_maiuscola_presente = there_is_an_uppercase(psw)
    is_speciale_presente = there_is_a_special_caracter(psw)
    

    # Entropia additiva: ogni classe di caratteri presente allarga l'alfabeto.
    base = 0
    if is_minuscola_presente:
        base += 26
    if is_maiuscola_presente:
        base += 26
    if is_num_presente:
        base += 10
    if is_speciale_presente:
        base += SPECIAL_CHARSET_SIZE

    # Alfabeto vuoto (es. password fatta di soli spazi): impossibile da forzare
    # statisticamente, ma la trattiamo come banalmente debole.
    if base == 0:
        return "0 secondi"

    # Velocità di attacco al secondo (quello che riesce a fare un pc buono oggi secondo gemini )
    tentativi_al_secondo = 100000000000

    # Lavoriamo in spazio logaritmico (base 10): pow(base, len) esploderebbe e
    # genererebbe OverflowError su password lunghe. Non materializziamo mai
    # l'intero gigante: confrontiamo e formattiamo solo i logaritmi.
    combos_log = len(psw) * math.log10(base)
    secondi_log = combos_log - math.log10(tentativi_al_secondo)

    # (secondi in una unità, etichetta), dal più grande al più piccolo.
    ANNO = 60 * 60 * 24 * 365
    UNITA = [
        (ANNO * 1_000_000_000, "miliardi di anni"),
        (ANNO * 1_000_000, "milioni di anni"),
        (ANNO * 1000, "millenni"),
        (ANNO * 100, "secoli"),
        (ANNO, "anni"),
        (60 * 60 * 24, "giorni"),
        (60 * 60, "ore"),
        (60, "minuti"),
        (1, "secondi"),
    ]

    for unita_secondi, etichetta in UNITA:
        if secondi_log >= math.log10(unita_secondi):
            valore_log = secondi_log - math.log10(unita_secondi)
            # Oltre ~1e15 il numero esatto non aggiunge informazione: lo
            # mostriamo in notazione 10^k per evitare interi giganti/overflow.
            if valore_log >= 15:
                return f"oltre 10^{int(valore_log)} {etichetta}"
            # valore = secondi_totali / unita_secondi, calcolato in spazio log
            # cosi' l'intero combinatorio non viene mai materializzato.
            return f"{int(10 ** valore_log)} {etichetta}"

    return "0 secondi"



def main():
# Titolo 

    print("\n\n\n")
    print("[green]#####################################################[/green]")
    print("[green]                 Password Tester                     [/green]")
    print("[green]#####################################################\nby Marchy\n\n\n[/green]")
    print("\n[yellow]I requisiti minimi sono: 8 caratteri, 1 maiuscola, 1 numero e 1 simbolo.[/yellow]\n\n")

    password = ""

    while password == "" : 
        password = input("Inserire la password : ")


    tempo_crack  = time_to_crack(password)

# Check 
    
    password_is_common = is_password_common(password)
    output1 = min_carateri(password)
    output2 = there_is_a_number(password)
    output3 = there_is_a_special_caracter(password)
    output4 = there_is_an_uppercase(password)
    output5 = there_is_a_lowercase(password)


    errori_riscontrati = []


    if output4 == False:
        errori_riscontrati.append("una lettera maiuscola")

    if output5 == False:
        errori_riscontrati.append("una lettera minuscola")

    if output1 == False:
        errori_riscontrati.append("lunghezza (minimo 8 caratteri)")
    
    if output2 == False:
        errori_riscontrati.append("un numero")
        
    if output3 == False:
        errori_riscontrati.append("un carattere speciale")
        

    if password_is_common == True:
        print("\n\n[red]⚠️ ATTENZIONE: La tua password è tra le password più comunemente utilizzate.[/red]\n")

    if errori_riscontrati:

        print(f"[red]\n❌ MANCANO i seguenti requisiti:[/red]\n")

        for errore in errori_riscontrati:
            print(f"[red]  - {errore}[/red]")

    
    
    # Fine check 


    #Password sicura 

    if output1 and output2 and output3 and output4 and output5 and not password_is_common:

        print("\n\n✅ [green]Tecnicamente la tua password è forte![/green]\n\n")

        print("[yellow]⚠️ ATTENZIONE PERO': Anche se ha numeri e simboli, la tua password diventa insicura se contiene:" \
        "\n\nIl tuo nome o cognome\n" \
        "\nLa tua data di nascita\n" \
        "\nIl nome del tuo cane o della tua squadra del cuore\n" \
        "\nSe la tua password contiene una di queste cose, CAMBIALA SUBITO.[/yellow]\n")




        
    print(f"\n⏱️  Tempo stimato per crackare la password: [cyan]{tempo_crack}[/cyan]\n")







#Chiamata al main 
main()


#loop nel main

# Confronto di uguaglianza: "in 'Yy'" matchava qualsiasi stringa contenente y/Y
# (e anche "" che e' sottostringa di ogni stringa), causando un loop scorretto.
continuare = "y"

while continuare.strip().lower() == "y":

    continuare = input("\nVuoi controllare un'altra password? [y/N]: ")

    if continuare.strip().lower() == "y":
        main()