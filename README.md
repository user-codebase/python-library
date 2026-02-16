Aplikacja do zarzadzania ksiazkami.

Funkcjonalnosci aplikacji:
1) Wyswietlanie listy ksiazek
2) Dodawanie nowej ksiazki
3) Edycja ksiazki
4) Sortowanie ksiazek po tytule


Instalacja:
1) Skolonuj repozytorium
2) Zainstaluj wymagane biblioteki ("pip install -r requirements.txt")
3) Uruchom aplikacje:
    -> web_app: flask --app web_app.app run --port 5000
    -> api_app: flask --app api_app.app run --port 5001
4) Aplikacja webowa dostepna pod adresem: "http://127.0.0.1:5000/books/"