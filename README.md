Wykrywanie okularów na obrazie.

Projekt zeralizowany w ramach zadania 3 (Rozpoznawanie obrazu). Celem programu jest wykrywanie czy osoba na zdjęciu nosi okulary, z wykorzystaniem wlasnoręcznie wytrenowanego modelu detekcji obiektów, oraz wstępnego przetwarzania obrazu.

Zastosowane technologie i narzędzia:
Python 3 (Środowisko Github Codespaces)
Ultralytics YOLOv8 - trenowanie modelu i rozpoznawanie obrazu.
OpenCV - preprocesing obrazów.
Roboflow - zbiór danych treningowych i walidacyjnych.

Preproccesing obrazu.
Aby ułatwić modelowi rozpoznawanie cienkich oprawek, oraz zniwelować odblaski w szkłach, zdjęcia przed treningiem i detekcją są przetwarzane przez OpenCV:
Konwersja do przestrzeni barw LAB i zastosowanie algorytmu CLAHE na kanale jasnosci - poprawia to lokalny kontrast bez przekłamywania kolorów.
Filtr bilateralny - redukuje szum na obrazie przy jednoczesnym zachowaniu ostrych krawędzi oprawek okularów.

Uruchomienie projektu:
Instalacja zależnosci:
bash 
pfp install -r requirements.txt

)