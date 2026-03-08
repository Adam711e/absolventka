Název projektu: Strojové učení a genetické algoritmy v diagnostice typu rakoviny prsu
Název projektu (anglicky): Machine learning and genetic algorithms in breast cancer type diagnostics

Tagy: Machine learning, Genetické algoritmy, Azure Quantum; Biologie; Python

---

Anotace projektu: 

V absolventské práci jsem se věnoval biologickým datům, konkrétně methylačním profilům pacientek s diagnostikovanou rakovinou prsu z
databáze METABRIC (methylační profil = data o tom, jak moc jsou na jednotlivé úseky DNA navázány methylové skupiny). Zaměřil se hlavně na
to, jakým způsobem zredukovat dimenzionalitu dat pomocí evolučních algoritmů, a tím zlepšit klasifikační schopnosti jednoduché logistické
regrese, jejíž úkolem je určit, o který typ rakoviny prsu se jedná a tím pádem i jaký by mohl být vhodný druh terapie pro danou pacientku.
Logistická regrese svým chováním připomíná běžný neuron v neuronové síti (se sigmoidní aktivační funkcí), takže tyto metody selekce genů
skrze genetické algoritmy by se tedy daly aplikovat chytře i v kontextu celých neuronových sítí. Zároveň jsem vyzkoušel hybridizaci evolučního
algoritmu napojením na Azure Quantum, a využil jsem výhod kvantového světa jako práce se superpozicemi a kvantovým provázáním pro
generaci počáteční populace genetického algoritmu. Závěr je věnovaný biomarkerům v methylačních datech a souvislostem mezi jejich
působením v lidských buňkách a různou úrovní methylace u různých typů prsního karcinomu.

---

požadavky
- Python3 https://www.python.org/downloads/
- Dotnet https://dotnet.microsoft.com/en-us/download
- Azure QDK rozšíření pro VS Code

---

Paper: paper.pdf

Obrázky, screenshoty, videa:
 - images/mir6884.png
 - images/slc35g2.png

Soubory (popiš soubory a složky, které jsi přiložil)
 - images/ - složka s methylačními grafy 
   - mir6884.png - methylační graf genu MIR6884
   - slc35g2.png - methylační graf genu SLC35G2
 - sample_outputs/
   - sample_1.txt - sample output main.py #1
   - sample_2.txt - sample output main.py #2
   - sample_3.txt - sample output main.py #3
 - main/code - Python kódy
   - main.py - hlavní program
   - data_loading.py - zpracování vstupních txt dat
   - logistic_regression.py - kód pro logistickou regresi
   - k_best.py - kód pro K-Best feature selekci
   - data_loading.py - zpracování vstupních txt dat
   - logistic_regression.py - kód pro logistickou regresi
   - evolution - první genetický algoritmus
   - evolution2 - druhý genetický algoritmus
   - quantum.py - první genetický algoritmus napojený na Q#
   - quantum2.py - druhý genetický algoritmus napojený na Q#
   - biomarkers.py - zobrazení potenciálně důležitých genů
 - main/data/raw - složka s daty pacientek
 - main/data/processed - složka s uloženými maticemi (vytvoří se po prvím spuštění)
 - main/enviroment
   - requirements.txt - seznam potřebných Python modulů
 - main/src
   - create_individual.qs - Q# kód pro vytvoření individua (se specifickým bias)
 - main/qsharp.json - manifest file pro Q#




