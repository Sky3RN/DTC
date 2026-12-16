Créé le 13/11/2020 <br />
Corrigé le 26/02/2023<br>
Depuis le 26 Septembre, DTC a été migré sur WordPress, je n'ai pas eu le courage d'éditer le script donc ça ne fonctionnait plus !<br>
Corrigé le 16/12/2026 grâce à Claude AI, cette nouvelle version passe par le flux RSS au lieu de scrapper le site web.

# DTC
Scrapper les 5 dernières quotes de DansTonChat.com

# Page web 
https://sky3rn.fr/?q=bashfr 

# Description du projet 
Si, comme moi, tu veux t'afficher les 5 dernières quotes de DansTonChat.com dans un terminal, j'ai développé un petit script en Python, utilisant BeautifulSoup. Enfin, j'avais développé un script puisque lorsque Remouk a changé le design et le contenu global de DTC en 2023, le script a forcément cassé et je l'ai laissé à l'abandon.<br>
<br>
Le 16 Décembre 2026, je l'ai passé un coup dans Claude AI pour effectuer une grosse correction (parce que je n'ai clairement plus le niveau pour coder un truc pareil) et voici un nouveau code fonctionnel !<br>
<br>
Le script s'exécute toutes les 12 heures grâce à la variable <b>DELAI = 43200</b> tout au début du code, où 43200 correspond à une valeur exprimée en secondes.<br>
<br>
En 2020, ça m'a pris environ 8h puisque je n'ai jamais touché à Python de ma vie, et je crois bien que je déteste ce langage maintenant ! Je me suis inspiré de plusieurs tutoriels que j'ai pu trouver sur Google et sur YouTube, et le résultat est plutôt concluant, mais j'ai bien galéré à faire fonctionner tout ça correctement.. En 2026, Claude m'a rectifié ça en quelques secondes !<br>

# Quelques indications :
• Le code ne tient pas compte des quotes en images, uniquement les textuelles.<br />
• Il faut installer les bibliothèques (sur Debian, Ubuntu et dérivées) : <b>sudo apt install python3-requests python3-bs4</b><br />
• Les quotes s'affichent par ordre chronologique, la plus récente tout en bas. Pour l'avoir en haut, remplace <b>reversed(quotes)</b> par <b>quotes</b> !
<br /><br />
J'ai donc mis ça dans un fichier que j'ai nommé dtc.py je l'exécute simplement avec la commande python3 ! <br />
Personnellement, j'ai mis ça dans une fenêtre Conky qui est tout le temps affichée sur mon bureau sur Linux. 
