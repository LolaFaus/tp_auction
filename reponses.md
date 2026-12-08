# 1.1

### 1.

Dans `describe()`, `self` correspond à l'objet réel, donc à un `Dog`. Quand `self.sound()` est appelé, Python cherche d'abord la méthode dans `Dog`. Il trouve donc `"Woof"` sans remonter jusqu'à `Animal`. C'est le principe du polymorphisme : la classe mère définit la structure générale et les classes filles complètent certaines parties.

### 2.

```python
(<class '__main__.Dog'>,
 <class '__main__.Animal'>,
 <class 'object'>)
```

Cet ordre indique comment Python cherche une méthode : d'abord dans `Dog`, puis dans `Animal`, puis dans `object`.

---

# 1.2

### 1.

Si on oublie `super().__init__(name)`, le constructeur de `Animal` n'est jamais appelé. L'objet est créé, mais l'attribut `name` n'existe pas. Lorsqu'on exécute `describe()`, Python affiche :

```python
AttributeError: 'Bird' object has no attribute 'name'
```

Le problème n'apparaît donc qu'au moment où l'on utilise l'attribut.

### 2.

Ce n'est pas une très bonne idée. Si une classe fille oublie de redéfinir `sound()`, le programme fonctionne quand même mais affiche un résultat incorrect. Il vaut mieux lever un `NotImplementedError` afin que l'erreur soit détectée immédiatement. C'est ce que j'ai fait pour `Auction.auction_loop`.

---

# 2.1

J'ai ajouté les tests :

- `test_dog`
- `test_bird_no_fly`
- `test_dog_needs_name`
- `test_bird_flies`

Pour vérifier qu'ils sont utiles, j'ai remplacé :

```python
return "Woof"
```

par :

```python
return "Wouf"
```

Le test `test_dog` échoue immédiatement. J'ai ensuite remis le bon code.

Les tests ont aussi détecté d'autres erreurs de ma première version, notamment un espace oublié dans `"and flies"` et un `ScriptedCli` qui utilisait encore `print()` et `input()`.

---

# 2.2

Comme `Greeter` reçoit un objet `cli`, il peut utiliser un vrai `Cli` dans l'application et un faux `ScriptedCli` dans les tests. Cela permet de tester automatiquement le programme sans avoir besoin de saisir des réponses au clavier.

C'est le principe de l'injection de dépendance.

J'ai également copié la liste avec :

```python
self.answers = list(answers)
```

afin d'éviter que les `pop(0)` modifient la liste originale.

---

# Comment fonctionnent les tests

`play()` est exécutée dans un thread pour permettre au test de continuer pendant que la vente attend une réponse.

Le test peut alors :

1. lire ce qui est affiché ;
2. envoyer une réponse ;
3. vérifier le résultat ;
4. recommencer.

Cela permet de contrôler le déroulement de la vente étape par étape.

---

# 3.1

Lorsque l'on crée :

```python
BlindAuction()
```

aucun objet n'est fourni, donc le constructeur crée automatiquement un vrai `Cli()`.

Dans les tests, on fournit un `FakeCli`.

On garde ainsi une utilisation simple tout en permettant les tests automatiques.

### 2.

Les parties communes à toutes les enchères sont :

- l'affichage du type d'enchère ;
- la saisie du prix de départ ;
- la saisie des enchérisseurs ;
- l'annonce du gagnant.

La seule partie qui dépend du type d'enchère est la boucle d'enchères.

---

# 4.

J'ai utilisé :

- une boucle extérieure `while someone_bid` ;
- un booléen `someone_bid` remis à `False` au début de chaque tour ;
- une boucle intérieure parcourant les enchérisseurs.

La vente se termine lorsqu'un tour complet se déroule sans aucune enchère.

Pour gérer les passages de tour, je teste :

```python
if not bid:
```

avant de convertir la valeur avec `int(bid)`. Cela permet de gérer aussi bien `""` que `None`.

---

# 5.

Dans `auction.py`, j'ai regroupé les parties communes :

- `__init__()`
- `ask_opening_bid()`
- `ask_bidders()`
- `announce_winner()`

Chaque classe fille appelle simplement :

```python
super().__init__(cli)
```

avant d'ajouter ses propres caractéristiques.

Tous les tests continuent de passer.

---

# 6.

J'ai appliqué le principe de la méthode patron.

`auction_loop()` est définie dans `Auction` avec un `NotImplementedError`, puis redéfinie dans chaque classe fille.

Si personne n'enchérit, `winner` vaut `None` et le programme affiche :

```python
No winner for this auction.
```

---

# 7.

Je conserve toutes les offres dans une liste de couples `(montant, nom)` que je trie ensuite par ordre décroissant.

- `offers[0]` donne le gagnant ;
- `offers[1][0]` donne le prix payé ;
- avec une seule offre, le prix reste le prix de départ ;
- sans offre, il n'y a pas de gagnant.

Pour l'exemple du sujet (60, 80, 70 avec un prix de départ à 50), le gagnant est bien Bob et il paie 70.

---

# 8.

J'ai ajouté deux méthodes dans `Auction` :

- `ask_bid()` qui renvoie un entier ou `None` ;
- `sealed_round()` qui réalise un tour à plis cachetés et renvoie les offres triées.

`BlindAuction` et `VickreyAuction` utilisent toutes les deux cette méthode.

La seule différence est le prix payé :

- Blind → meilleure offre ;
- Vickrey → deuxième meilleure offre.

Les 19 tests passent toujours.

---

# 9.

Tests ajoutés :

- `test_english_nobody_bids`
- `test_vickrey_single_bidder_pays_opening_bid`

J'en ai ajouté trois autres :

- l'exemple Vickrey du sujet ;
- une Blind sans enchère ;
- la vérification de `NotImplementedError` dans `Auction`.

Pour vérifier leur efficacité, j'ai volontairement remplacé le prix Vickrey par la meilleure offre. Trois tests échouaient alors immédiatement, ce qui confirme qu'ils détectent bien l'erreur.

---

# 10.

Une amélioration possible serait de rendre `Auction` abstraite avec `ABC` et `@abstractmethod`. Cela empêcherait directement son instanciation.

`VickreyAuction` pourrait également hériter de `BlindAuction`, puisque les deux utilisent le même système d'enchères à plis cachetés et ne diffèrent que par le calcul du prix.

Enfin, il serait facile d'ajouter une enchère hollandaise. Le prix diminuerait progressivement jusqu'à ce qu'un joueur l'accepte, et il suffirait d'écrire une nouvelle version de `auction_loop()`.
